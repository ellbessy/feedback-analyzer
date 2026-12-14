# Smart Feedback Analyzer

An AI-powered multilingual feedback analysis tool that classifies customer reviews, identifies topics, and provides confidence scores.

## Features

- **Multilingual Analysis:** Supports Azerbaijani, Russian, and English.
- **Sentiment Classification:** Categorizes reviews as Positive, Neutral, or Negative.
- **Topic Detection:** Identifies four review topics: Price, Service, Quality, and Delivery.
- **Confidence Score:** Provides a confidence score for each prediction.
- **Batch Analysis:** Processes multiple reviews through CSV file uploads.
- **Statistics Dashboard:** Visualizes sentiment distribution and topic frequency.
- **JSON Output:** Displays structured analysis results.

## Tech Stack

- Python
- Google Gemini API
- Streamlit
- Pandas
- OpenAI Python SDK
- python-dotenv

## Project Structure

```text
feedback-analyzer/
│
├── app.py
├── analyzer.py
├── evaluate.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd feedback-analyzer
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

4. Run the application:

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`.

## Evaluation

The model was evaluated using a manually labeled test set of 23 customer reviews.

**Test Accuracy: 100% (23/23)**

The evaluation dataset includes:

- Azerbaijani reviews
- Russian reviews
- English reviews
- Positive, negative, and neutral examples
- Mixed-sentiment reviews
- Sarcastic expressions

Accuracy represents performance on this specific test set and does not guarantee the same results on unseen data.

## Model Selection

Google Gemini was selected for its multilingual text understanding capabilities and ability to return structured JSON responses.

The model is instructed to classify sentiment, identify relevant topics, and provide a confidence score.

## Limitations

- Sarcasm and irony may be difficult to interpret correctly.
- Informal spelling and slang can affect classification.
- Confidence scores are model-reported estimates, not calibrated probabilities.
- Performance may vary depending on the language and context of a review.

## Future Improvements

- Expand the evaluation dataset.
- Improve sarcasm detection.
- Add more detailed topic analysis.
- Compare different language models.
- Add interactive evaluation metrics.

## Author

Developed as part of the NV ProjectLab Junior AI Engineer assignment.
