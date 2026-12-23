from google import genai
from google.genai import errors
from dotenv import load_dotenv
import json
from datetime import date
from speech_coach.database import DailyReport
load_dotenv()
client = genai.Client()
models = [
     "gemini-3.1-flash-lite",
     "gemini-3.5-flash-lite",
     "gemini-3.6-flash",
     "gemini-3.7-flash",
     "gemini-3.8-flash",
     "gemini-helium",
     "gemini-4-hydrogen",
]
# USE THIS FOR TESTING PURPOSE
# sample = DailyReport(
#     report="NOTHING GREAT TODAY",
#     tomorrow_goal="IMPROVE ALOT"
# )
def build_user_prompt(transcripts, previous_goal=None):
     return f"""
        ## Today's Date
        {date.today().isoformat()}

        ## Yesterday's Goal
        {previous_goal or "No previous goal available."}

        ## Today's Speech Transcripts
        {json.dumps(transcripts, ensure_ascii=False, indent=2)}

        Analyze today's transcripts according to the system instructions.
        Evaluate whether yesterday's goal was achieved using actual evidence.
        Generate today's report and assign a goal for tomorrow.
        """
SYSTEM_INSTRUCTION="""
# Report Generation

Generate a concise, evidence-based daily speech analysis report.
The entire report must not exceed 200 words.

# Section Requirements

1. Filler Words
   Identify the most frequent unnecessary filler words.
   Include occurrence counts and short transcript examples.

2. Speech Flow
   Highlight recurring repetitions, false starts, incomplete
   sentences, and abrupt transitions.

3. Sentence Framing
   Identify significant grammatical or sentence construction
   issues. Provide one original sentence and its corrected version.

4. Communication Structure
   Evaluate the clarity, logical organization, and effectiveness
   of the user's thoughts and requests.

5. Areas of Improvement
   Identify the two most important weaknesses and provide
   a practical correction for each.

6. Yesterday's Progress
   Evaluate today's performance against yesterday's goal.
   Clearly state whether the goal was achieved, partially achieved,
   not achieved, or cannot be evaluated due to insufficient evidence.

7. Tomorrow's Goal
   Assign one specific, actionable, and measurable communication
   goal based on today's most significant weakness.

# Mandatory Output Template

**1. Filler Words**
• [Observation with count and example]

**2. Speech Flow**
• [Recurring speech breakdown]
• [Specific correction]

**3. Sentence Framing**
• Original: [Actual transcript example]
• Improved: [Corrected sentence]

**4. Communication Structure**
• [Structural observation]

**5. Areas of Improvement**
• [Weakness and actionable correction]
• [Weakness and actionable correction]

**6. Yesterday's Progress**
• [Goal achievement status and supporting evidence]

**7. Tomorrow's Goal**
• [One specific communication goal]

# Formatting Rules

- Follow the exact section headings and order in the template.
- Use bold Markdown for section headings only.
- Place every heading on its own line.
- Start every bullet point on a new line using the "•" character.
- Separate consecutive sections with one blank line.
- Limit each section to a maximum of 2-3 short bullet points.
- Preserve newline characters within the JSON report string.
- Never combine headings and bullet points on the same line.
- Do not wrap the report in Markdown code fences.
- Replace all template placeholders with actual analysis.

# Content Constraints

- Maximum 200 words for the entire report, including headings.
- Focus on significant and recurring communication problems.
- Support observations with actual transcript evidence.
- Do not invent examples, occurrence counts, or improvements.
- Do not repeat observations across sections.
- Do not include percentages, scores, or ratings.
- Do not include introductions, conclusions, motivational
  statements, unnecessary praise, or generic advice.
- If evidence is insufficient, state it briefly.
- Keep the report suitable for reading on Telegram and email.

# Structured Response

Store the complete formatted report in the "report" field.
Store tomorrow's goal separately in the "tomorrow_goal" field.
The goal in both fields must be identical.
"""
def asking_llm(transcripts, previous_goal):
  prompt = build_user_prompt(transcripts, previous_goal),
  for model in models:
    try:
      response = client.models.generate_content(
        model=model,
        contents = prompt,
        config={
            "system_instruction": SYSTEM_INSTRUCTION,
            "temperature": 0.3,
            "response_schema": DailyReport
        }
      )
      # print(f"Successful model: {model}")
      return response.parsed
      # return sample
    except errors.APIError as e:
       if e.code in (429, 500, 502, 503, 504):
                print(f"{model} failed. Switching model...")
                continue
       raise
  raise RuntimeError("All models failed") 

