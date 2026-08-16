# AI Chatbot for Student Support Services

## 1. Introduction
The AI Chatbot for Student Support Services is a web-based application designed to provide quick answers to common student questions. Students can ask questions about fees, examinations, attendance, scholarships, ID cards, library services, certificates and the student portal.

## 2. Problem Statement
Students often need to repeatedly contact administrative offices for basic information. This can cause delays for students and increase repetitive workload for support staff. The proposed chatbot provides an easy first point of support.

## 3. Objectives
- Provide instant answers to frequently asked student questions.
- Reduce repetitive queries handled manually by staff.
- Make student support available through a simple web interface.
- Demonstrate the use of NLP techniques in an academic project.
- Provide a fallback response when the chatbot is not confident.

## 4. Technologies Used
- Python
- Flask
- HTML
- CSS
- JavaScript
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity

## 5. System Architecture
Student → Web UI → Flask API → Text Cleaning → TF-IDF Vectorization → Cosine Similarity → Best FAQ Match → Response → Student

## 6. Working
The chatbot stores multiple example questions for each support topic. When a student enters a question, the system cleans the text and transforms it into a TF-IDF vector. Cosine similarity is then calculated between the new question and stored FAQ questions. The answer associated with the most similar question is returned when the similarity score passes a confidence threshold.

## 7. Main Modules
### User Interface
Provides the chat screen, suggestion buttons and input field.

### Flask Backend
Receives requests and returns chatbot responses through a JSON API.

### NLP Matching Module
Uses TF-IDF and cosine similarity to identify the closest FAQ question.

### Knowledge Base
Contains frequently asked student support questions and answers.

### Fallback Module
Prevents the system from giving a random answer to unrelated questions.

## 8. Advantages
- Simple and fast
- Easy to maintain
- No paid API required
- Easy to customize for a particular college
- Useful as a first-level student support system

## 9. Limitations
- It is not a general-purpose conversational AI.
- It depends on the quality of the FAQ dataset.
- College-specific information must be verified and updated.
- Complex requests may require a human support officer.

## 10. Future Scope
- Add a database for dynamic FAQs.
- Add login and student authentication.
- Connect to the college timetable/notice system.
- Add multilingual support.
- Add speech input and output.
- Integrate an approved LLM/API for more natural conversations.
- Add an admin dashboard for updating FAQs.

## 11. Conclusion
The project demonstrates how NLP can be used to build a practical student support chatbot. The combination of Flask, TF-IDF and cosine similarity creates a lightweight system that can answer common student questions without requiring a paid external AI service.
