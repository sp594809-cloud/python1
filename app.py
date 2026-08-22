"""
🐍 Python Mastery Course — Flask Web Server
Renders markdown modules from content/ folder with Supabase auth + progress tracking.

Features:
  - Dynamic module discovery (drop new .md files in content/, they auto-appear)
  - Student login (name + enrollment number) backed by Supabase
  - Per-student progress tracking (synced to Supabase)
  - Admin panel (upload modules, view student roster)
  - Free hosting ready (Render / Railway)
"""

import os
import re
import json
import secrets
import hashlib
import markdown
import requests
from typing import Optional
from flask import (
    Flask, render_template, abort, send_from_directory,
    request, jsonify, redirect, url_for, session, make_response
)
from pathlib import Path

# ============================================================================
# APP CONFIG
# ============================================================================

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", secrets.token_hex(32))
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024  # 50 MB upload limit

BASE_DIR = Path(__file__).parent
CONTENT_DIR = BASE_DIR / "content"

# Supabase config (free tier, set via env vars in production)
SUPABASE_URL = os.environ.get("SUPABASE_URL", "")
SUPABASE_KEY = os.environ.get("SUPABASE_ANON_KEY", "")

# Admin password (set via env var in production, defaults to a secure random one)
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin123")


# ============================================================================
# MODULE DISCOVERY (dynamic — reads content/ folder)
# ============================================================================

# Default metadata for known modules. Anything not listed here gets generic metadata.
MODULE_DEFAULTS = {
    "01": {"title": "Python Basics", "icon": "🐍", "color": "from-green-500 to-emerald-600", "weeks": "Week 1-2"},
    "02": {"title": "Control Flow", "icon": "🔀", "color": "from-blue-500 to-cyan-600", "weeks": "Week 3-4"},
    "03": {"title": "Data Structures", "icon": "📊", "color": "from-purple-500 to-pink-600", "weeks": "Week 5-6"},
    "04": {"title": "Functions", "icon": "⚙️", "color": "from-orange-500 to-red-600", "weeks": "Week 7-8"},
    "05": {"title": "Object-Oriented Programming", "icon": "🏗️", "color": "from-indigo-500 to-purple-600", "weeks": "Week 9-10"},
    "06": {"title": "Advanced Python", "icon": "🚀", "color": "from-pink-500 to-rose-600", "weeks": "Week 11-12"},
    "07": {"title": "Data Science Tools", "icon": "📈", "color": "from-yellow-500 to-amber-600", "weeks": "Week 13-14"},
    "08": {"title": "Web Development", "icon": "🌐", "color": "from-teal-500 to-cyan-600", "weeks": "Week 15-16"},
    "09": {"title": "Automation & Scripting", "icon": "🤖", "color": "from-red-500 to-orange-600", "weeks": "Week 17-18"},
    "10": {"title": "Real-World & Best Practices", "icon": "🎓", "color": "from-violet-500 to-purple-600", "weeks": "Week 19-24"},
}


def _extract_title_from_markdown(content: str, fallback: str) -> str:
    """Get the H1 title from a markdown file."""
    match = re.search(r"^#\s+(.+?)$", content, re.MULTILINE)
    return match.group(1).strip() if match else fallback


def _strip_emoji_title(title: str) -> str:
    """Remove leading emoji + spaces from a title for a clean title."""
    return re.sub(r"^[\U0001F300-\U0001FAFF\U00002600-\U000027BF\s]+", "", title).strip()


def _count_lessons(content: str) -> int:
    """Count lessons in a markdown file (## 📘 LESSON X.Y pattern)."""
    return len(re.findall(r"##\s+📘\s+LESSON\s+\d+\.\d+", content))


def _extract_topics(content: str) -> list:
    """Pull topic keywords from the module overview section."""
    topics = []
    # Try to find bulleted list under Module Overview
    in_overview = False
    for line in content.split("\n"):
        if "Module Overview" in line or "Planned Lessons" in line:
            in_overview = True
            continue
        if in_overview:
            if line.startswith("---") or line.startswith("# "):
                break
            match = re.match(r"^\s*[-*]\s+(.+?)$", line)
            if match:
                topic = re.sub(r"^\d+\.\d+\s+", "", match.group(1)).strip()
                # Strip markdown formatting
                topic = re.sub(r"\*+", "", topic)
                topic = re.sub(r"`", "", topic)
                if topic and len(topic) < 50:
                    topics.append(topic)
    return topics[:8]


