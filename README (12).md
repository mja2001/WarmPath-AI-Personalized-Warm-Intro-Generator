# WarmPath AI – Personalized Warm Intro Generator

Turn two LinkedIn profiles into a specific, human warm intro message that cites real overlaps — so students stop sending ignored cold outreach.

Built for the **AI OpenBuild** hackathon (Devpost).

## Live Demo
[Add your Streamlit Community Cloud link here after deploying]

## Features
- Analyzes two profiles for concrete overlapping points
- Generates a natural warm intro message that must reference real details
- Shows its reasoning (overlaps found + why it works)
- Refuses to invent connections when none exist
- Clean Streamlit UI with example profiles

## Run Locally

1. Clone the repo
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Get a free Groq API key: https://console.groq.com
4. Run:
   ```bash
   streamlit run app.py
   ```
5. Paste your Groq API key in the sidebar

## Deploy to Streamlit Community Cloud
1. Push this repo to GitHub (public)
2. Go to https://share.streamlit.io
3. Connect the repo and set the main file to `app.py`
4. Add `GROQ_API_KEY` as a secret (optional – users can still paste it)

## Tech
- Streamlit
- Groq (Llama 3.3 / Mixtral via OpenAI-compatible API)
- Prompt engineering with strict grounding constraints

## Limitations
- Requires a free Groq API key for generation
- Quality depends on how much detail is in the pasted profiles
- Always review the message before sending
- Does not connect to LinkedIn directly (text paste only)

## License
MIT
