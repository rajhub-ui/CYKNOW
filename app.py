import os
from dotenv import load_dotenv

from triage import analyze_scam_message

# Load environment variables from .env file
load_dotenv()

from datetime import datetime, timezone, timedelta
from flask import Flask, jsonify, request, render_template, g, session, redirect, url_for
from functools import wraps
from flask_cors import CORS
from database import init_db, get_db
from auth import hash_password, verify_password, create_token, token_required, SECRET_KEY
import jwt
import json
import random
import smtplib
from email.mime.text import MIMEText
from flask_dance.contrib.google import make_google_blueprint, google
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from mule_content import MULE_SCENARIO

# Content Imports
from phishing_content import PHISHING_QUESTIONS
from digital_arrest_scam import DIGITAL_ARREST_SCENARIO
from contact_content import GOVT_CONTACTS
from malicious_app_content import APP_QUESTIONS
from learning_content import LEARNING_MODULES
from translations import TRANSLATIONS
from werkzeug.middleware.proxy_fix import ProxyFix
import requests # Make sure this is imported at the top of app.py
import hmac
from dynamic_threats import fetch_and_store_live_threats
import asyncio
import base64
import os
import edge_tts
from flask import jsonify, request  # merge with your existing flask imports
from groq import Groq

app = Flask(__name__)

groq_client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

EXPERT_PROMPT = """
You are the CyberFit AI Cyber Expert helping Indian users stay safe from digital arrest scams, phishing, mule accounts, and malicious apps.
Reply in the exact language the user asks (English, Hindi, or Hinglish).
Keep replies short (2 to 3 clear sentences) so they sound natural when spoken aloud.
Always remind users to report cyber fraud in India at helpline 1930 or cybercrime.gov.in when relevant.
"""


async def generate_expert_voice(text: str, lang: str) -> str:
    voice = "hi-IN-MadhurNeural" if lang == "hi" else "en-IN-PrabhatNeural"
    communicate = edge_tts.Communicate(text, voice)
    audio_bytes = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_bytes += chunk["data"]
    return base64.b64encode(audio_bytes).decode("utf-8")


@app.route("/ask-expert", methods=["POST"])
def ask_expert():
    data = request.get_json() or {}
    user_text = data.get("text", "").strip()
    lang = data.get("lang", "en")

    if not user_text:
        return jsonify({"error": "Empty question"}), 400

    history = data.get("history", [])
    conversation = []
    if isinstance(history, list):
        for message in history[-12:]:
            if not isinstance(message, dict):
                continue
            role = message.get("role")
            content = message.get("content")
            if role in {"user", "assistant"} and isinstance(content, str) and content.strip():
                conversation.append({"role": role, "content": content[:2000]})

    chat = groq_client.chat.completions.create(
       model=os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b"),

        messages=[
            {"role": "system", "content": EXPERT_PROMPT},
            *conversation,
            {"role": "user", "content": user_text},
        ],
        max_tokens=180,
    )
    reply = chat.choices[0].message.content.strip()
    audio_b64 = asyncio.run(generate_expert_voice(reply, lang))
    return jsonify({"reply": reply, "audio": audio_b64})

#app = Flask(__name__)

limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["200 per day", "50 per hour"], # Global limits for the whole app
    storage_uri="memory://", # Stores limits in RAM (perfect for Render's free tier)
    strategy="fixed-window"
)

app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)
CORS(app)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'fallback-secret-key')

# ============ GOOGLE OAUTH SETUP ============
os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1' # For local testing only
os.environ['OAUTHLIB_RELAX_TOKEN_SCOPE'] = '1'

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")

google_bp = make_google_blueprint(
    client_id=GOOGLE_CLIENT_ID,
    client_secret=GOOGLE_CLIENT_SECRET,
    redirect_to="google_authorized",
    scope=[
        "openid",
        "https://www.googleapis.com/auth/userinfo.email",
        "https://www.googleapis.com/auth/userinfo.profile"
    ],
    reprompt_select_account=True
)
app.register_blueprint(google_bp, url_prefix="/login")

# ============ EMAIL OTP SENDER ============
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")

def send_email_otp(receiver_email, otp):
    api_key = os.getenv("RESEND_API_KEY")
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    data = {
        "from": "CyberFit Security <onboarding@resend.dev>", # Resend's free testing domain
        "to": [receiver_email],
        "subject": "CyberFit - Your Verification Code",
        "html": f"""
            <div style="font-family: Arial, sans-serif; padding: 20px; text-align: center;">
                <h2 style="color: #1a237e;">Welcome to CyberFit!</h2>
                <p>Your verification code is:</p>
                <h1 style="font-size: 32px; letter-spacing: 5px; color: #111;">{otp}</h1>
                <p style="color: #666; font-size: 14px;">This code expires in 10 minutes.</p>
            </div>
        """
    }
    
    try:
        response = requests.post("https://api.resend.com/emails", headers=headers, json=data)
        if response.status_code == 200:
            print(f"✅ Email successfully sent to {receiver_email}")
        else:
            print(f"❌ Resend API Error: {response.text}")
    except Exception as e:
        print(f"❌ Error sending email via API: {e}")
