from utils.groq_client import client


def extract_topics(syllabus_text):

    prompt = f"""
    Extract syllabus topics.

    STRICT RULES:
    - One topic per line
    - No numbering
    - No bullets
    - No explanations

    Syllabus:
    {syllabus_text}
    """

    response = client.chat.completions.create(

        model="llama-3.1-8b-instant",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.2,

        max_tokens=300
    )

    return response.choices[0].message.content