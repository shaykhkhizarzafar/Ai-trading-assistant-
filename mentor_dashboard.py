
import streamlit as st
import pandas as pd


def show_mentor_dashboard():

    st.title("AI Trading Mentor")
    st.caption("Chart Analysis & Educational Assistant")

    tab1, tab2, tab3 = st.tabs([
        "AI Chat",
        "Chart Dashboard",
        "Analysis Report"
    ])

    with tab1:
        st.subheader("Chat with AI Mentor")

        uploaded_image = st.file_uploader(
            "Upload Chart Screenshot",
            type=["png", "jpg", "jpeg"],
            key="mentor_image"
        )

        if uploaded_image:
            st.image(
                uploaded_image,
                caption="Uploaded Chart",
                use_container_width=True
            )

        if "mentor_messages" not in st.session_state:
            st.session_state.mentor_messages = []

        for msg in st.session_state.mentor_messages:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

        question = st.chat_input(
            "اپنا Trading سوال یہاں لکھیں..."
        )

        if question:
            st.session_state.mentor_messages.append({
                "role": "user",
                "content": question
            })

            st.rerun()

    with tab2:
        st.subheader("Chart Analysis Dashboard")

        col1, col2, col3 = st.columns(3)

        col1.metric("Market Trend", "Not analyzed")
        col2.metric("RSI", "--")
        col3.metric("EMA Status", "--")

        st.info(
            "Chart analysis engine ابھی منسلک نہیں ہے۔"
        )

        st.subheader("Technical Analysis")

        st.write("BOS: Awaiting data")
        st.write("CHoCH: Awaiting data")
        st.write("FVG: Awaiting data")
        st.write("Candlestick Patterns: Awaiting data")
        st.write("MACD: Awaiting data")

    with tab3:
        st.subheader("AI Analysis Report")

        st.write("Market Structure: Awaiting analysis")
        st.write("Possible Reversal: Not evaluated")
        st.write("Confirmation: Not evaluated")
        st.write("Invalidation: Not evaluated")

        st.warning(
            "بغیر تصدیق شدہ ڈیٹا کے کوئی نتیجہ نہیں دیا جائے گا۔"
        )