with app.app_context():
    init_db()

# ============ TRANSLATIONS & CONTEXT ============
@app.route('/set_language/<lang>')
def set_language(lang):
    if lang in TRANSLATIONS:
        session['lang'] = lang
    return redirect(request.referrer or '/dashboard')

@app.context_processor
def inject_translations():
    current_lang = session.get('lang')
    show_popup = False
    if not current_lang:
        current_lang = 'en'
        show_popup = True
    return dict(
        t=TRANSLATIONS[current_lang], 
        current_lang=current_lang, 
        show_lang_popup=show_popup
    )


# ============ BASIC ROUTES ============
@app.route('/api/health')
def health():
    return jsonify({
        'status': 'ok',
        'message': 'CyberFit backend is running',
        'timestamp': datetime.now(timezone.utc).isoformat()
    })

@app.route('/api/db-check')
def db_check():
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute("SELECT table_name FROM information_schema.tables WHERE table_schema='public'")
        tables = [row['table_name'] for row in cur.fetchall()]
        return jsonify({'status': 'ok', 'tables': tables})
    finally:
        conn.close()


# ============ AUTH ROUTES ============
def token_or_session_required(f):
    """Authenticate with a valid JWT, or fall back to the active Flask session."""
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get('Authorization', '')
        if auth_header.startswith('Bearer '):
            token = auth_header.split(' ', 1)[1].strip()
            try:
                payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
                g.user_id = payload['user_id']
                g.user_email = payload['email']
                return f(*args, **kwargs)
            except jwt.InvalidTokenError:
                # Expired or otherwise invalid JWT: a valid Flask session may still authenticate.
                pass
            except (KeyError, TypeError):
                pass

        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'Authentication required'}), 401

        conn = get_db()
        try:
            cur = conn.cursor()
            cur.execute('SELECT email FROM users WHERE id = %s', (user_id,))
            user = cur.fetchone()
            if not user:
                return jsonify({'error': 'User not found'}), 401
            g.user_id = user_id
            g.user_email = user['email']
        finally:
            conn.close()
        return f(*args, **kwargs)
    return decorated


def admin_required(f):
    """Allow the configured admin email or a user with the admin database role."""
    @wraps(f)
    def decorated(*args, **kwargs):
        if g.get('user_email') == 'admin@cyberfit.com':
            return f(*args, **kwargs)

        conn = get_db()
        try:
            cur = conn.cursor()
            cur.execute('SELECT role FROM users WHERE id = %s', (g.user_id,))
            user = cur.fetchone()
            if not user or user.get('role') != 'admin':
                return jsonify({'error': 'Admin access required'}), 403
        finally:
            conn.close()
        return f(*args, **kwargs)
    return decorated


@app.route('/api/auth/refresh', methods=['POST'])
def refresh_auth_token():
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'error': 'Authentication required'}), 401

    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute('SELECT email FROM users WHERE id = %s', (user_id,))
        user = cur.fetchone()
        if not user:
            return jsonify({'error': 'User not found'}), 401
        return jsonify({'token': create_token(user_id, user['email'])})
    finally:
        conn.close()


def _otp_is_expired(otp_expiry):
    if not otp_expiry:
        return True
    if isinstance(otp_expiry, str):
        try:
            otp_expiry = datetime.fromisoformat(otp_expiry.strip().replace('Z', '+00:00'))
        except ValueError:
            return True
    if not isinstance(otp_expiry, datetime):
        return True
    if otp_expiry.tzinfo is not None:
        return datetime.now(timezone.utc) > otp_expiry.astimezone(timezone.utc)
    return datetime.now() > otp_expiry


@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json(silent=True) or {}
    name = (data.get('name') or '').strip()
    email = (data.get('email') or '').strip().lower()
    password = data.get('password') or ''

    if not name or not email or not password:
        return jsonify({'error': 'name, email, and password are required'}), 400
    if len(password) < 6:
        return jsonify({'error': 'Password must be at least 6 characters'}), 400
    if '@' not in email or '.' not in email.split('@')[-1]:
        return jsonify({'error': 'Invalid email format'}), 400

    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute('SELECT id, is_verified FROM users WHERE email = %s', (email,))
        existing = cur.fetchone()

        otp = str(random.randint(100000, 999999))
        expiry = datetime.now() + timedelta(minutes=10)

        if existing:
            if existing['is_verified'] == 1:
                return jsonify({'error': 'Email already registered. Please log in.'}), 409

            # Existing unverified account -> resend OTP and update name/password
            password_hash = hash_password(password)
            cur.execute(
                'UPDATE users SET name = %s, password_hash = %s, otp_code = %s, otp_expiry = %s WHERE id = %s',
                (name, password_hash, otp, expiry, existing['id'])
            )
            conn.commit()
            user_id = existing['id']
        else:
            password_hash = hash_password(password)
            cur.execute(
                'INSERT INTO users (name, email, password_hash, is_verified, otp_code, otp_expiry) '
                'VALUES (%s, %s, %s, 0, %s, %s) RETURNING id',
                (name, email, password_hash, otp, expiry)
            )
            user_id = cur.fetchone()['id']
            conn.commit()

        # Send real OTP via Brevo
        send_email_otp(email, otp)

        return jsonify({
            'message': 'Registration successful. Please verify the OTP sent to your email.',
            'requires_verification': True,
            'user_id': user_id,
            'email': email
        }), 201
    finally:
        conn.close()

