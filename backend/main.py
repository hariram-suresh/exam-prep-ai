from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import os

from agents.parser_agent import extract_text_from_pdf
from agents.planner_agent import extract_topics
from agents.research_agent import search_topic
from agents.summary_agent import generate_notes

from rag.retriever import retrieve_chunks

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"

if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)


class TopicRequest(BaseModel):
    topic: str


@app.get("/")
def home():
    return {
        "message": "Exam Prep AI Running"
    }


# ---------------- UPLOAD PDF ---------------- #

@app.post("/upload")

async def upload_pdf(file: UploadFile = File(...)):

    try:

        file_path = os.path.join(
            UPLOAD_DIR,
            file.filename
        )

        with open(file_path, "wb") as f:
            f.write(await file.read())

        syllabus_text = extract_text_from_pdf(file_path)

        raw_topics = extract_topics(syllabus_text)

        topics = raw_topics.splitlines()

        topics = [
            t.strip()
            for t in topics
            if t.strip()
        ]

        return {
            "status": "success",
            "topics": topics
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }


# ---------------- GENERATE NOTES ---------------- #

@app.post("/generate_notes")

async def generate_topic_notes(
    request: TopicRequest
):

    try:

        topic = request.topic

        # ---------- CHECK VECTOR DB ---------- #

        chunks = retrieve_chunks(topic)

        retrieval_source = ""

        # ---------- IF CACHE MISS ---------- #

        if not chunks:

            print(
                "No cached chunks found. Searching web..."
            )

            retrieval_source = "web"

            chunks = search_topic(topic)

        # ---------- CACHE HIT ---------- #

        else:

            print(
                "Using cached vector DB chunks..."
            )

            retrieval_source = "vector_db"

        # ---------- GENERATE NOTES ---------- #

        notes = generate_notes(
            topic,
            chunks
        )

        return {

            "status": "success",

            "topic": topic,

            "notes": notes,

            "source": retrieval_source
        }

    except Exception as e:

        return {

            "status": "error",

            "message": str(e)
        }