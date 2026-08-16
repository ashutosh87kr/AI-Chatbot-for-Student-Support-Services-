# AI Chatbot for Student Support Services

A simple working college project that provides an AI-style chatbot for common student support questions.

## Features
- Web-based chat interface
- FAQ dataset for student support
- TF-IDF text vectorization
- Cosine similarity for question matching
- Confidence threshold for unknown questions
- Responsive UI
- No paid API or API key required

## How the AI works

1. Student enters a question.
2. The Flask backend receives it.
3. TF-IDF converts the question and FAQ examples into numerical vectors.
4. Cosine similarity compares the student question with stored questions.
5. The closest matching FAQ answer is returned.
6. If similarity is too low, the chatbot asks the student to contact support.

## Run the project

### Windows
Open Command Prompt in this folder:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### macOS/Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open the local address shown in the terminal, normally:
http://127.0.0.1:5000

## Demo questions
- How can I pay my college fees?
- How do I check my exam schedule?
- How can I check my attendance?
- How do I apply for a scholarship?
- I lost my ID card. What should I do?
- How do I reset my student portal password?
- How can I get a bonafide certificate?
- Where can I get previous year question papers?

## Customization

Edit the `FAQS` list in `app.py` to add your own college's:
- fee rules
- exam office details
- department contacts
- scholarship information
- hostel information
- transport information
- library rules

For a real deployment, replace generic answers with verified official college information.