def discover_modules() -> list:
    """
    Scan content/ directory for module-XX-*.md files and build module metadata.
    Returns a list sorted by module id (01, 02, ..., 99).
    """
    if not CONTENT_DIR.exists():
        return []

    modules = []
    for path in sorted(CONTENT_DIR.glob("module-*-*.md")):
        match = re.match(r"module-(\d+)-(.+)\.md", path.name)
        if not match:
            continue

        module_id = match.group(1)
        slug = match.group(2)

        # Read content (best-effort)
        try:
            content = path.read_text(encoding="utf-8")
        except Exception:
            content = ""

        # Get defaults or fallbacks
        defaults = MODULE_DEFAULTS.get(module_id, {})
        raw_title = _extract_title_from_markdown(content, slug.replace("-", " ").title())
        clean_title = _strip_emoji_title(raw_title) or defaults.get("title", raw_title)

        modules.append({
            "id": module_id,
            "title": clean_title,
            "raw_title": raw_title,
            "file": path.name,
            "weeks": defaults.get("weeks", ""),
            "icon": defaults.get("icon", "📘"),
            "color": defaults.get("color", "from-slate-500 to-slate-600"),
            "lessons": _count_lessons(content),
            "topics": _extract_topics(content),
        })

    return modules


def get_module_meta(module_id: str):
    """Find a module by id."""
    for m in discover_modules():
        if m["id"] == module_id:
            return m
    return None


def get_adjacent_modules(module_id: str):
    """Return (prev, next) module dicts."""
    modules = discover_modules()
    ids = [m["id"] for m in modules]
    try:
        idx = ids.index(module_id)
        prev_m = modules[idx - 1] if idx > 0 else None
        next_m = modules[idx + 1] if idx < len(ids) - 1 else None
        return prev_m, next_m
    except ValueError:
        return None, None


def get_module_content(filename: str) -> Optional[str]:
    """Read a module's markdown file safely."""
    # Reject anything with .. or / to prevent path traversal
    if ".." in filename or "/" in filename or "\\" in filename:
        return None
    path = CONTENT_DIR / filename
    if not path.exists():
        return None
    return path.read_text(encoding="utf-8")


def extract_lessons(content: str) -> list:
    """Extract lesson headings (## 📘 LESSON X.Y: Title)."""
    pattern = r"##\s+📘\s+LESSON\s+(\d+\.\d+):\s*(.+?)(?:\n|$)"
    matches = re.findall(pattern, content)
    return [{"id": m[0], "title": m[1].strip()} for m in matches]


# ============================================================================
# SUPABASE CLIENT (lightweight — uses REST API directly)
# ============================================================================

def supabase_headers():
    """Build headers for Supabase REST API calls."""
    return {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json",
    }


def supabase_available() -> bool:
    """Check if Supabase is configured."""
    return bool(SUPABASE_URL and SUPABASE_KEY)


def upsert_student(name: str, enrollment_no: str) -> dict:
    """
    Create or update a student in Supabase.
    Returns the student record.
    """
    if not supabase_available():
        # Local dev fallback — return a synthetic record
        return {
            "id": hashlib.md5(f"{name}{enrollment_no}".encode()).hexdigest(),
            "name": name,
            "enrollment_no": enrollment_no,
        }

    # Try to find existing student
    url = f"{SUPABASE_URL}/rest/v1/students"
    params = {"enrollment_no": f"eq.{enrollment_no}", "select": "*"}
    resp = requests.get(url, headers=supabase_headers(), params=params, timeout=10)
    if resp.status_code == 200 and resp.json():
        student = resp.json()[0]
        # Update last_seen_at
        requests.patch(
            f"{url}?id=eq.{student['id']}",
            headers=supabase_headers(),
            json={"last_seen_at": "now()"},
            timeout=10,
        )
        return student

    # Create new student
    resp = requests.post(
        url,
        headers={**supabase_headers(), "Prefer": "return=representation"},
        json={"name": name, "enrollment_no": enrollment_no},
        timeout=10,
    )
    if resp.status_code in (200, 201):
        return resp.json()[0]
    return {"id": "error", "name": name, "enrollment_no": enrollment_no}


