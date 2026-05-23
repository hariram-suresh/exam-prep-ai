from utils.groq_client import client


def generate_notes(topic, chunks):

    context = "\n\n".join(chunks)

    prompt = f"""
    You are an expert exam preparation assistant.

    Generate concise exam-oriented notes.

    Topic:
    {topic}

    Study Material:
    {context}

    FORMAT:

    # Definition

    # Key Concepts

    # Important Points

    # 2-Mark Answer

    # 10-Mark Answer

    Keep output concise and educational.
    """

    response = client.chat.completions.create(

        model="llama-3.1-8b-instant",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.3,

        max_tokens=700
    )

    return response.choices[0].message.content