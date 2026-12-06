import streamlit as st

# ==========================================
# IMPORT CHATBOT MODULE
# ==========================================

from chatbot import get_bot_response, load_faqs


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Picksy | Smart Shopping Assistant",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* =================================
   CHAT MESSAGE TEXT VISIBILITY FIX
================================= */

/* Chat message background */
div[data-testid="stChatMessage"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E5DDF5 !important;
    border-radius: 16px !important;
    padding: 16px !important;
    margin-bottom: 12px !important;
}

/* Main chat text */
div[data-testid="stChatMessage"] p,
div[data-testid="stChatMessage"] li,
div[data-testid="stChatMessage"] span,
div[data-testid="stChatMessage"] strong,
div[data-testid="stChatMessage"] h1,
div[data-testid="stChatMessage"] h2,
div[data-testid="stChatMessage"] h3,
div[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] {
    color: #302746 !important;
}

/* Chat input area */
div[data-testid="stChatInput"] textarea {
    background-color: #FFFFFF !important;
    color: #302746 !important;
    border: 1px solid #BDA6ED !important;
}

/* Placeholder text */
div[data-testid="stChatInput"] textarea::placeholder {
    color: #8B829F !important;
}

/* Chat input container */
.stChatInputContainer {
    background-color: #F8F6FF !important;
}

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #F8F6FF, #F1ECFF);
    color: #25213A;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #251A45, #48317C);
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

/* Brand */

.brand {
    font-size: 34px;
    font-weight: 800;
    color: #8055D9;
    letter-spacing: -1.5px;
}

.tagline {
    color: #827B99;
    font-size: 14px;
}

/* Hero */

