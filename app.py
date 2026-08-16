from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

app = Flask(__name__)

FAQS = [
    {
        "questions": ["What are the college office hours?", "When is the office open?",
                      "college timing", "administration office timing"],
        "answer": "The student support office is generally open from 9:00 AM to 5:00 PM on working days. Please confirm holiday timings with your college administration."
    },
    {
        "questions": ["How can I apply for leave?", "leave application process",
                      "how to take leave"],
        "answer": "Submit a leave application through your college's prescribed portal or department office. Include your name, roll number, dates, and reason for leave."
    },
    {
        "questions": ["How do I get my ID card?", "student id card", "lost id card"],
        "answer": "For a new or replacement ID card, contact the student section/administration office with your enrollment details and a recent photograph if required."
    },
    {
        "questions": ["How can I pay fees?", "fee payment", "college fees",
                      "where to pay semester fee"],
        "answer": "Use your college's official fee portal or visit the accounts office. Keep the payment receipt for future reference."
    },
    {
        "questions": ["How do I get a scholarship?", "scholarship information",
                      "scholarship application"],
        "answer": "Check your college scholarship notice board/portal for eligibility and deadlines. Keep required documents such as ID, bank details and academic records ready."
    },
    {
        "questions": ["How can I contact my department?", "department contact",
                      "hod contact", "department office"],
        "answer": "Use your department's official notice board, website or student portal for current contact information. The department office can also guide you."
    },
    {
        "questions": ["How do I check my exam schedule?", "exam timetable",
                      "exam date", "semester exam schedule"],
        "answer": "Check the official examination section/portal for the latest timetable. Exam dates can change, so always use the latest official notice."
    },
    {
        "questions": ["How do I get previous year papers?", "previous year questions",
                      "pyq", "old question papers"],
        "answer": "Previous-year papers are usually available through the department, library, student portal or official university resources."
    },
    {
        "questions": ["How do I apply for a bonafide certificate?", "bonafide certificate",
                      "bonafide"],
        "answer": "Apply through the student section or your college portal. Enter your enrollment details and specify the purpose for which the certificate is required."
    },
    {
        "questions": ["How do I get a library book?", "library timing",
                      "borrow library book", "library"],
        "answer": "Carry your valid student ID to the library. Search the catalogue, locate the book and issue it according to the library rules."
    },
    {
        "questions": ["How do I reset my student portal password?", "forgot portal password",
                      "password reset", "login problem"],
        "answer": "Use the 'Forgot Password' option on the student portal. If that does not work, contact the college IT/help desk."
    },
    {
        "questions": ["Where can I find attendance information?", "attendance percentage",
                      "check attendance", "attendance"],
        "answer": "Attendance is normally available on the student portal or through your department. Contact the class coordinator if your attendance record looks incorrect."
    },
    {
        "questions": ["What can you do?", "help", "what do you know"],
        "answer": "I can answer common questions about fees, exams, attendance, scholarships, ID cards, library services, certificates, departments and student portal issues."
    },
]

patterns = []
answers = []
for item in FAQS:
    for q in item["questions"]:
        patterns.append(q)
        answers.append(item["answer"])

vectorizer = TfidfVectorizer(lowercase=True, stop_words="english", ngram_range=(1, 2))
matrix = vectorizer.fit_transform(patterns)

def clean(text):
    text = text.lower().strip()
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text)

def get_response(message):
    message = clean(message)
    if not message:
        return "Please type a question."

    if any(word in message.split() for word in ["hello", "hi", "hey"]):
        return "Hello! I am the Student Support AI Chatbot. How can I help you today?"

    query = vectorizer.transform([message])
    scores = cosine_similarity(query, matrix)[0]
    best_index = scores.argmax()
    best_score = scores[best_index]

    # Confidence threshold keeps unrelated questions from receiving a random answer.
    if best_score < 0.22:
        return ("I’m not confident about that question. Please contact your department "
                "or student support office, or try asking about fees, exams, attendance, "
                "scholarships, ID cards, library, certificates or the student portal.")

    return answers[best_index]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")
    return jsonify({"reply": get_response(message)})

if __name__ == "__main__":
    app.run(debug=True)
