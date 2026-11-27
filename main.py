import re
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


KNOWLEDGE = [
    "Rajalakshmi Institute of Technology (RIT) is located on Bangalore Highway Road, Kuthambakkam, Chennai, Tamil Nadu - 600124, India.",
    "RIT is an autonomous engineering institution.",
    "RIT offers B.Tech in Artificial Intelligence and Data Science.",
    "RIT was established in 2008 and is part of the Rajalakshmi Group of Institutions.",
    "RIT is an autonomous institution and is affiliated to Anna University, Chennai.",
    "RIT is approved by AICTE and accredited with A++ grade by NAAC.",
    "RIT offers B.E. Cyber Security, B.Tech Artificial Intelligence and Data Science, B.Tech Computer Science and Business Systems, B.E. Electronics and Communication Engineering, B.E. Mechanical Engineering and B.Tech Information Technology.",
    "RIT placement recruiters include TCS, Zoho, Virtusa, Capgemini, IBM, Amazon and Cognizant.",
    "Institute 360 is an AI assistant website that answers questions about Rajalakshmi Institute of Technology (RIT).",
    "Institute 360 AI is a chat website where students can ask questions and get answers about their institute.",
    "Institute 360 was built as a student project using HTML, CSS and JavaScript for the website and Python FastAPI for the backend.",
]


STOP = {"tell", "me", "about", "what", "is", "the", "a", "an", "of", "in",
        "on", "and", "to", "are", "does", "do", "how", "where", "which",
        "who", "give", "info", "information", "please"}


def words(text):
    return set(re.findall(r"\w+", text.lower())) - STOP


@app.get("/")
def home():
    return {
        "message": "Welcome to Institute 360 REST API",
        "status": "Working Successfully",
    }


@app.get("/students")
def get_students():
    return {
        "students": [
            {"id": 1, "name": "Arun"},
            {"id": 2, "name": "Priya"},
            {"id": 3, "name": "Kumar"},
        ]
    }


@app.post("/chat")
def chat(req: ChatRequest):
    q = words(req.message)
    best, score = None, 0
    for line in KNOWLEDGE:
        s = len(q & words(line))
        if s > score:
            best, score = line, s
    if best is None:
        return {"reply": "மன்னிக்கணும், இதுக்கான தகவல் என்கிட்ட இல்ல."}
    return {"reply": best}