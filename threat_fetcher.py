import hashlib
import os
import json
import re
from datetime import datetime, timedelta, timezone
from urllib.parse import quote

import requests
from xml.etree import ElementTree

from database import get_db


SCAM_KEYWORDS = (
    "scam", "fraud", "phishing", "digital arrest", "cybercrime",
    "otp", "upi", "mule account", "fake app", "malware", "ransomware"
)


def _hash_source(url, title):
    value = f"{url.strip()}|{title.strip()}".encode("utf-8", errors="ignore")
    return hashlib.sha256(value).hexdigest()


def _fetch_feed_entries():
    query = "(cyber scam OR cyber fraud OR phishing OR digital arrest OR fake app OR UPI fraud) when:7d"
    url = f"https://news.google.com/rss/search?q={quote(query)}&hl=en-IN&gl=IN&ceid=IN:en"
    response = requests.get(url, timeout=12)
    response.raise_for_status()
    root = ElementTree.fromstring(response.content)

    entries = []
    for item in root.findall("./channel/item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        pub_date = item.findtext("pubDate") or ""
        combined = f"{title} {link}".lower()
        if title and link and any(keyword in combined for keyword in SCAM_KEYWORDS):
            entries.append({"title": title, "url": link, "published": pub_date})
    return entries


def _clean_json(text):
    text = text.strip()
    match = re.search(r"\{.*\}", text, flags=re.DOTALL)
    if match:
        text = match.group(0)
    data = json.loads(text)
    return data


def _generate_with_hugging_face(title, source_url):
    token = os.getenv("HF_TOKEN")
    if not token:
        return None

    model = os.getenv("HF_MODEL", "Qwen/Qwen2.5-7B-Instruct")
    prompt = (
        "Create a short India cyber-safety micro-module from this news headline. "
        "Respond with valid JSON only, with keys title_en, title_hi, intro_en, intro_hi, "
        "points_en (array of exactly 3 strings), points_hi (array of exactly 3 strings). "
        "Do not invent unconfirmed facts. Provide practical warning signs and safety steps.\n"
        f"Headline: {title}\nSource: {source_url}"
    )

    response = requests.post(
        f"https://api-inference.huggingface.co/models/{model}",
        headers={"Authorization": f"Bearer {token}"},
        json={"inputs": prompt, "parameters": {"return_full_text": False, "max_new_tokens": 700, "temperature": 0.2}},
        timeout=20,
    )
    response.raise_for_status()
    payload = response.json()

    text = payload[0].get("generated_text", "") if isinstance(payload, list) else payload.get("generated_text", "")
    result = _clean_json(text)
    for key in ("title_en", "title_hi", "intro_en", "intro_hi"):
        if not isinstance(result.get(key), str) or not result[key].strip():
            return None
    if not isinstance(result.get("points_en"), list) or not isinstance(result.get("points_hi"), list):
        return None
    result["points_en"] = [str(point).strip() for point in result["points_en"][:3]]
    result["points_hi"] = [str(point).strip() for point in result["points_hi"][:3]]
    if len(result["points_en"]) != 3 or len(result["points_hi"]) != 3:
        return None
    return result


def _fallback_module(title):
    safe_title = re.sub(r"\s+", " ", title).strip()[:180]
    return {
        "title_en": f"Cyber Alert: {safe_title}",
        "title_hi": f"साइबर चेतावनी: {safe_title}",
        "intro_en": "A recent India cyber-scam report highlights why quick verification is essential before acting.",
        "intro_hi": "भारत से जुड़ी हालिया साइबर-घोटाले की खबर बताती है कि कार्रवाई से पहले सतर्क जांच क्यों जरूरी है।",
        "points_en": [
            "Pause before paying, sharing OTPs, installing apps, or transferring money.",
            "Verify the claim independently through an official website, app, or helpline.",
            "Report suspicious activity to cybercrime.gov.in or call 1930."
        ],
        "points_hi": [
            "भुगतान, OTP साझा करने, ऐप इंस्टॉल करने या पैसे ट्रांसफर करने से पहले रुकें।",
            "दावे की आधिकारिक वेबसाइट, ऐप या हेल्पलाइन से स्वतंत्र रूप से पुष्टि करें।",
            "संदिग्ध गतिविधि की cybercrime.gov.in पर रिपोर्ट करें या 1930 पर कॉल करें।"
        ]
    }


def fetch_and_generate_modules():
    """Fetch recent India scam news and insert up to two new live modules."""
    try:
        entries = _fetch_feed_entries()
    except Exception as exc:
        print(f"RSS fetch failed: {exc}")
        return {"inserted": 0, "error": "RSS unavailable"}

    if not entries:
        return {"inserted": 0, "message": "No matching threats found"}

    conn = get_db()
    inserted = 0
    try:
        cur = conn.cursor()
        cur.execute("UPDATE dynamic_modules SET is_active = FALSE WHERE expires_at <= CURRENT_TIMESTAMP")

        for entry in entries:
            if inserted >= 2:
                break

            source_hash = _hash_source(entry["url"], entry["title"])
            cur.execute("SELECT 1 FROM dynamic_modules WHERE source_url_hash = %s", (source_hash,))
            if cur.fetchone():
                continue

            try:
                generated = _generate_with_hugging_face(entry["title"], entry["url"])
            except Exception as exc:
                print(f"AI generation failed: {exc}")
                generated = None
            if not generated:
                generated = _fallback_module(entry["title"])

            expires_at = datetime.now(timezone.utc) + timedelta(days=14)
            cur.execute("""
                INSERT INTO dynamic_modules (
                    source_url, source_url_hash, title_en, title_hi,
                    intro_en, intro_hi, points_en, points_hi,
                    difficulty, published_at, expires_at, is_active
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, TRUE)
            """, (
                entry["url"], source_hash,
                generated["title_en"], generated["title_hi"],
                generated["intro_en"], generated["intro_hi"],
                json.dumps(generated["points_en"]), json.dumps(generated["points_hi"]),
                "beginner", datetime.now(timezone.utc), expires_at
            ))
            inserted += 1

        conn.commit()
        return {"inserted": inserted, "status": "ok"}
    except Exception as exc:
        conn.rollback()
        print(f"Dynamic module database update failed: {exc}")
        return {"inserted": 0, "error": "Database update failed"}
    finally:
        conn.close()
