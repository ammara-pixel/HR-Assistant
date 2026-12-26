from groq import Groq

import config

RULES = f"""You are an HR assistant.
Answer using ONLY the policy text provided.
End your answer with a new line: Source: <file name>
If the answer is not in the text, reply only:
{config.NOT_FOUND}"""


def get_answer(question, found, api_key):
    context = "\n\n".join(
        f"[File: {c['source']}]\n{c['text']}" for c in found
    )
    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model=config.LLM_MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": RULES},
            {"role": "user",
             "content": f"Policy text:\n{context}\n\nQuestion: {question}"},
        ],
    )
    return response.choices[0].message.content
