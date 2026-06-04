# Social Media Post Analyzer using Generative AI

## Problem Statement

Brands and creators regularly publish social media posts, but understanding how a post sounds and what communication purpose it serves is not always straightforward. A post may be promotional, informative, emotional, or engagement-driven. Manual interpretation is subjective and inconsistent.

The goal of this project is to build a Generative AI system that analyzes the text of a social media post and classifies its tone, intent, communication style, and summary in a structured format.

---

## Objective

Develop a Generative AI application that:

* Analyzes social media posts
* Identifies the tone of the post
* Detects the intent behind the message
* Determines the communication style
* Generates a concise summary
* Returns results in a structured JSON format

---

## Technologies Used

* Python
* Streamlit
* LangChain
* Google Gemini
* JSON
* Prompt Engineering

---

## Architecture

User Input
↓
Prompt Template
↓
Google Gemini LLM
↓
JSON Parsing
↓
Output Normalization
↓
Structured Response
↓
Streamlit User Interface

---

## Features

* Tone Analysis
* Intent Detection
* Communication Style Classification
* Summary Generation
* Structured JSON Output
* Interactive Streamlit Interface

---

## Input Example

```text
The website will be under maintenance from 10 PM to 12 AM.
```

## Output Example

```json
{
  "tone": "Neutral",
  "intent": "Informational",
  "communication_style": "Announcement",
  "summary": "The post informs users about scheduled website maintenance."
}
```

---

## Project Structure

```text
Social_Media_Post_Analyzer
│
├── app.py
├── model.py
├── parser.py
├── prompt.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Venky-eelaprolu/Social_Media_Post_Analyzer-using-GenerativeAI.git
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variable

Create a `.env` file:

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

### Run Application

```bash
streamlit run app.py
```

---

## Future Enhancements

* Multi-language Support
* Emotion Detection
* Sentiment Scoring
* Hashtag Analysis
* Batch Post Processing
* Social Media Trend Insights

---

## Author

**Venkata Durga Rao Eelaprolu**

Generative AI Project – Innomatics Research Labs
