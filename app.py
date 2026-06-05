import os
from dotenv import load_dotenv

import streamlit as st

from model import llm
from parser import PostAnalysis
from prompt import prompt_template

load_dotenv()

os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_PROJECT"] = "SocialMedia_Analyzer"


def normalize(result):

    # Tone
    tone = result.get("tone", "").lower()

    if "neutral" in tone:
        result["tone"] = "Neutral"
    elif "positive" in tone:
        result["tone"] = "Positive"
    elif "negative" in tone:
        result["tone"] = "Negative"
    elif "friendly" in tone:
        result["tone"] = "Friendly"
    elif "excited" in tone:
        result["tone"] = "Excited"
    else:
        result["tone"] = "Professional"

    # Intent
    intent = result.get("intent", "").lower()

    if "promotion" in intent:
        result["intent"] = "Promotion"
    elif "complaint" in intent:
        result["intent"] = "Complaint"
    elif "engagement" in intent:
        result["intent"] = "Engagement"
    elif "awareness" in intent:
        result["intent"] = "Awareness"
    elif "announcement" in intent:
        result["intent"] = "Announcement"
    else:
        result["intent"] = "Informational"

    # Communication Style
    style = result.get("communication_style", "").lower()

    if "question" in style:
        result["communication_style"] = "Question"
    elif "story" in style:
        result["communication_style"] = "Storytelling"
    elif "educational" in style:
        result["communication_style"] = "Educational"
    elif "call" in style:
        result["communication_style"] = "Call-to-Action"
    elif "complaint" in style:
        result["communication_style"] = "Complaint"
    else:
        result["communication_style"] = "Announcement"

    return result


st.set_page_config(
    page_title="Social Media Post Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Social Media Post Analyzer")

post = st.text_area(
    "Enter Social Media Post",
    height=150
)

if st.button("Analyze"):

    if not post.strip():
        st.warning("Please enter a social media post.")

    else:

        try:

            prompt = prompt_template.format(post=post)

            structured_llm = llm.with_structured_output(
                PostAnalysis
            )

            response = structured_llm.invoke(prompt)

            result = response.model_dump()

            result = normalize(result)

            st.success("Analysis Complete")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.info(
                    f"**Tone**\n\n{result['tone']}"
                )

            with col2:
                st.info(
                    f"**Intent**\n\n{result['intent']}"
                )

            with col3:
                st.info(
                    f"**Communication Style**\n\n{result['communication_style']}"
                )

            st.subheader("Summary")
            st.success(result["summary"])

            with st.expander("View JSON Output"):
                st.json(result)

        except Exception as e:
            st.error(f"Error: {str(e)}")