@app.route('/api/auth/login', methods=['POST'])
@limiter.limit("5 per minute")
def login():
    data = request.get_json(silent=True) or {}
    email = (data.get('email') or '').strip().lower()
    password = data.get('password') or ''

    if not email or not password:
        return jsonify({'error': 'email and password are required'}), 400

    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute(
            'SELECT id, name, email, password_hash, is_verified FROM users WHERE email = %s',
            (email,)
        )
        user = cur.fetchone()

        if not user:
            return jsonify({'error': 'Account not found. Please sign up.'}), 401

        if user['password_hash'] == 'OAUTH_USER_NO_PASSWORD':
            return jsonify({'error': 'This account was created with Google. Please use "Continue with Google".'}), 401

        if not verify_password(password, user['password_hash']):
            return jsonify({'error': 'Invalid password. Please try again.'}), 401

        # If email is not verified yet, generate + send OTP and require verification
        if user['is_verified'] != 1:
            otp = str(random.randint(100000, 999999))
            expiry = datetime.now() + timedelta(minutes=10)
            cur.execute(
                'UPDATE users SET otp_code = %s, otp_expiry = %s WHERE id = %s',
                (otp, expiry, user['id'])
            )
            conn.commit()
            send_email_otp(email, otp)
            return jsonify({
                'message': 'Email not verified. A new OTP has been sent.',
                'requires_verification': True,
                'user_id': user['id'],
                'email': email
            }), 200

        token = create_token(user['id'], user['email'])
        session['user_id'] = user['id']

        return jsonify({
            'message': 'Login successful',
            'token': token,
            'user': {'id': user['id'], 'name': user['name'], 'email': user['email']}
        })
    finally:
        conn.close()

@app.route('/api/auth/me')
@token_required
def me():
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute(
            'SELECT id, name, email, language, created_at FROM users WHERE id = %s', (g.user_id,)
        )
        user = cur.fetchone()
        if not user:
            return jsonify({'error': 'User not found'}), 404
        return jsonify({'user': dict(user)})
    finally:
        conn.close()


# ============ PAGES & MODULES ============
@app.route('/test')
def test_page():
    return render_template('auth_test.html')

@app.route('/verify-email', methods=['GET', 'POST'])
def verify_email():
    user_id = request.values.get('user_id', type=int)
    error = None
    email = None

    if not user_id:
        return render_template('verify_email.html', user_id='', email=email,
                               error='Verification session not found. Please sign up or log in again.'), 400

    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute(
            'SELECT id, email, is_verified, otp_code, otp_expiry FROM users WHERE id = %s',
            (user_id,)
        )
        user = cur.fetchone()
        if not user:
            error = 'Account not found. Please sign up or log in again.'
        else:
            email = user['email']

        if request.method == 'POST' and user:
            if user['is_verified'] == 1:
                return redirect('/test')

            submitted_otp = request.form.get('otp_code', '').strip()
            stored_otp = user['otp_code']
            if (not stored_otp or not submitted_otp
                    or not hmac.compare_digest(str(stored_otp), str(submitted_otp))):
                error = 'Invalid OTP code. Please try again.'
            elif _otp_is_expired(user['otp_expiry']):
                error = 'OTP has expired. Please request a new one.'
            else:
                cur.execute(
                    'UPDATE users SET is_verified = 1, otp_code = NULL, otp_expiry = NULL WHERE id = %s',
                    (user_id,)
                )
                conn.commit()
                session['user_id'] = user_id
                token = create_token(user_id, user['email'])
                return redirect(f'/dashboard?token={token}')
    finally:
        conn.close()

    return render_template('verify_email.html', user_id=user_id, email=email, error=error)

@app.route('/api/auth/resend-otp', methods=['POST'])
def resend_otp():
    data = request.get_json(silent=True) or {}
    try:
        user_id = int(data.get('user_id'))
    except (TypeError, ValueError):
        return jsonify({'error': 'A valid user_id is required'}), 400

    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute('SELECT id, email, is_verified FROM users WHERE id = %s', (user_id,))
        user = cur.fetchone()
        if not user:
            return jsonify({'error': 'User not found'}), 404
        if user['is_verified'] == 1:
            return jsonify({'message': 'Email is already verified.'}), 200

        otp = str(random.randint(100000, 999999))
        expiry = datetime.now() + timedelta(minutes=10)
        cur.execute(
            'UPDATE users SET otp_code = %s, otp_expiry = %s WHERE id = %s',
            (otp, expiry, user_id)
        )
        conn.commit()
        send_email_otp(user['email'], otp)
        return jsonify({'message': 'A new verification code has been sent.'}), 200
    finally:
        conn.close()

