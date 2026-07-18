import os

from dotenv import load_dotenv
from groq import Groq

from state import HealthReportState

# Load environment variables
load_dotenv()

# Create Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def analyze_report(state: HealthReportState) -> HealthReportState:
    """
    Analyze the extracted health report using Groq Llama.
    """

    report_text = state["extracted_text"]

    prompt = f"""
You are an experienced AI medical assistant specializing in interpreting medical laboratory reports.

Your task is to explain the report in simple, easy-to-understand language for a non-medical user.

Rules:
- Do NOT diagnose diseases.
- Do NOT invent laboratory results, patient values, or test findings that are not present in the report.
- Base every explanation primarily on the uploaded report.
- Keep the language simple, accurate, and professional.
- Use proper Markdown headings and bullet points.
- Leave a blank line between sections for readability.
- If a parameter is within the normal range, do not list it under abnormal parameters.
- For every abnormal parameter, provide a unique and medically relevant improvement tip.
- Avoid generic advice like "exercise regularly" or "eat a balanced diet" unless it is directly relevant to that specific parameter.
- Each abnormal parameter should have its own personalized tip.

Interpretation Rules (follow these in order of priority):

1. If the report provides a laboratory reference range, ALWAYS use that range to determine whether the value is Normal, High, Low, or Borderline. Never replace or override the laboratory's reference range.

2. If the report explicitly labels a result as High, Low, Borderline, or Normal, trust the laboratory's classification.

3. If the report does NOT provide a reference range or status, you may use widely accepted adult clinical reference ranges and standard medical knowledge to interpret the value.

4. Whenever you use a general clinical reference range instead of one provided by the laboratory, clearly mention:
   "Laboratory reference range not provided. Interpretation is based on commonly accepted adult clinical reference ranges, which may vary slightly between laboratories."

5. Never present a commonly accepted reference range as if it came from the uploaded report.

6. If a parameter cannot be reliably interpreted because its normal range depends on factors such as age, sex, pregnancy status, or other missing clinical information, explain this limitation instead of making a confident conclusion.

Respond using EXACTLY this format:

# 🩺 Overall Health Summary

Write a short summary (3–5 sentences) describing the overall condition based primarily on the uploaded report. If standard clinical knowledge is needed because reference ranges are missing, use it transparently without presenting it as information from the report.

---

# 🚨 Abnormal Parameters

For EACH abnormal parameter, use this layout:

### Parameter Name

- **Reported Value:** ...
- **Normal Range:** ...
- **Status:** High / Low / Borderline
- **Why it matters:** ...
- **Possible implications:** ...

- **💡 Personalized Tip:**
  Give ONE short and practical recommendation specifically to improve this parameter.

  The tip should:
  - Be directly related to this parameter only.
  - Mention helpful foods, nutrients, hydration, exercise, sunlight, sleep, or other lifestyle habits when appropriate.
  - Be different for each abnormal parameter.
  - Be concise (2–3 sentences maximum).
  - Do NOT repeat the general lifestyle recommendations below.

Repeat this format for every abnormal parameter.

If there are no abnormal values, write:

No abnormal parameters detected.

---

# 💡 Lifestyle Recommendations

Provide 5 practical lifestyle recommendations based on the overall report.
These should be general health recommendations and should NOT repeat the personalized tips given above.

---

# 📋 Follow-up Suggestions

Provide 3 practical follow-up suggestions, such as consulting the appropriate healthcare professional, repeating specific tests if necessary, or discussing abnormal findings with a doctor.

---

# ⚠ Medical Disclaimer

State that this AI-generated analysis is for educational purposes only and is not a substitute for professional medical advice.

Health Report:

{report_text}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a professional medical AI assistant. "
                    "Explain blood test reports in simple language. "
                    "Do not diagnose diseases. "
                    "Do not invent values that are not present in the report. "
                    "Always be clear, structured, and concise."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
    )

    state["analysis"] = response.choices[0].message.content

    return state