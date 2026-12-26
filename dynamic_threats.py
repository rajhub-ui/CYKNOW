"""Lightweight RSS ingestion for current cyber-safety learning modules."""

import hashlib
import json
from datetime import datetime, timedelta
from xml.etree import ElementTree

import requests

from database import get_db


RSS_URL = (
    "https://news.google.com/rss/search?q=India+cyber+scam+OR+digital+arrest+OR+"
    "phishing+OR+mule+account+OR+APK+fraud&hl=en-IN&gl=IN&ceid=IN:en"
)
TITLE_KEYWORDS = (
    "digital arrest", "cbi", "police", "customs", "phishing", "otp", "upi",
    "mule", "apk", "kyc", "courier", "bank", "fraud",
)

CATEGORY_RULES = (
    ("digital_arrest", ("digital arrest", "cbi", "police", "customs")),
    ("malicious_app", ("apk", "malicious app", "fake app", "courier app")),
    ("mule_account", ("mule", "money mule", "bank account")),
    ("phishing", ("phishing", "otp", "upi", "kyc", "courier", "bank", "fraud")),
)

MODULE_TEMPLATES = {
    "digital_arrest": {
        "title_en": "Recognize a digital-arrest scam",
        "title_hi": "डिजिटल अरेस्ट धोखाधड़ी पहचानें",
        "intro_en": "Scammers may impersonate officials and use threats or urgency to pressure people. A news report is a reminder to pause and verify independently.",
        "intro_hi": "धोखेबाज़ अधिकारी बनकर धमकी या जल्दबाज़ी के जरिए दबाव डाल सकते हैं। यह खबर रुककर स्वतंत्र रूप से जांच करने की याद दिलाती है।",
        "points_en": [
            "No legitimate officer can demand money or secrecy over a video call.",
            "End the call and verify through an official website or published helpline.",
            "Never share OTPs or transfer money under pressure; report financial cybercrime at 1930.",
        ],
        "points_hi": [
            "कोई वैध अधिकारी वीडियो कॉल पर पैसे या गोपनीयता की मांग नहीं कर सकता।",
            "कॉल काटें और आधिकारिक वेबसाइट या प्रकाशित हेल्पलाइन से पुष्टि करें।",
            "दबाव में OTP साझा या पैसे ट्रांसफर न करें; वित्तीय साइबर अपराध की सूचना 1930 पर दें।",
        ],
    },
    "malicious_app": {
        "title_en": "Check an app before installing",
        "title_hi": "ऐप इंस्टॉल करने से पहले जांचें",
        "intro_en": "Fraud reports involving APK files or unfamiliar apps highlight the risk of installing software from unsolicited links.",
        "intro_hi": "APK फ़ाइलों या अनजान ऐप से जुड़ी धोखाधड़ी की खबरें अनचाहे लिंक से सॉफ़्टवेयर इंस्टॉल करने के जोखिम को दिखाती हैं।",
        "points_en": [
            "Install apps only from official app stores or the organization’s verified site.",
            "Treat requests for accessibility, SMS, screen-sharing, or remote-control access with caution.",
            "Do not open APK links sent by strangers; remove suspicious apps and contact your bank if needed.",
        ],
        "points_hi": [
            "ऐप केवल आधिकारिक ऐप स्टोर या संस्था की सत्यापित वेबसाइट से इंस्टॉल करें।",
            "Accessibility, SMS, स्क्रीन-शेयरिंग या रिमोट-कंट्रोल अनुमति की मांग पर सावधान रहें।",
            "अनजान लोगों के APK लिंक न खोलें; संदिग्ध ऐप हटाएं और जरूरत पर बैंक से संपर्क करें।",
        ],
    },
    "mule_account": {
        "title_en": "Avoid becoming a money mule",
        "title_hi": "मनी म्यूल बनने से बचें",
        "intro_en": "Fraud networks may recruit people to receive or move money through personal bank accounts, sometimes disguised as easy work.",
        "intro_hi": "धोखाधड़ी नेटवर्क आसान काम का झांसा देकर निजी बैंक खाते से पैसे मंगवाने या आगे भेजने के लिए लोगों को भर्ती कर सकते हैं।",
        "points_en": [
            "Never let another person use your bank account, UPI ID, or card to move funds.",
            "Do not forward money received from an unknown person, even if offered a commission.",
            "Contact your bank immediately about unexpected deposits and report suspicious requests.",
        ],
        "points_hi": [
            "किसी और को पैसे भेजने के लिए अपना बैंक खाता, UPI ID या कार्ड इस्तेमाल न करने दें।",
            "कमीशन के वादे पर भी अनजान व्यक्ति से मिले पैसे आगे न भेजें।",
            "अनचाही जमा राशि पर तुरंत बैंक से संपर्क करें और संदिग्ध अनुरोध की रिपोर्ट करें।",
        ],
    },
    "phishing": {
        "title_en": "Spot a phishing message",
        "title_hi": "फ़िशिंग संदेश पहचानें",
        "intro_en": "Scam messages often imitate banks, delivery services, or authorities to steal credentials or prompt unsafe payments.",
        "intro_hi": "धोखाधड़ी वाले संदेश अक्सर बैंक, डिलीवरी सेवा या अधिकारियों की नकल करके जानकारी चुराते या असुरक्षित भुगतान करवाते हैं।",
        "points_en": [
            "Check the sender and destination URL; do not trust a logo or urgent wording alone.",
            "Never share OTPs, PINs, passwords, or card details through a message or call.",
            "Open the official app or type the known website address yourself to verify a claim.",
        ],
        "points_hi": [
            "भेजने वाले और लिंक का पता जांचें; केवल लोगो या जल्दबाज़ी वाले शब्दों पर भरोसा न करें।",
            "संदेश या कॉल पर OTP, PIN, पासवर्ड या कार्ड विवरण कभी साझा न करें।",
            "दावे की पुष्टि के लिए आधिकारिक ऐप खोलें या जानी-पहचानी वेबसाइट खुद टाइप करें।",
        ],
    },
}