@app.route('/phishing')
def phishing_page():
    if 'user_id' not in session: return redirect('/test')
    return render_template('phishing.html')

@app.route('/digital-arrest')
def digital_arrest_page():
    if 'user_id' not in session: return redirect('/test')
    return render_template('digital_arrest.html')

@app.route('/malicious-app')
def malicious_app_page():
    if 'user_id' not in session: return redirect('/test')
    return render_template('malicious_app.html')

@app.route('/contacts')
def contacts_page():
    return render_template('contacts.html', contacts=GOVT_CONTACTS)


# ============ DASHBOARD & SURVEY ============
@app.route('/')
def home():
    is_logged_in = 'user_id' in session
    return render_template('home.html', is_logged_in=is_logged_in)

@app.route('/dashboard')
def dashboard_page():
    return render_template('dashboard.html')


@app.route('/admin')
def admin_page():
    if 'user_id' not in session:
        return redirect('/test')
    return render_template('admin.html')


@app.route('/api/admin/stats')
@token_required
@admin_required
def admin_stats():
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute('SELECT COUNT(*) AS total FROM users')
        total_users = cur.fetchone()['total']

        cur.execute('SELECT COUNT(*) AS total FROM attempts')
        total_attempts = cur.fetchone()['total']

        cur.execute('SELECT COUNT(*) AS total FROM dynamic_modules WHERE is_active = TRUE')
        live_modules = cur.fetchone()['total']

        cur.execute('SELECT COUNT(*) AS total FROM triage_telemetry')
        triage_count = cur.fetchone()['total']

        cur.execute(
            'SELECT module_type, AVG(score) AS avg_score, COUNT(*) AS attempt_count '
            'FROM attempts GROUP BY module_type ORDER BY module_type'
        )
        module_stats = [
            {
                'module_type': row['module_type'],
                'avg_score': float(row['avg_score']) if row['avg_score'] is not None else 0,
                'attempt_count': row['attempt_count'],
            }
            for row in cur.fetchall()
        ]

        cur.execute(
            'SELECT risk_level, COUNT(*) AS count FROM triage_telemetry '
            'GROUP BY risk_level ORDER BY risk_level'
        )
        risk_dist = {row['risk_level'] or 'Unknown': row['count'] for row in cur.fetchall()}

        cur.execute('SELECT detected_pillars FROM triage_telemetry')
        pillar_counts = {}
        for row in cur.fetchall():
            pillars = row['detected_pillars']
            if isinstance(pillars, str):
                try:
                    pillars = json.loads(pillars)
                except (TypeError, ValueError):
                    continue
            if isinstance(pillars, str):
                pillars = [pillars]
            if not isinstance(pillars, (list, tuple, set)):
                continue
            for pillar in pillars:
                if isinstance(pillar, str) and pillar.strip():
                    name = pillar.strip()
                    pillar_counts[name] = pillar_counts.get(name, 0) + 1

        cur.execute(
            'SELECT name, email, role, created_at FROM users '
            'ORDER BY created_at DESC NULLS LAST, id DESC LIMIT 6'
        )
        recent_users = []
        for row in cur.fetchall():
            recent_users.append({
                'name': row['name'],
                'email': row['email'],
                'role': row['role'],
                'created_at': row['created_at'].isoformat() if row['created_at'] else None,
            })

        return jsonify({
            'total_users': total_users,
            'total_attempts': total_attempts,
            'live_modules': live_modules,
            'triage_count': triage_count,
            'module_stats': module_stats,
            'risk_dist': risk_dist,
            'pillar_counts': pillar_counts,
            'recent_users': recent_users,
        })
    finally:
        conn.close()


@app.route('/api/dashboard')
@token_or_session_required
def api_dashboard():
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute(
            'SELECT name, difficulty_level FROM users WHERE id = %s', (g.user_id,)
        )
        user = cur.fetchone()
        
        cur.execute(
            'SELECT module_type, score, attempted_at FROM attempts '
            'WHERE user_id = %s ORDER BY attempted_at ASC', (g.user_id,)
        )
        attempts = cur.fetchall()

        attempts_list = [dict(a) for a in attempts]
        module_scores = {}
        for a in attempts_list:
            module_scores[a['module_type']] = a['score']
        
        overall_score = int(sum(module_scores.values()) / len(module_scores)) if module_scores else 0

        return jsonify({
            'user_name': user['name'] if user else 'User',
            'difficulty_level': user['difficulty_level'] if user else 'unassessed',
            'overall_score': overall_score,
            'modules_completed': len(module_scores),
            'attempts': attempts_list
        })
    finally:
        conn.close()

@app.route('/logout')
def logout():
    session.clear() 
    return redirect('/test')

@app.route('/survey')
def survey_page():
    return render_template('survey.html')

@app.route('/api/survey/submit', methods=['POST'])
@token_required
def survey_submit():
    data = request.get_json(silent=True) or {}
    level = data.get('level', 'beginner')
    
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute('UPDATE users SET difficulty_level = %s WHERE id = %s', (level, g.user_id))
        conn.commit()
    finally:
        conn.close()
        
    return jsonify({'status': 'ok', 'level': level})

