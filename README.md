# Smart Feedback Analyzer

An AI tool that reads customer reviews (Azerbaijani, Russian, English), detects the sentiment and topics of each review, and shows overall statistics.

## Features

- **Sentiment:** Positive / Neutral / Negative
- **Topics:** price, service, quality, delivery
- **Confidence score** for each prediction
- **Single review analysis** in a web interface
- **Batch analysis:** upload a CSV file and download the results
- **Statistics:** sentiment distribution, topic frequency, average confidence
- **JSON output** for every result
- **Azerbaijani language support**

Example output:

```json
{
  "text": "Çatdırılma çox gecikdi, amma məhsul keyfiyyətlidir.",
  "sentiment": "neutral",
  "topics": ["delivery", "quality"],
  "confidence": 0.95
}
```

## How it works

Review text → prompt with rules → Gemini model → JSON (sentiment, topics, confidence) → statistics.

The labeling rule: a review that contains both positive and negative parts is classified as **neutral**.

## Tech Stack

- Python
- Streamlit (web interface)
- Pandas (CSV and statistics)
- Google Gemini API (`gemini-4-hydrogen`)
- OpenAI Python SDK (used only as a client for Gemini's OpenAI-compatible endpoint)
- python-dotenv (keeps the API key in `.env`)

## Project Structure

```text
feedback-analyzer/
├── app.py            # Streamlit interface
├── analyzer.py       # model calls (single and batch)
├── evaluate.py       # test reviews and accuracy check
├── requirements.txt
├── .gitignore        # keeps .env out of GitHub
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/ellbessy/feedback-analyzer.git
cd feedback-analyzer
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

On Windows, if `pip` is not recognized, use `py -m pip install -r requirements.txt`.

3. Get a free API key at https://aistudio.google.com (Get API key).

4. Create a file named `.env` in the project folder:

```env
GEMINI_API_KEY=your_api_key_here
```

The key is never uploaded to GitHub (`.env` is in `.gitignore`).

5. Run the app:

```bash
streamlit run app.py
```

On Windows, if that fails: `py -m streamlit run app.py`. The app opens at `http://localhost:8501`.

To run the accuracy check: `python evaluate.py` (or `py evaluate.py`).

## Evaluation

I checked the model on 23 manually labeled reviews (in `evaluate.py`):

- Languages: 12 Azerbaijani, 5 Russian, 5 English, 1 mixed Russian/Azerbaijani
- Labels: 6 positive, 6 neutral, 11 negative
- Includes 5 sarcastic reviews (2 Azerbaijani, 1 Russian, 2 English), mixed reviews, and one review typed without Azerbaijani special letters

**Result: 23/23 (100%)**, using `gemini-4-hydrogen` with temperature 0.

How to read this number:

- The test set is small and mostly easy cases, so 100% does not mean real-world accuracy.
- The labels are my own judgment. Mixed reviews are labeled neutral by my rule, and another person might label them differently.
- Only sentiment was measured. Topic detection has not been evaluated.
- My first run showed 74%, but that result was invalid: the free-tier rate limit (error 429) blocked the last requests, so they counted as errors, not as model mistakes. I fixed this by sending all test reviews in one request and re-running.

## Model Selection

I used `gemini-4-hydrogen` through Google's OpenAI-compatible API.

Reasons: it has a free tier without a bank card, it understands Azerbaijani, and it can return structured JSON.

What I tried before:

1. NVIDIA build (Mistral Large 4): my account required verification through support, and that model was also scheduled to shut down on Dec 15.
2. Gemini 3.8 Flash: it worked, but its free daily limit ran out during testing.

I did not train my own model (for example with scikit-learn), because that needs a labeled Azerbaijani dataset that I did not have. An LLM works without training data.

The free tier of the current model allows 5 requests per minute and 20 per day, so the evaluation and the batch analysis send all reviews in a single request.

## Handling sarcasm

I tested 5 sarcastic reviews in three languages, and all 5 were classified correctly. This is a small set in the "classic" sarcasm style (praise words plus a bad fact), so I do not claim that sarcasm is solved. The model would likely fail on irony without exclamation marks or on culture-specific humor.

What I would add:

1. A prompt rule: check whether praise contradicts the described facts.
2. Flag low-confidence results for manual review.
3. A second pass that asks only "is this sarcastic?" for reviews classified as positive.

These are not implemented because of the 3-day time limit.

## Limitations

- The free tier limits requests (5 per minute, 20 per day), so large CSV files may fail. Batch analysis sends all reviews in one request.
- Informal spelling and slang can affect classification.
- The confidence score is reported by the model itself and is not a calibrated probability.
- Topic detection has not been measured.

## Use of AI tools

I used an AI assistant (Claude) during this project. It drafted the code, the first 23 test reviews with their labels, and the first draft of this README. I set up the environment, switched models when NVIDIA and Gemini 3.8 Flash did not work, ran the evaluation myself, checked the results, and edited the text. I also ran some test reviews on my own.

## Future Improvements

- Write more difficult test reviews (sarcasm, slang, short reviews) and measure topic accuracy.
- Implement the sarcasm handling described above.
- Process large CSV files in chunks.
- Compare with another model (or a small scikit-learn classifier) on the same tests.

## Author

Developed by Elba for the NV ProjectLab AI Engineer assignment.
