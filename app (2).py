import streamlit as st
import os
from openai import OpenAI

# Page config
st.set_page_config(
    page_title="WarmPath AI",
    page_icon="🤝",
    layout="wide"
)

st.title("🤝 WarmPath AI")
st.markdown("**Turn two LinkedIn profiles into a specific, human warm intro message that cites real overlaps.**")
st.caption("Built for AI OpenBuild hackathon • Students & early-career professionals")

# Sidebar for API key
with st.sidebar:
    st.header("Settings")
    api_key = st.text_input(
        "Groq API Key",
        type="password",
        help="Get a free key at https://console.groq.com",
        value=os.getenv("GROQ_API_KEY", "")
    )
    model = st.selectbox(
        "Model",
        ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "mixtral-8x7b-32768"],
        index=0
    )
    st.markdown("---")
    st.markdown("**How to use**")
    st.markdown("1. Paste two LinkedIn profiles (or profile + goal)")
    st.markdown("2. Click Generate")
    st.markdown("3. Copy the message")
    st.warning("Always review AI suggestions before sending. Never invent facts.")

# Example profiles
EXAMPLE_A = """Alex Rivera
Software Engineering Student at University of Jordan
Interested in Web3, Solana, and AI agents.
Previously built a portfolio website and contributed to open-source projects.
Looking for summer internships in blockchain or AI startups.
Skills: Python, React, Prompt Engineering, Solana
"""

EXAMPLE_B = """Sarah Chen
Founder at ChainLabs | Former Software Engineer at Google
Building AI tools for Web3 developers.
Alumni of Stanford. Mentors students interested in blockchain.
Recently posted about the need for better developer onboarding in Solana.
Open to connecting with motivated students working on AI + crypto projects.
"""

# Main inputs
col1, col2 = st.columns(2)

with col1:
    st.subheader("Profile A (You or Sender)")
    profile_a = st.text_area(
        "Paste LinkedIn text or summary",
        value=EXAMPLE_A,
        height=280,
        key="profile_a"
    )

with col2:
    st.subheader("Profile B (Target Person)")
    profile_b = st.text_area(
        "Paste LinkedIn text or summary",
        value=EXAMPLE_B,
        height=280,
        key="profile_b"
    )

# System prompt
SYSTEM_PROMPT = """You are WarmPath AI, an expert at writing highly personalized warm introductions for students and early-career professionals.

Given two LinkedIn profile texts (or one profile + a goal), do the following:

1. Identify 2–4 concrete, specific overlaps or connection points (skills, experiences, education, interests, locations, recent activity, mutual connections, etc.). Be precise — quote or closely paraphrase real details from the text. If there are almost no real overlaps, say so clearly.

2. Write a natural, concise warm intro message (80–140 words) that references at least one specific overlap. It should feel human, not salesy or generic. Make it usable as a LinkedIn DM or short email.

3. Provide 1 short follow-up suggestion.

4. Explain in 2–3 sentences exactly which details you used and why this version is stronger than a generic message.

If the input is too short or lacks useful details, ask for more specific text instead of inventing connections.

Never invent facts that are not present in the provided profiles.

Format your response exactly like this:

**Overlaps Found:**
- point 1
- point 2

**Warm Intro Message:**
[message here]

**Follow-up Suggestion:**
[one short line]

**Why This Works:**
[2-3 sentences]
"""

def generate_intro(profile_a: str, profile_b: str, api_key: str, model: str) -> str:
    if not api_key:
        return "⚠️ Please enter a Groq API key in the sidebar."
    
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )
    
    user_content = f"""Profile A (Sender):
{profile_a}

Profile B (Target):
{profile_b}

Generate the warm intro analysis now."""
    
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_content}
            ],
            temperature=0.4,
            max_tokens=800
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"❌ Error: {str(e)}\n\nMake sure your Groq API key is valid."

# Generate button
if st.button("✨ Generate Warm Intro", type="primary", use_container_width=True):
    if not profile_a.strip() or not profile_b.strip():
        st.error("Please paste both profiles.")
    else:
        with st.spinner("Analyzing overlaps and writing message..."):
            result = generate_intro(profile_a, profile_b, api_key, model)
        
        st.markdown("---")
        st.subheader("Result")
        st.markdown(result)
        
        # Copy-friendly plain text version
        with st.expander("Copy as plain text"):
            st.code(result, language=None)

# Footer
st.markdown("---")
st.caption("WarmPath AI • AI OpenBuild 2026 • Always review before sending. Model may miss context or have limitations.")
st.caption("Get a free Groq API key: https://console.groq.com")