@app.route('/learning')
def learning_page():
    user_id = session.get('user_id')
    if not user_id:
        return redirect('/test')

    try:
        fetch_and_store_live_threats(max_items=1)
    except Exception as exc:
        print(f"Live threat refresh skipped: {exc}")

    conn = get_db()
    live_modules = []
    try:
        cur = conn.cursor()
        cur.execute('SELECT difficulty_level FROM users WHERE id = %s', (user_id,))
        user = cur.fetchone()
        level = user['difficulty_level'] if user else 'unassessed'

        if level != 'unassessed':
            lang = session.get('lang', 'en')
            cur.execute("""
                SELECT id, category, title_en, title_hi, intro_en, intro_hi,
                       points_en, points_hi, published_at
                FROM dynamic_modules
                WHERE is_active = TRUE
                  AND (expires_at IS NULL OR expires_at > NOW())
                ORDER BY published_at DESC
                LIMIT 3
            """)
            for row in cur.fetchall():
                points = row[f'points_{lang}'] or row['points_en']
                if isinstance(points, str):
                    try:
                        points = json.loads(points)
                    except Exception:
                        points = []
                live_modules.append({
                    'id': row['id'],
                    'title': row[f'title_{lang}'] or row['title_en'],
                    'intro': row[f'intro_{lang}'] or row['intro_en'],
                    'points': points,
                    'category': row['category'] or 'phishing',
                    'published_at': row['published_at']
                })
    except Exception as exc:
        print(f"Learning page live-module load failed: {exc}")
        level = 'unassessed'
    finally:
        conn.close()

    if level == 'unassessed':
        return redirect('/survey')

    lang = session.get('lang', 'en')

    tailored_modules = {}
    for module_key, tiers in LEARNING_MODULES.items():
        tailored_modules[module_key] = tiers.get(level, tiers['beginner'])[lang]

    return render_template(
        'learning.html',
        modules=tailored_modules,
        live_modules=live_modules,
        user_level=level
    )


@app.route('/learn/live/<int:module_id>')
def learn_live_module(module_id):
    user_id = session.get('user_id')
    if not user_id:
        return redirect('/test')

    lang = session.get('lang', 'en')
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute("""
            SELECT title_en, title_hi, intro_en, intro_hi, points_en, points_hi
            FROM dynamic_modules
            WHERE id = %s AND is_active = TRUE
              AND (expires_at IS NULL OR expires_at > NOW())
        """, (module_id,))
        row = cur.fetchone()
        if not row:
            return redirect('/learning')

        points = row[f'points_{lang}'] or row['points_en']
        if isinstance(points, str):
            try:
                points = json.loads(points)
            except Exception:
                points = []
        module_data = {
            'title': row[f'title_{lang}'] or row['title_en'],
            'intro': row[f'intro_{lang}'] or row['intro_en'],
            'points': points,
            'image': ''
        }
        return render_template(
            'learn_module.html',
            module=module_data,
            module_key=f'live_{module_id}',
            user_level='live'
        )
    except Exception as exc:
        print(f"Live learning module failed: {exc}")
        return redirect('/learning')
    finally:
        conn.close()
@app.route('/api/phishing/questions')
@token_required
def phishing_questions():
    sanitized = [{
        'id': q['id'], 'sender_name': q['sender_name'], 'sender_email': q['sender_email'],
        'subject': q['subject'], 'body': q['body'],
    } for q in PHISHING_QUESTIONS]
    return jsonify({'questions': sanitized})

@app.route('/api/phishing/submit', methods=['POST'])
@token_required
def phishing_submit():
    data = request.get_json(silent=True) or {}
    answers = data.get('answers', [])
    if len(answers) != len(PHISHING_QUESTIONS):
        return jsonify({'error': 'Please answer all questions'}), 400

    answer_map = {a['id']: a['choice'] for a in answers if 'id' in a and 'choice' in a}
    results = []
    correct_count = 0
    for q in PHISHING_QUESTIONS:
        user_choice = answer_map.get(q['id'], '')
        is_correct = user_choice == q['answer']
        if is_correct: correct_count += 1
        results.append({
            'id': q['id'], 'user_choice': user_choice, 'correct_answer': q['answer'],
            'is_correct': is_correct, 'red_flags': q['red_flags'], 'explanation': q['explanation'],
        })

    score = int((correct_count / len(PHISHING_QUESTIONS)) * 100)
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute(
            'INSERT INTO attempts (user_id, module_type, score, answers_json) VALUES (%s, %s, %s, %s)',
            (g.user_id, 'phishing', score, json.dumps(answer_map))
        )
        conn.commit()
    finally:
        conn.close()
    return jsonify({'score': score, 'correct_count': correct_count, 'total': len(PHISHING_QUESTIONS), 'results': results})

@app.route('/api/digital-arrest/scenario')
@token_required
def digital_arrest_scenario():
    return jsonify(DIGITAL_ARREST_SCENARIO)