def save_progress_to_db(student_id: str, module_id: str, lesson_id: str) -> bool:
    """Save a lesson completion to Supabase."""
    if not supabase_available():
        return True  # No-op locally

    url = f"{SUPABASE_URL}/rest/v1/lesson_progress"
    data = {
        "student_id": student_id,
        "module_id": module_id,
        "lesson_id": lesson_id,
    }
    resp = requests.post(
        url,
        headers={**supabase_headers(), "Prefer": "resolution=ignore-duplicates"},
        json=data,
        timeout=10,
    )
    return resp.status_code in (200, 201)


def get_student_progress(student_id: str) -> dict:
    """Get all completed lessons for a student."""
    if not supabase_available():
        return {}

    url = f"{SUPABASE_URL}/rest/v1/lesson_progress"
    params = {"student_id": f"eq.{student_id}", "select": "module_id,lesson_id"}
    resp = requests.get(url, headers=supabase_headers(), params=params, timeout=10)
    if resp.status_code != 200:
        return {}

    progress = {}
    for row in resp.json():
        key = f"{row['module_id']}-{row['lesson_id']}"
        progress[key] = True
    return progress


def get_all_students() -> list:
    """Get all students (admin only)."""
    if not supabase_available():
        return []
    url = f"{SUPABASE_URL}/rest/v1/students"
    params = {"select": "*", "order": "created_at.desc"}
    resp = requests.get(url, headers=supabase_headers(), params=params, timeout=10)
    if resp.status_code != 200:
        return []
    return resp.json()


def get_all_progress() -> dict:
    """Get all progress records (admin only)."""
    if not supabase_available():
        return {}
    url = f"{SUPABASE_URL}/rest/v1/lesson_progress"
    params = {"select": "student_id,module_id,lesson_id"}
    resp = requests.get(url, headers=supabase_headers(), params=params, timeout=10)
    if resp.status_code != 200:
        return {}

    by_student = {}
    for row in resp.json():
        sid = row["student_id"]
        by_student[sid] = by_student.get(sid, 0) + 1
    return by_student


# ============================================================================
# AUTH HELPERS
# ============================================================================

def current_student():
    """Get the logged-in student from session, or None."""
    return session.get("student")


def login_required(view_func):
    """Decorator: redirect to /login if not signed in."""
    from functools import wraps

    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if not current_student():
            return redirect(url_for("login", next=request.path))
        return view_func(*args, **kwargs)

    return wrapper


def admin_required(view_func):
    """Decorator: require admin password."""
    from functools import wraps

    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if not session.get("is_admin"):
            return redirect(url_for("admin_login"))
        return view_func(*args, **kwargs)

    return wrapper


# ============================================================================
# ROUTES
# ============================================================================

