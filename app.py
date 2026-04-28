from flask import Flask, render_template, request, redirect
import firebase_admin
from firebase_admin import credentials, firestore
import google.generativeai as genai

app = Flask(__name__)

# ================= FIREBASE =================
if not firebase_admin._apps:
    cred = credentials.Certificate("firebase-key.json")
    firebase_admin.initialize_app(cred)

db = firestore.client()

# ================= GEMINI =================
genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("models/gemini-1.5-flash-latest")

# ================= SKILL NORMALIZATION =================
SKILL_MAP = {
    "first aid": "medical",
    "nursing": "medical",
    "doctor": "medical",
    "healthcare": "medical",
    "ambulance": "medical",

    "driver": "driving",
    "transport": "driving",

    "rescue": "rescue",
    "emergency": "rescue",

    "cooking": "food",
    "kitchen": "food"
}

def normalize(skills):
    normalized = []

    for skill in skills:
        skill = skill.strip().lower()

        if skill in SKILL_MAP:
            normalized.append(SKILL_MAP[skill])
        else:
            normalized.append(skill)

    return list(set(normalized))


# ================= AI SKILL EXTRACT =================
def extract_skills(text):
    prompt = f"""
Extract ONLY skills from:
{text}

Return ONLY comma separated words.
No sentence.
Example:
medical, driving, rescue
"""
    try:
        res = model.generate_content(prompt).text.lower()
        raw = [s.strip() for s in res.split(",") if s.strip()]
        return normalize(raw)
    except:
        return normalize(text.lower().split())


# ================= HOME =================
@app.route("/")
def home():
    return render_template("index.html")


# ================= VOLUNTEERS =================
@app.route("/volunteers", methods=["GET", "POST"])
def volunteers():

    if request.method == "POST":

        name = request.form["name"]
        city = request.form["city"]
        text = request.form["skills"]

        skills = extract_skills(text)

        db.collection("volunteers").add({
            "name": name,
            "city": city.lower(),
            "skills": skills
        })

        return redirect("/volunteers")

    docs = db.collection("volunteers").stream()
    users = [doc.to_dict() for doc in docs]

    return render_template("volunteers.html", users=users)


# ================= REQUIREMENT =================
@app.route("/requirement", methods=["GET", "POST"])
def requirement():

    if request.method == "POST":

        title = request.form["title"]
        desc = request.form["description"]
        req_city = request.form.get("city", "").lower()

        required_skills = extract_skills(desc)

        docs = db.collection("volunteers").stream()
        users = [doc.to_dict() for doc in docs]

        matched = []

        for u in users:
            v_skills = normalize(u.get("skills", []))
            v_city = u.get("city", "")

            score = 0

            # 🔹 skill matching
            for skill in required_skills:
                if skill in v_skills:
                    score += 3

            # 🔹 city bonus
            if req_city and v_city == req_city:
                score += 1

            if score > 0:
                u["score"] = score
                matched.append(u)

        matched = sorted(matched, key=lambda x: x["score"], reverse=True)

        db.collection("requirements").add({
            "title": title,
            "description": desc,
            "skills": required_skills,
            "city": req_city
        })

        return render_template("matches.html", title=title, matches=matched)

    return render_template("requirement.html")


# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)