.hero {
    background: linear-gradient(120deg, #6C43C5, #A17BEF);
    padding: 35px;
    border-radius: 22px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 10px 30px rgba(108,67,197,0.18);
}

.hero h1 {
    color: white;
    font-size: 36px;
    font-weight: 800;
}

.hero p {
    color: #F0E9FF;
    font-size: 16px;
}

/* Cards */

.info-card {
    background: white;
    padding: 22px;
    border-radius: 17px;
    border: 1px solid #EAE3FA;
    box-shadow: 0 5px 20px rgba(65,40,110,0.05);
    min-height: 125px;
}

.info-card h3 {
    color: #6C43C5;
    font-size: 19px;
}

.info-card p {
    color: #77718B;
    font-size: 13px;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(120deg, #7048C8, #946BE4);
    color: white !important;
    border: none;
    border-radius: 12px;
    font-weight: 600;
    padding: 10px 18px;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #5633A5;
    transform: translateY(-2px);
}

/* Chat */

div[data-testid="stChatMessage"] {
    border-radius: 15px;
}

/* Input */

.stChatInput textarea {
    border-radius: 14px !important;
}

/* Section titles */

.section-title {
    font-size: 24px;
    font-weight: 750;
    color: #342451;
    margin-top: 25px;
}

/* Footer */

.footer {
    text-align: center;
    color: #89829B;
    font-size: 12px;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "page" not in st.session_state:
    st.session_state.page = "Home"


# ==========================================
# FAQ DATABASE
# ==========================================

faq_data = load_faqs()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <div style="text-align:center; padding:15px 0;">
        <div style="font-size:45px;">🛍️</div>
        <h1 style="font-size:30px; margin:0;">PICKSY</h1>
        <p style="font-size:12px; opacity:0.8;">
        SMART SHOPPING ASSISTANT
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### 🧭 Navigation")

    if st.button("🏠 Home", use_container_width=True):
        st.session_state.page = "Home"
        st.rerun()

    if st.button("💬 Chat Assistant", use_container_width=True):
        st.session_state.page = "Chat Assistant"
        st.rerun()

    if st.button("❓ FAQ Center", use_container_width=True):
        st.session_state.page = "FAQ Center"
        st.rerun()

    if st.button("📦 Order Help", use_container_width=True):
        st.session_state.page = "Order Help"
        st.rerun()

    st.divider()

    st.markdown("### 💜 About Picksy")

    st.caption(
        "Your friendly shopping assistant for quick answers "
        "and better shopping experiences."
    )

    st.markdown("---")

    st.markdown("🟢 Assistant Status: Online")

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []
        st.rerun()


# ==========================================
# HOME PAGE
# ==========================================

if st.session_state.page == "Home":

    st.markdown(
        '<div class="brand">PICKSY 🛍️</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="tagline">Your Smart Shopping Companion</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown("""
    <div class="hero">
        <h1>Shopping made simpler. 💜</h1>
        <p>
        Have a question? Picksy is here to help!
        Get instant answers about orders, payments,
        shipping, refunds and much more.
        </p>
        <h3>✨ Ask. Explore. Shop smarter.</h3>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">What can I help you with?</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    cards = [
        ("📦", "Order Tracking", "Check your order status."),
        ("🚚", "Shipping", "Learn about delivery."),
        ("💳", "Payments", "Explore payment methods."),
        ("🔄", "Returns", "Understand return policies."),
        ("💰", "Refunds", "Get refund information."),
        ("🎁", "Offers", "Explore discounts and coupons.")
    ]

    columns = [col1, col2, col3]

    for i, (emoji, title, desc) in enumerate(cards):

        with columns[i % 3]:

            st.markdown(f"""
            <div class="info-card">
                <div style="font-size:30px;">{emoji}</div>
                <h3>{title}</h3>
                <p>{desc}</p>
            </div>
            """, unsafe_allow_html=True)

        if i % 3 == 2:
            st.write("")

    st.write("")

    if st.button(
        "💬 Start Chatting with Picksy",
        use_container_width=True
    ):
        st.session_state.page = "Chat Assistant"
        st.rerun()


# ==========================================
# CHAT ASSISTANT
# ==========================================

elif st.session_state.page == "Chat Assistant":

    st.markdown(
        '<div class="brand">💬 Picksy Chat Assistant</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Ask anything about your shopping experience."
    )

    st.success(
        "🟢 Picksy is online and ready to assist you!"
    )

    # Welcome message

    if not st.session_state.messages:

        with st.chat_message("assistant", avatar="🛍️"):

            st.markdown("""
            Hey there! Welcome to **Picksy**! 💜

            I'm your personal shopping assistant.

            How can I help you today?
            """)

    # Display chat history

    for msg in st.session_state.messages:

        with st.chat_message(
            msg["role"],
            avatar="🛍️" if msg["role"] == "assistant" else "👤"
        ):

            st.markdown(msg["content"])

    # Quick questions

    st.markdown("#### ✨ Quick Questions")

    suggestions = [
        "How can I track my order?",
        "What is your return policy?",
        "Which payment methods are available?",
        "How long does delivery take?"
    ]

    cols = st.columns(2)

    for i, question in enumerate(suggestions):

        with cols[i % 2]:

            if st.button(
                question,
                key=f"suggestion_{i}",
                use_container_width=True
            ):

                st.session_state.pending_question = question
                st.rerun()

    # Chat input

    user_input = st.chat_input(
        "Type your shopping question here..."
    )

    if "pending_question" in st.session_state:

        user_input = st.session_state.pop("pending_question")

    if user_input:

        # Save user message

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        # Get response from chatbot.py

        response = get_bot_response(user_input)

        # Save bot response

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        st.rerun()


# ==========================================
# FAQ CENTER
# ==========================================

elif st.session_state.page == "FAQ Center":

    st.markdown(
        '<div class="brand">❓ Frequently Asked Questions</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Find quick answers to common shopping questions."
    )

    if not faq_data:

        st.error(
            "FAQ database could not be loaded. "
            "Please check your faqs.json file."
        )

    else:

        for category, data in faq_data.items():

            keywords = data.get("keywords", [])

            if category in ["greetings", "thanks", "goodbye"]:
                continue

            title = category.replace("_", " ").title()

            with st.expander(f"✨ {title}"):

                st.markdown(
                    data.get("answer", "No answer available.")
                )

                if keywords:

                    st.caption(
                        "Related keywords: " + ", ".join(keywords)
                    )


# ==========================================
# ORDER HELP
# ==========================================

elif st.session_state.page == "Order Help":

    st.markdown(
        '<div class="brand">📦 Order Assistance</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Need help with an order? Enter your demo order ID below."
    )

    order_id = st.text_input(
        "Enter Order ID",
        placeholder="Example: PKS10245"
    )

    if st.button("Track My Order"):

        if order_id.strip():

            st.success("Demo order lookup completed!")

            st.info(
                f"""
                **Order ID:** {order_id}

                **Demo Status:** Your order is being processed.

                **Estimated Delivery:** 3–7 business days.

                Note: This is a sample response.
                Connect a real order management system
                for live tracking.
                """
            )

        else:

            st.warning("Please enter an order ID.")


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    <b>💜 PICKSY</b><br>
    Your Smart Shopping Companion<br>
    Made with Streamlit | © 2026 Picksy
</div>
""", unsafe_allow_html=True)