@app.route('/api/digital-arrest/submit', methods=['POST'])
@token_required
def digital_arrest_submit():
    data = request.get_json(silent=True) or {}
    score = int(data.get('score', 0))
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute(
            'INSERT INTO attempts (user_id, module_type, score, answers_json) VALUES (%s, %s, %s, %s)',
            (g.user_id, 'digital_arrest', score, json.dumps({'completed': True}))
        )
        conn.commit()
    finally:
        conn.close()
    return jsonify({'status': 'ok'})

@app.route('/api/malicious-app/questions')
@token_required
def malicious_app_questions():
    sanitized = [{
        'id': q['id'], 'app_name': q['app_name'], 'developer': q['developer'],
        'icon': q['icon'], 'description': q['description'], 'permissions': q['permissions'],
        'answer': q['answer'], 'red_flags': q['red_flags'], 'explanation': q['explanation']
    } for q in APP_QUESTIONS]
    return jsonify({'questions': sanitized})

@app.route('/api/malicious-app/submit', methods=['POST'])
@token_required
def malicious_app_submit():
    data = request.get_json(silent=True) or {}
    answers = data.get('answers', [])
    answer_map = {a['id']: a['choice'] for a in answers if 'id' in a and 'choice' in a}
    results = []
    correct_count = 0
    for q in APP_QUESTIONS:
        user_choice = answer_map.get(q['id'], '')
        is_correct = user_choice == q['answer']
        if is_correct: correct_count += 1
        results.append({
            'id': q['id'], 'user_choice': user_choice, 'correct_answer': q['answer'],
            'is_correct': is_correct, 'explanation': q['explanation']
        })

    score = int((correct_count / len(APP_QUESTIONS)) * 100)
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute(
            'INSERT INTO attempts (user_id, module_type, score, answers_json) VALUES (%s, %s, %s, %s)',
            (g.user_id, 'malicious_app', score, json.dumps(answer_map))
        )
        conn.commit()
    finally:
        conn.close()
    return jsonify({'score': score, 'results': results})


# ============ GOOGLE LOGIN & OTP FLOW ============

@app.route('/google_callback')
@app.route('/google_callback')
def google_authorized():
    if not google.authorized:
        return redirect(url_for("google.login"))
    
    resp = google.get("/oauth2/v1/userinfo")
    if not resp.ok:
        return "Failed to fetch user info", 400
        
    user_info = resp.json()
    email = user_info['email']
    name = user_info.get('name', 'User')
    google_id = user_info['id']

    conn = get_db()
    try:
        cur = conn.cursor()
        # Check if the user exists
        cur.execute('SELECT * FROM users WHERE email = %s OR google_id = %s', (email, google_id))
        user = cur.fetchone()
        
        if user:
            # If they exist but are somehow unverified, verify them now
            if not user['is_verified']:
                cur.execute('UPDATE users SET is_verified = 1, otp_code = NULL WHERE id = %s', (user['id'],))
                conn.commit()
            
            user_id = user['id']
        else:
            # Create new user and INSTANTLY verify them since Google already did
            cur.execute(
                'INSERT INTO users (name, email, google_id, is_verified) VALUES (%s, %s, %s, 1) RETURNING id', 
                (name, email, google_id)
            )
            conn.commit()
            user_id = cur.fetchone()['id']

        # Generate JWT token and log them in immediately
        token = create_token(user_id, email)
        session['user_id'] = user_id
        
        # Send them straight to the dashboard
        return redirect(f'/dashboard?token={token}')
        
    finally:
        conn.close()

# ============ REPORTING ============
@app.route('/api/report-1930', methods=['POST'])
def generate_report():
    data = request.get_json(silent=True) or {}
    scam_type = data.get('scam_type', 'Unknown')
    description = data.get('description', 'No additional details provided.')

    report_text = f"""--- NATIONAL CYBER CRIME REPORTING PORTAL (MOCK) ---
To: 1930 / cybercrime.gov.in
Date: {datetime.now().strftime('%d-%b-%Y')}

SUBJECT: Report of {scam_type}

DESCRIPTION OF INCIDENT:
{description}

SUSPECT DETAILS:
[If available, enter phone number, email, or UPI ID here]

I request the authorities to take immediate action to prevent financial loss and track the perpetrators.
--- END OF REPORT ---"""

    return jsonify({'report_text': report_text})

@app.route('/triage')
def triage_page():
    return render_template('triage.html')
