import os
import re
from flask import Flask, render_template, request, session, redirect, url_for, jsonify, abort
from game_logic import Character, GameEngine, COUNTRIES, MAJORS

app = Flask(__name__)

# Secret key must be set via environment variable in production
_secret = os.environ.get('SECRET_KEY')
if not _secret:
    if os.environ.get('FLASK_ENV') == 'production':
        raise RuntimeError('SECRET_KEY environment variable must be set in production')
    _secret = 'dev-only-insecure-key-do-not-use-in-prod'

app.secret_key = _secret

# Secure session cookie settings
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,   # JS cannot read the cookie
    SESSION_COOKIE_SAMESITE='Lax',  # CSRF protection
    SESSION_COOKIE_SECURE=os.environ.get('FLASK_ENV') == 'production',  # HTTPS only in prod
)

VALID_GENDERS = {'male', 'female'}
VALID_COUNTRIES = set(COUNTRIES.keys())
VALID_ACTIVITIES = {
    'exercise', 'study', 'meditate', 'party', 'doctor',
    'therapist', 'vacation', 'spa', 'hobby', 'read', 'cook', 'volunteer'
}
VALID_REL_ACTIONS = {'spend_time', 'call', 'gift', 'argue'}


def _sanitize_name(name: str) -> str | None:
    """Strip control characters and limit length."""
    name = name.strip()
    name = re.sub(r'[^\w\s\-\'\.]', '', name)  # allow letters, spaces, hyphens, apostrophes, dots
    name = name[:30]
    return name or None


def _require_json():
    """Return parsed JSON or abort 400."""
    data = request.get_json(silent=True)
    if data is None:
        abort(400)
    return data


def _load_char():
    if 'char' not in session:
        abort(401)
    return Character.from_dict(session['char'])


def _save_char(char):
    session['char'] = char.to_dict()
    session.modified = True


# ── Security headers on every response ──────────────────────────────────────
@app.after_request
def set_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
    response.headers['Permissions-Policy'] = 'geolocation=(), microphone=(), camera=()'
    # Basic CSP: only allow resources from own origin
    response.headers['Content-Security-Policy'] = (
        "default-src 'self'; "
        "style-src 'self' 'unsafe-inline'; "
        "script-src 'self' 'unsafe-inline'; "
        "img-src 'self' data:; "
        "font-src 'self';"
    )
    return response


# ── Routes ───────────────────────────────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/new_game', methods=['GET', 'POST'])
def new_game():
    if request.method == 'POST':
        raw_name = request.form.get('name', '').strip()
        name = _sanitize_name(raw_name) if raw_name else None

        gender = request.form.get('gender', 'male')
        if gender not in VALID_GENDERS:
            gender = 'male'

        country = request.form.get('country', 'United States')
        if country not in VALID_COUNTRIES:
            country = 'United States'

        char = Character(name=name, gender=gender, country=country)
        session.clear()
        _save_char(char)
        return redirect(url_for('game'))

    return render_template('new_game.html', countries=sorted(COUNTRIES.keys()))


@app.route('/game')
def game():
    if 'char' not in session:
        return redirect(url_for('index'))
    return render_template('game.html')


@app.route('/game_over')
def game_over():
    if 'char' not in session:
        return redirect(url_for('index'))
    return render_template('game_over.html', char=session['char'])


# ── API ───────────────────────────────────────────────────────────────────────
@app.route('/api/state')
def state():
    return jsonify(_load_char().to_dict())


@app.route('/api/age_up', methods=['POST'])
def age_up():
    char = _load_char()
    result = GameEngine(char).age_up()
    _save_char(char)
    return jsonify(result)


@app.route('/api/choice', methods=['POST'])
def resolve_choice():
    data = _require_json()

    event_id = str(data.get('event_id', ''))[:64]   # cap length
    choice_idx = data.get('choice_idx', 0)
    if not isinstance(choice_idx, int) or not (0 <= choice_idx <= 10):
        abort(400)

    char = _load_char()
    result = GameEngine(char).resolve_choice(event_id, choice_idx)
    _save_char(char)
    return jsonify(result)


@app.route('/api/activity', methods=['POST'])
def activity():
    data = _require_json()
    activity_name = data.get('activity', '')
    if activity_name not in VALID_ACTIVITIES:
        abort(400)

    char = _load_char()
    result = GameEngine(char).do_activity(activity_name)
    _save_char(char)
    return jsonify(result)


@app.route('/api/relationship', methods=['POST'])
def relationship():
    data = _require_json()

    action = data.get('action', '')
    if action not in VALID_REL_ACTIONS:
        abort(400)

    target_key = str(data.get('target_key', ''))[:32]
    person_name = re.sub(r'[^\w\s\-\']', '', str(data.get('person_name', '')))[:50]

    char = _load_char()
    result = GameEngine(char).relationship_action(target_key, person_name, action)
    _save_char(char)
    return jsonify(result)


@app.route('/api/find_job', methods=['POST'])
def find_job():
    char = _load_char()
    result = GameEngine(char).find_job()
    _save_char(char)
    return jsonify(result)


@app.route('/api/choose_major', methods=['POST'])
def choose_major():
    data = _require_json()
    valid_majors = {m['name'] for m in MAJORS}
    major = data.get('major', '')
    if major not in valid_majors:
        abort(400)

    char = _load_char()
    result = GameEngine(char).choose_major(major)
    _save_char(char)
    return jsonify(result)


@app.route('/api/majors')
def get_majors():
    return jsonify(MAJORS)


# ── Error handlers ────────────────────────────────────────────────────────────
@app.errorhandler(400)
def bad_request(e):
    return jsonify({'error': 'Bad request'}), 400

@app.errorhandler(401)
def unauthorized(e):
    return jsonify({'error': 'No active game'}), 401

@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(e):
    return jsonify({'error': 'Server error'}), 500


if __name__ == '__main__':
    debug = os.environ.get('FLASK_ENV') != 'production'
    app.run(debug=debug, port=5000)
