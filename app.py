import streamlit as st
from gemini_backend import get_ai_response

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="NyayaGuide",
    page_icon="⚖️",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown("""
<style>
body {
    background-color: #f4f6f8;
}

.card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e0e0e0;
    margin-bottom: 20px;
}


.bot-msg {
    background-color: #e5e7eb;
    padding: 8px 12px;
    border-radius: 10px;
    margin-bottom: 8px;
    max-width: 80%;

    /* 🔥 Scroll inside bot message */
    max-height: 250px;
    overflow-y: auto;
    white-space: pre-wrap;
}


.bot-msg {
    background-color: #e5e7eb;
    padding: 8px 12px;
    border-radius: 10px;
    margin-bottom: 8px;
    max-width: 80%;
}

.disclaimer {
    background-color: #fff4e5;
    padding: 15px;
    border-radius: 10px;
    border-left: 6px solid #ff9800;
    font-size: 0.9rem;
}

.section-title {
    font-size: 1.2rem;
    font-weight: 600;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# MAIN LAYOUT
# --------------------------------------------------
left_col, right_col = st.columns([1.2, 1])

# ==================================================
# LEFT SIDE – INFORMATION PANEL
# ==================================================
with left_col:
    

    st.markdown("## ⚖️ NyayaGuide")
    st.markdown("### An AI assistant for understanding court procedures and citizen rights")

    st.markdown("---")

    st.markdown("<div class='section-title'>Why NyayaGuide?</div>", unsafe_allow_html=True)
    st.write("""
    NyayaGuide explains court procedures in **simple, neutral language**
    so citizens can understand how the judicial system works.
    """)

    st.markdown("<div class='section-title'>What You Can Ask</div>", unsafe_allow_html=True)
    st.write("""
    • How does a court case begin?  
    • What happens during hearings?  
    • What is a summons or notice?  
    • What are court case stages?
    """)

    st.markdown("<div class='section-title'>Important Disclaimer</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='disclaimer'>
    This system is for <strong>informational purposes only</strong>.
    <br><br>
    ❌ No legal advice  
    ❌ No law interpretation  
    ❌ No case analysis  
    </div>
    """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# ==================================================
# RIGHT SIDE – CHATBOT PANEL
# ==================================================
# ==================================================
# RIGHT SIDE – CHATBOT PANEL
# ==================================================
with right_col:
 
    st.markdown("### 💬 Court Procedure Helpdesk")

    if "chat" not in st.session_state:
        st.session_state.chat = []

    # ---------------- CHAT DISPLAY ----------------
    for msg in st.session_state.chat:
        if msg["role"] == "user":
            st.markdown(
                f"<div class='user-msg'>{msg['text']}</div>",
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"<div class='bot-msg'>{msg['text']}</div>",
                unsafe_allow_html=True
            )

    # ---------------- INPUT ----------------
    user_input = st.text_input(
        "Ask about court procedures",
        placeholder="Example: What happens after a case is filed?"
    )

    if st.button("Send") and user_input.strip():
        # Add user message
        st.session_state.chat.append({
            "role": "user",
            "text": user_input
        })

        with st.spinner("Preparing response..."):
            response = get_ai_response(user_input)

        # 🔥 UPDATE bot response instead of appending
        bot_found = False
        for msg in st.session_state.chat:
            if msg["role"] == "bot":
                msg["text"] = response
                bot_found = True
                break

        if not bot_found:
            st.session_state.chat.append({
                "role": "bot",
                "text": response
            })

        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown(
    "<p style='text-align:center; font-size:0.85rem; color:#777;'>"
    "NyayaGuide • Public Court Process Information Interface"
    "</p>",
    unsafe_allow_html=True
)