@app.route('/api/obine/chat', methods=['POST'])
@token_or_session_required
@limiter.limit("10 per minute")
def obine_chat():
    data = request.get_json(silent=True) or {}
    text = (data.get('text') or '').strip()
    lang = data.get('lang') or session.get('lang', 'en')

    if not text:
        return jsonify({'error': 'Message required'}), 400

    lower = text.lower()

    # Conversational intents
    if "1930" in lower or "report" in lower or "helpline" in lower:
        if lang == 'hi':
            reply = ("1930 भारत की राष्ट्रीय साइबर अपराध हेल्पलाइन है। यदि आपके साथ ऑनलाइन धोखाधड़ी हुई है, "
                     "तुरंत 1930 पर कॉल करें या cybercrime.gov.in पर शिकायत दर्ज करें। कॉल काटें और OTP/पैसे शेयर न करें।")
        else:
            reply = ("1930 is India's National Cyber Crime Helpline. If you lost money or were targeted by a cyber scam, "
                     "call 1930 immediately and file a complaint at cybercrime.gov.in. Never share OTP or pay clearance fees.")
        return jsonify({
            'reply': reply,
            'risk_level': 'Info',
            'explanation': reply,
            'detected_pillars': []
        })

    if any(g in lower for g in ["hi", "hello", "namaste", "who are you", "obine"]):
        reply = ("नमस्ते! मैं ओबिन (Obine) हूँ, आपका AI साइबर सुरक्षा सहायक। कोई संदिग्ध कॉल या संदेश यहाँ भेजें।"
                 if lang == 'hi' else
                 "Hello! I am Obine, your AI cyber safety guardian. Paste a suspicious call or message here and I will analyze it.")
        return jsonify({'reply': reply, 'risk_level': 'Info', 'explanation': reply, 'detected_pillars': []})

    # Otherwise run the real Hybrid Heuristic + Hugging Face Triage engine
    result = analyze_scam_message(text)
    pillars = ', '.join(result.get('detected_pillars', [])) or 'None'
    if lang == 'hi':
        reply = (f"जोखिम स्तर: {result['risk_level']}। {result['explanation']} "
                 f"पहचाने गए तरीके: {pillars}। यदि यह वीडियो कॉल या भुगतान की मांग है, तो तुरंत फोन काटें और 1930 पर कॉल करें।")
    else:
        reply = (f"Risk Level: {result['risk_level']}. {result['explanation']} Detected tactics: {pillars}. "
                 f"If this is a live call demanding money or secrecy, hang up now and call 1930.")
    return jsonify({
        'reply': reply,
        'risk_level': result['risk_level'],
        'explanation': result['explanation'],
        'detected_pillars': result.get('detected_pillars', [])
    })

@app.route('/api/triage/analyze', methods=['POST'])
@token_or_session_required
@limiter.limit("5 per minute")
def analyze_text():
    from triage import analyze_scam_message
    data = request.get_json(silent=True) or {}
    text = data.get('text', '')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400

    result = analyze_scam_message(text)
    telemetry_conn = None
    try:
        telemetry_conn = get_db()
        telemetry_cur = telemetry_conn.cursor()
        telemetry_cur.execute(
            'INSERT INTO triage_telemetry (risk_level, detected_pillars, event_type) '
            'VALUES (%s, %s, %s)',
            (
                result.get('risk_level', 'Unknown'),
                json.dumps(result.get('detected_pillars', [])),
                'triage_analysis',
            )
        )
        telemetry_conn.commit()
    except Exception as exc:
        if telemetry_conn is not None:
            try:
                telemetry_conn.rollback()
            except Exception:
                pass
        print(f"Triage telemetry insert skipped: {exc}")
    finally:
        if telemetry_conn is not None:
            try:
                telemetry_conn.close()
            except Exception as exc:
                print(f"Triage telemetry connection close failed: {exc}")
    return jsonify(result)

@app.route('/report')
def report_page():
    return render_template('report.html')

@app.errorhandler(429)
def ratelimit_handler(e):
    return jsonify({
        'error': 'Whoa there! You are analyzing messages too fast. Please wait 60 seconds and try again.'
    }), 429

@app.route('/api/mule/questions')
@token_required
def mule_questions():
    # Get user's difficulty level and language
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute('SELECT difficulty_level FROM users WHERE id = %s', (g.user_id,))
        user = cur.fetchone()
        level = user['difficulty_level'] if user and user['difficulty_level'] != 'unassessed' else 'beginner'
    finally:
        conn.close()

    lang = session.get('lang', 'en')
    
    # Get the specific scenario based on level and language
    scenario = MULE_SCENARIO.get(level, MULE_SCENARIO['beginner'])[lang]
    return jsonify(scenario)

@app.route('/api/mule/submit', methods=['POST'])
@token_required
def mule_submit():
    data = request.get_json(silent=True) or {}
    score = int(data.get('score', 0))
    
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute(
            'INSERT INTO attempts (user_id, module_type, score, answers_json) VALUES (%s, %s, %s, %s)',
            (g.user_id, 'mule_account', score, json.dumps({'completed': True}))
        )
        conn.commit()
    finally:
        conn.close()
    return jsonify({'status': 'ok'})

@app.route('/mule-account')
def mule_account_page():
    if 'user_id' not in session: return redirect('/test')
    return render_template('mule_account.html')

# ============ FORGOT PASSWORD FLOW ============

@app.route('/forgot-password')
def forgot_password_page():
    return render_template('forgot_password.html')

@app.route('/reset-password')
def reset_password_page():
    return render_template('reset_password.html')

