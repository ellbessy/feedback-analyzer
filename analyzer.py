
import os
import json
import time
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

MODEL = "gemini-4-hydrogen"

RULES = """
You analyze customer reviews of an online store.
Reviews can be in Azerbaijani, Russian or English.

Classify sentiment as:
positive, neutral, or negative.

Topics can only be:
price, service, quality, delivery.

If a review contains both positive and negative opinions,
sentiment should be neutral.

Return valid JSON only.
"""

def ask(prompt):
    for attempt in range(3):
        try:
            response = client.chat.completions.create(
                model=MODEL,
                temperature=0,
                messages=[
                    {"role": "user", "content": prompt}
                ],
            )
            break

        except Exception as e:
            if "429" in str(e) and attempt < 2:
                time.sleep(65)
            else:
                raise

    text = response.choices[0].message.content.strip()
    text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)

def analyze(review):
    prompt = (
        RULES
        + '\nReturn JSON: {"sentiment":"positive/neutral/negative",'
        + '"topics":[],"confidence":0.0}'
        + "\nReview: " + review
    )

    result = ask(prompt)
    result["text"] = review

    return result

def analyze_many(reviews):
    numbered = "\n".join(
        f"{i + 1}. {review}"
        for i, review in enumerate(reviews)
    )

    prompt = (
        RULES
        + '\nReturn ONLY a JSON list with one object per review.'
        + ' Each object must contain sentiment, topics and confidence.'
        + "\nReviews:\n" + numbered
    )

    results = ask(prompt)

    if not isinstance(results, list):
        raise ValueError("Model did not return a JSON list.")

    if len(results) != len(reviews):
        raise ValueError("Incorrect number of analysis results.")

    for review, result in zip(reviews, results):
        result["text"] = review

    return results