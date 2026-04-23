from flask import Flask, request, jsonify, render_template
import pdfplumber
import re
from datetime import datetime, timedelta

app = Flask(__name__)

# -------------------------------
# Extract text from PDF
# -------------------------------
def extract_text_from_pdf(file):
    text = ""
    try:
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                content = page.extract_text()
                if content:
                    text += content + "\n"
    except Exception as e:
        print("PDF Error:", e)
    return text


# -------------------------------
# Extract topics from syllabus
# -------------------------------
def extract_topics(text):
    # Split using common separators
    raw_topics = re.split(r'\n|,|;|-|:', text)

    # Clean topics
    topics = []
    for t in raw_topics:
        t = t.strip()
        if len(t) > 4 and not t.lower().startswith("unit"):
            topics.append(t)

    # Remove duplicates
    topics = list(dict.fromkeys(topics))

    # Limit for demo
    return topics[:15]


# -------------------------------
# Generate YouTube links
# -------------------------------
def generate_youtube_links(topics):
    base_url = "https://www.youtube.com/results?search_query="
    links = {}

    for topic in topics:
        query = topic.replace(" ", "+") + "+lecture"
        links[topic] = base_url + query

    return links


# -------------------------------
# Generate study plan
# -------------------------------
def generate_study_plan(topics, days):
    plan = []

    if days <= 0:
        days = 1

    topics_per_day = max(1, len(topics) // days)
    today = datetime.today()

    i = 0
    for d in range(days):
        day_topics = topics[i:i + topics_per_day]

        plan.append({
            "date": (today + timedelta(days=d)).strftime("%Y-%m-%d"),
            "topics": day_topics
        })

        i += topics_per_day

    # Add remaining topics to last day
    if i < len(topics):
        plan[-1]["topics"].extend(topics[i:])

    return plan


# -------------------------------
# Routes
# -------------------------------
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate():
    try:
        days = int(request.form.get("days", 5))
    except:
        days = 5

    text = ""

    # Check PDF upload
    if 'pdf' in request.files and request.files['pdf'].filename != "":
        file = request.files['pdf']
        text = extract_text_from_pdf(file)

    # Otherwise use text input
    if not text:
        text = request.form.get("syllabus", "")

    if not text.strip():
        return jsonify({"error": "No syllabus provided"}), 400

    topics = extract_topics(text)
    youtube = generate_youtube_links(topics)
    plan = generate_study_plan(topics, days)

    return jsonify({
        "topics": topics,
        "youtube": youtube,
        "plan": plan
    })


# -------------------------------
# Run App
# -------------------------------
if __name__ == '__main__':
    app.run(debug=True)