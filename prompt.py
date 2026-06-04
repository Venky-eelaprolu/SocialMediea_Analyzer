from langchain_core.prompts import PromptTemplate

template = """
You are a JSON classification system.

TASK:
Analyze the social media post and classify it.

You MUST return ONLY JSON.

Valid Tone Values:
["Positive","Negative","Neutral","Excited","Friendly","Professional"]

Valid Intent Values:
["Promotion","Informational","Engagement","Complaint","Awareness","Announcement"]

Valid Communication Style Values:
["Announcement","Question","Call-to-Action","Storytelling","Educational","Complaint"]

RULES:
- tone MUST be exactly one value from Valid Tone Values
- intent MUST be exactly one value from Valid Intent Values
- communication_style MUST be exactly one value from Valid Communication Style Values
- Do NOT create new labels
- Do NOT explain
- Do NOT write sentences for tone, intent, or communication_style
- Return JSON only

Example Input:
The website will be under maintenance from 10 PM to 12 AM.

Example Output:
{
  "tone":"Neutral",
  "intent":"Informational",
  "communication_style":"Announcement",
  "summary":"The post informs users about scheduled website maintenance."
}

Social Media Post:
{post}
"""

prompt_template = PromptTemplate(
    template=template,
    input_variables=["post"]
)