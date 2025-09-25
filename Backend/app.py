from datetime import datetime, timedelta
from collections import defaultdict, Counter
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from bs4 import BeautifulSoup

from models import db, Skill   # Import from models.py

app = Flask(__name__)
CORS(app)

# -------------------- CONFIG --------------------
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///skills.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()

# -------------------- SKILLS CRUD --------------------
@app.route("/skills", methods=["GET"])
def get_skills():
    skills = Skill.query.order_by(Skill.date_added.desc()).all()
    return jsonify([{
        "id": s.id,
        "name": s.name,
        "platform": s.platform,
        "resource_type": s.resource_type,
        "status": s.status,
        "hours": s.hours,
        "notes": s.notes,
        "difficulty": s.difficulty,
        "date_added": s.date_added.isoformat()
    } for s in skills])

@app.route("/skills", methods=["POST"])
def add_skill():
    data = request.json
    skill = Skill(
        name=data.get("name", ""),
        platform=data.get("platform", ""),
        resource_type=data.get("resource_type", ""),
        status=data.get("status", "started"),
        hours=data.get("hours", 0),
        notes=data.get("notes", ""),
        difficulty=data.get("difficulty", "medium")
    )
    db.session.add(skill)
    db.session.commit()
    return jsonify({"message": "Skill added", "id": skill.id}), 201

@app.route("/skills/<int:skill_id>", methods=["PUT"])
def update_skill(skill_id):
    skill = db.session.get(Skill, skill_id)  # updated for SQLAlchemy 2.0
    if not skill:
        return jsonify({"message": "Skill not found"}), 404

    data = request.json
    skill.status = data.get("status", skill.status)
    skill.hours = data.get("hours", skill.hours)
    skill.notes = data.get("notes", skill.notes)
    skill.difficulty = data.get("difficulty", skill.difficulty)
    db.session.commit()
    return jsonify({"message": "Skill updated"}), 200

@app.route("/skills/<int:skill_id>", methods=["DELETE"])
def delete_skill(skill_id):
    skill = db.session.get(Skill, skill_id)
    if skill:
        db.session.delete(skill)
        db.session.commit()
        return jsonify({"message": "Skill deleted"}), 200
    return jsonify({"message": "Skill not found"}), 404

# -------------------- RECOMMEND --------------------
@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.json
    skill_name = data.get("name", "").lower()
    similar_skills = Skill.query.filter(Skill.name.ilike(f"%{skill_name}%")).all()
    if similar_skills:
        platforms = [s.platform for s in similar_skills]
        resource_types = [s.resource_type for s in similar_skills]
        return jsonify({
            "platform": Counter(platforms).most_common(1)[0][0],
            "resource_type": Counter(resource_types).most_common(1)[0][0]
        })
    return jsonify({"platform": "", "resource_type": ""})

# -------------------- IMPORT COURSE --------------------
@app.route("/import_course", methods=["POST"])
def import_course():
    data = request.json
    url = data.get("url")
    if not url:
        return jsonify({"error": "No URL provided"}), 400
    try:
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        title = soup.title.string if soup.title else "Unknown Course"
        description_tag = soup.find("meta", {"name": "description"})
        description = description_tag["content"] if description_tag else ""
        platform = url.split("/")[2] if "//" in url else "Unknown"
        return jsonify({
            "name": title.strip(),
            "platform": platform,
            "resource_type": "Course",
            "notes": description.strip()
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# -------------------- WEEKLY SUMMARY --------------------
@app.route("/weekly_summary", methods=["GET"])
def weekly_summary():
    one_week_ago = datetime.utcnow() - timedelta(days=7)
    recent_skills = Skill.query.filter(Skill.date_added >= one_week_ago).all()
    if not recent_skills:
        return jsonify({"message": "No skills added in the last 7 days", "summary": []})

    summary = defaultdict(lambda: {"hours": 0, "count": 0, "platforms": set(),
                                   "resource_types": set(), "status": Counter(),
                                   "difficulty": Counter()})
    for s in recent_skills:
        info = summary[s.name]
        info["hours"] += s.hours
        info["count"] += 1
        info["platforms"].add(s.platform)
        info["resource_types"].add(s.resource_type)
        info["status"][s.status] += 1
        info["difficulty"][s.difficulty] += 1

    formatted_summary = []
    for skill_name, info in summary.items():
        formatted_summary.append({
            "name": skill_name,
            "hours_spent": info["hours"],
            "times_tracked": info["count"],
            "platforms": list(info["platforms"]),
            "resource_types": list(info["resource_types"]),
            "status_breakdown": dict(info["status"]),
            "difficulty_breakdown": dict(info["difficulty"])
        })

    return jsonify({
        "week_start": one_week_ago.isoformat(),
        "week_end": datetime.utcnow().isoformat(),
        "summary": formatted_summary
    })

# -------------------- RUN SERVER --------------------
if __name__ == "__main__":
    app.run(debug=True, port=5001)
