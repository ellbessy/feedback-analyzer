
import streamlit as st
import pandas as pd
from collections import Counter
from analyzer import analyze, analyze_many

st.set_page_config(
    page_title="Smart Feedback Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Smart Feedback Analyzer")
st.caption("AI-powered Customer Feedback Analysis")

tab1, tab2, tab3 = st.tabs([
    "Single Analysis",
    "Batch Analysis",
    "Statistics"
])

# SINGLE ANALYSIS

with tab1:

    review = st.text_area(
        "Enter customer review",
        placeholder="Write a review in Azerbaijani, Russian or English..."
    )

    if st.button("Analyze Review"):

        if review.strip():

            try:
                with st.spinner("Analyzing review..."):
                    result = analyze(review)

                st.success("Analysis completed!")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Sentiment",
                        result["sentiment"].upper()
                    )

                with col2:
                    st.metric(
                        "Confidence",
                        f'{result["confidence"]:.0%}'
                    )

                st.write("Topics:")

                for topic in result["topics"]:
                    st.write(f"• {topic}")

                st.json(result)

            except Exception as e:
                st.error(f"Error: {e}")

        else:
            st.warning("Please enter a review.")

# BATCH ANALYSIS

with tab2:

    uploaded_file = st.file_uploader(
        "Upload customer reviews CSV",
        type=["csv"]
    )

    if uploaded_file:

        try:
            df = pd.read_csv(uploaded_file)

            st.write("Uploaded data:")
            st.dataframe(df.head())

            column = st.selectbox(
                "Select review column",
                df.columns
            )

            if st.button("Analyze All Reviews"):

                reviews = (
                    df[column]
                    .dropna()
                    .astype(str)
                    .tolist()
                )

                if not reviews:
                    st.warning("No reviews found.")

                else:
                    try:
                        with st.spinner("Analyzing reviews..."):
                            results = analyze_many(reviews)

                        results_df = pd.DataFrame(results)

                        st.session_state["results"] = results_df

                        st.success(
                            f"Successfully analyzed {len(results)} reviews!"
                        )

                        st.dataframe(results_df)

                        st.download_button(
                            "Download Results CSV",
                            results_df.to_csv(
                                index=False
                            ).encode("utf-8-sig"),
                            "analysis_results.csv",
                            "text/csv"
                        )

                    except Exception as e:
                        st.error(f"Batch analysis error: {e}")

        except Exception as e:
            st.error(f"CSV error: {e}")

# STATISTICS

with tab3:

    if "results" in st.session_state:

        data = st.session_state["results"]

        st.subheader("Sentiment Distribution")

        sentiment_counts = data["sentiment"].value_counts()

        st.bar_chart(sentiment_counts)

        st.subheader("Sentiment Percentages")

        percentages = (
            data["sentiment"]
            .value_counts(normalize=True) * 100
        )

        st.dataframe(percentages.round(2))

        st.subheader("Topic Distribution")

        topics = [
            topic
            for topic_list in data["topics"]
            for topic in topic_list
        ]

        topic_counts = pd.Series(Counter(topics))

        if not topic_counts.empty:
            st.bar_chart(topic_counts)

        st.metric(
            "Total Reviews",
            len(data)
        )

        st.metric(
            "Average Confidence",
            f'{data["confidence"].mean():.0%}'
        )

    else:
        st.info("Please analyze a CSV file first.")