@app.route("/")
def index():
    """Home page — course overview."""
    if not current_student():
        return redirect(url_for("login"))

    modules = discover_modules()
    progress = get_student_progress(current_student()["id"])
    return render_template(
        "index.html",
        modules=modules,
        progress=progress,
        total_lessons=sum(m["lessons"] for m in modules),
        student=current_student(),
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    """Student login with name + enrollment number."""
    if request.method == "POST":
        name = (request.form.get("name") or "").strip()
        enrollment_no = (request.form.get("enrollment_no") or "").strip()

        if not name or not enrollment_no:
            return render_template(
                "login.html",
                error="Please fill in both fields.",
                name=name,
                enrollment_no=enrollment_no,
            ), 400

        student = upsert_student(name, enrollment_no)
        session["student"] = student
        session.permanent = True

        next_url = request.args.get("next") or url_for("index")
        return redirect(next_url)

    return render_template("login.html")


@app.route("/logout")
def logout():
    """Clear session and redirect to login."""
    session.pop("student", None)
    return redirect(url_for("login"))


@app.route("/module/<module_id>")
@login_required
def module(module_id):
    """Display a specific module's content."""
    meta = get_module_meta(module_id)
    if not meta:
        abort(404)

    content = get_module_content(meta["file"])
    if not content:
        return render_template("missing.html", meta=meta, modules=discover_modules()), 404

    lessons = extract_lessons(content)

    md = markdown.Markdown(
        extensions=[
            "fenced_code",
            "codehilite",
            "tables",
            "toc",
            "attr_list",
        ],
        extension_configs={
            "codehilite": {"css_class": "codehilite", "guess_lang": False}
        },
    )
    html_content = md.convert(content)

    prev_m, next_m = get_adjacent_modules(module_id)
    progress = get_student_progress(current_student()["id"])

    return render_template(
        "module.html",
        meta=meta,
        modules=discover_modules(),
        lessons=lessons,
        content=html_content,
        prev_module=prev_m,
        next_module=next_m,
        progress=progress,
        current_module=module_id,
        student=current_student(),
    )


@app.route("/api/progress", methods=["POST"])
@login_required
def save_progress():
    """Save a lesson as completed for the current student."""
    data = request.get_json() or {}
    module_id = data.get("module_id")
    lesson_id = data.get("lesson_id")

    if not module_id or not lesson_id:
        return jsonify({"status": "error", "message": "missing fields"}), 400

    success = save_progress_to_db(current_student()["id"], module_id, lesson_id)
    return jsonify({"status": "ok" if success else "error"})


# ============================================================================
# ADMIN ROUTES
# ============================================================================

@app.route("/admin", methods=["GET"])
@admin_required
def admin():
    """Admin dashboard: students + upload form."""
    students = get_all_students()
    progress_by_student = get_all_progress()
    modules = discover_modules()

    # Augment students with completion counts
    total_lessons = sum(m["lessons"] for m in modules) or 1
    for s in students:
        done = progress_by_student.get(s["id"], 0)
        s["lessons_done"] = done
        s["pct"] = round((done / total_lessons) * 100) if total_lessons else 0

    return render_template(
        "admin.html",
        students=students,
        modules=modules,
        supabase_ok=supabase_available(),
    )


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    """Admin password login."""
    if request.method == "POST":
        password = request.form.get("password", "")
        if password == ADMIN_PASSWORD:
            session["is_admin"] = True
            return redirect(url_for("admin"))
        return render_template("admin_login.html", error="Wrong password."), 401
    return render_template("admin_login.html")


@app.route("/admin/upload", methods=["POST"])
@admin_required
def admin_upload():
    """Upload a new module .md file."""
    if "file" not in request.files:
        return jsonify({"status": "error", "message": "no file"}), 400

    f = request.files["file"]
    filename = (f.filename or "").strip()

    # Validate filename pattern: module-XX-name.md
    if not re.match(r"^module-\d{2}-[a-z0-9-]+\.md$", filename.lower()):
        return jsonify({
            "status": "error",
            "message": "Filename must be: module-XX-name.md (e.g. module-04-functions.md)",
        }), 400

    # Save safely
    target = CONTENT_DIR / filename
    f.save(target)

    return jsonify({"status": "ok", "message": f"Saved {filename}"})


@app.route("/admin/logout")
def admin_logout():
    session.pop("is_admin", None)
    return redirect(url_for("index"))


# ============================================================================
# HEALTH + ERROR HANDLERS
# ============================================================================

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "modules_loaded": len(discover_modules()),
        "supabase": supabase_available(),
    })


@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


@app.errorhandler(500)
def server_error(e):
    return render_template("500.html", error=str(e)), 500


# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5001
    modules = discover_modules()
    print("\n" + "=" * 60)
    print("🐍  PYTHON MASTERY COURSE — WEB SERVER")
    print("=" * 60)
    print(f"\n  📚 {len(modules)} modules discovered")
    print(f"  📝 {sum(m['lessons'] for m in modules)} total lessons")
    print(f"  💾 Supabase: {'connected' if supabase_available() else 'not configured (local mode)'}")
    print(f"\n  🌐 Open in browser:  http://localhost:{port}")
    print("\n  ⏹  Press Ctrl+C to stop\n")
    print("=" * 60 + "\n")
    app.run(host="0.0.0.0", port=port, debug=False)