@app.route('/api/auth/forgot-password', methods=['POST'])
def forgot_password():
    data = request.get_json(silent=True) or {}
    email = (data.get('email') or '').strip().lower()

    if not email:
        return jsonify({'error': 'Email is required'}), 400

    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute('SELECT id FROM users WHERE email = %s', (email,))
        user = cur.fetchone()

        # SECURITY: Always return success, even if the email doesn't exist
        # This prevents hackers from figuring out who has an account on CyberFit.
        if user:
            otp = str(random.randint(100000, 999999))
            expiry = datetime.now() + timedelta(minutes=10)
            
            cur.execute('UPDATE users SET otp_code = %s, otp_expiry = %s WHERE email = %s', (otp, expiry, email))
            conn.commit()
            
            # Send the actual email using Resend
            try:
                send_email_otp(email, otp)
            except Exception as e:
                print(f"Email failed to send: {e}")

        return jsonify({'message': 'If the email exists, an OTP was sent.'})
    finally:
        conn.close()

@app.route('/api/auth/reset-password', methods=['POST'])
def reset_password():
    data = request.get_json(silent=True) or {}
    email = (data.get('email') or '').strip().lower()
    otp = data.get('otp')
    new_password = data.get('new_password')

    if not email or not otp or not new_password:
        return jsonify({'error': 'All fields are required'}), 400
    
    if len(new_password) < 6:
        return jsonify({'error': 'Password must be at least 6 characters'}), 400

    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute('SELECT id, otp_code, otp_expiry FROM users WHERE email = %s', (email,))
        user = cur.fetchone()

        if (not user or not user['otp_code'] or not otp
                or not hmac.compare_digest(str(user['otp_code']), str(otp))):
            return jsonify({'error': 'Invalid OTP code.'}), 400

        # Check if OTP expired
        if _otp_is_expired(user['otp_expiry']):
            return jsonify({'error': 'OTP has expired. Please request a new one.'}), 400

        # Hash new password and update
        hashed_pw = hash_password(new_password)
        cur.execute(
            'UPDATE users SET password_hash = %s, is_verified = 1, otp_code = NULL, otp_expiry = NULL WHERE id = %s',
            (hashed_pw, user['id'])
        )
        conn.commit()

        return jsonify({'message': 'Password reset successfully!'})
    finally:
        conn.close()

@app.route('/api/cron/refresh-threats', methods=['POST'])
def refresh_threats():
    expected = os.getenv('CRON_SECRET', 'dev-secret')
    supplied = request.headers.get('X-Cron-Secret')
    if not expected or not supplied or not hmac.compare_digest(str(supplied), str(expected)):
        return jsonify({'error': 'Unauthorized'}), 401

    try:
        inserted = fetch_and_store_live_threats(max_items=2)
        return jsonify({'status': 'ok', 'inserted': inserted})
    except Exception as exc:
        print(f"Cron refresh failed: {exc}")
        return jsonify({'status': 'ok', 'inserted': 0}), 200


@app.route('/api/live-modules')
def live_modules_api():
    lang = session.get('lang', 'en')
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute("""
            SELECT id, title_en, title_hi, intro_en, intro_hi,
                     points_en, points_hi, category, difficulty, published_at, expires_at
            FROM dynamic_modules
            WHERE is_active = TRUE
              AND (expires_at IS NULL OR expires_at > NOW())
            ORDER BY published_at DESC
            LIMIT 10
        """)
        rows = cur.fetchall()
        modules = []
        for row in rows:
            points = row[f'points_{lang}'] if row[f'points_{lang}'] else row['points_en']
            if isinstance(points, str):
                try:
                    points = json.loads(points)
                except Exception:
                    points = []
            modules.append({
                'id': row['id'],
                'title': row[f'title_{lang}'] or row['title_en'],
                'intro': row[f'intro_{lang}'] or row['intro_en'],
                'points': points,
                'category': row['category'] or 'phishing',
                'difficulty': row['difficulty'] or 'beginner',
                'published_at': row['published_at'].isoformat() if row['published_at'] else None,
                'expires_at': row['expires_at'].isoformat() if row['expires_at'] else None,
            })
        return jsonify({'modules': modules})
    except Exception as exc:
        print(f"Live modules API failed: {exc}")
        return jsonify({'modules': []})
    finally:
        conn.close()
@app.route('/learn/<module_key>')
def learn_module(module_key):
    user_id = session.get('user_id')
    if not user_id:
        return redirect('/test')

    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute('SELECT difficulty_level FROM users WHERE id = %s', (user_id,))
        user = cur.fetchone()
        level = user['difficulty_level'] if user else 'unassessed'
    finally:
        conn.close()

    if level == 'unassessed':
        return redirect('/survey')

    lang = session.get('lang', 'en')
    if module_key not in LEARNING_MODULES:
        return redirect('/learning')

    module_data = LEARNING_MODULES[module_key].get(level, LEARNING_MODULES[module_key]['beginner'])[lang]
    return render_template('learn_module.html', module=module_data, module_key=module_key, user_level=level)

if __name__ == '__main__':
    app.run(debug=True, port=3000)