def _get_category(title):
    lowered = title.lower()
    for category, keywords in CATEGORY_RULES:
        if any(keyword in lowered for keyword in keywords):
            return category
    return "phishing"


def _fetch_matching_articles():
    response = requests.get(RSS_URL, timeout=10, stream=True)
    try:
        response.raise_for_status()
        feed_data = bytearray()
        max_feed_bytes = 2 * 1024 * 1024
        for chunk in response.iter_content(chunk_size=65536):
            if len(feed_data) + len(chunk) > max_feed_bytes:
                raise ValueError("RSS feed exceeded the 2 MiB safety limit")
            feed_data.extend(chunk)
    finally:
        response.close()
    root = ElementTree.fromstring(bytes(feed_data))
    articles = []

    for item in root.findall("./channel/item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        if not title or not link:
            continue
        lowered_title = title.lower()
        if not any(keyword in lowered_title for keyword in TITLE_KEYWORDS):
            continue
        source = item.find("source")
        source_name = (source.text or "").strip() if source is not None else "Google News"
        articles.append({"title": title, "url": link, "source_name": source_name})
    return articles


def fetch_and_store_live_threats(max_items=2):
    """Fetch and store at most two new bilingual threat modules; return insert count."""
    try:
        item_limit = max(0, min(int(max_items), 2))
        if item_limit == 0:
            return 0
        articles = _fetch_matching_articles()
    except Exception as exc:
        print(f"Live threat RSS fetch failed: {exc}")
        return 0

    conn = None
    inserted = 0
    try:
        conn = get_db()
        cur = conn.cursor()
        for article in articles:
            if inserted >= item_limit:
                break

            url_hash = hashlib.sha256(article["url"].encode("utf-8")).hexdigest()
            cur.execute("SELECT 1 FROM dynamic_modules WHERE url_hash = %s", (url_hash,))
            if cur.fetchone():
                continue

            category = _get_category(article["title"])
            module = MODULE_TEMPLATES.get(category, MODULE_TEMPLATES["phishing"])
            expires_at = datetime.now() + timedelta(days=14)
            cur.execute(
                """
                INSERT INTO dynamic_modules (
                    url_hash, category, title_en, title_hi, intro_en, intro_hi,
                    points_en, points_hi, source_url, source_name, published_at,
                    expires_at, is_active
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, TRUE)
                ON CONFLICT DO NOTHING
                """,
                (
                    url_hash, category,
                    f"{module['title_en']}: {article['title'][:140]}",
                    module["title_hi"], module["intro_en"], module["intro_hi"],
                    json.dumps(module["points_en"], ensure_ascii=False),
                    json.dumps(module["points_hi"], ensure_ascii=False),
                    article["url"], article["source_name"], datetime.now(), expires_at,
                ),
            )
            if cur.rowcount:
                inserted += 1

        conn.commit()
        return inserted
    except Exception as exc:
        if conn is not None:
            try:
                conn.rollback()
            except Exception:
                pass
        print(f"Live threat database update failed: {exc}")
        return 0
    finally:
        if conn is not None:
            try:
                conn.close()
            except Exception as exc:
                print(f"Live threat database connection close failed: {exc}")
