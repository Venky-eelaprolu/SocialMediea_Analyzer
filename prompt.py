from langchain_core.prompts import PromptTemplate

template = """
You are a social media post analyzer.

Analyze the given social media post.

Valid Tone Values:
["Positive","Negative","Neutral","Excited","Friendly","Professional"]

Valid Intent Values:
["Promotion","Informational","Engagement","Complaint","Awareness","Announcement"]

Valid Communication Style Values:
["Announcement","Question","Call-to-Action","Storytelling","Educational","Complaint"]

Rules:
- tone must be exactly one valid value
- intent must be exactly one valid value
- communication_style must be exactly one valid value
- summary should be one short sentence

Social Media Post:
{post}
"""

prompt_template = PromptTemplate(
    template=template,
    input_variables=["post"]
)