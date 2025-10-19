import streamlit as st
import pandas as pd
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="link"
)

st.set_page_config(page_title="YouTube Comments Analyzer", page_icon="🎬", layout="wide")
st.title("YouTube Comments Analyzer")
st.write("Upload a CSV file containing YouTube comments (columns: `comment`, `date`)")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    
    df = pd.read_csv(uploaded_file)
    st.subheader("Data Preview")
    st.dataframe(df.head(10))

    if "comment" not in df.columns:
        st.error("The file must have a 'comment' column.")
    else:
    
        question = st.text_area(
            "What would you like to know about the comments?",
            "Summarize the overall sentiment, key topics, and viewer feedback."
        )

        if st.button("Analyze Comments"):
            with st.spinner("Analyzing comments... please wait ⏳"):
                # Sample comments to fit context window
                sample_comments = df["comment"].dropna().sample(min(100, len(df))).to_list()
                comments_text = "\n".join(sample_comments)

                # Build prompt
                prompt = f"""
You are a social media analyst AI.
Analyze these YouTube comments and answer the question below.

Comments:
{comments_text}

Question:
{question}
"""

                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[{"role": "user", "content": prompt}],
                )

                result = response.choices[0].message.content

            st.subheader("Analysis Result")
            st.write(result)
