
import streamlit as st
import pandas as pd

from chart_reader import inspect_chart_data


def show_mentor_dashboard():

    st.title("AI Trading Mentor")
    st.caption("Educational Chart Analysis Assistant")

    tab1, tab2, tab3 = st.tabs([
        "AI Chat",
        "Chart Dashboard",
        "Analysis Report"
    ])

    if "mentor_messages" not in st.session_state:
        st.session_state.mentor_messages = []

    if "chart_report" not in st.session_state:
        st.session_state.chart_report = None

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

            st.info(
                "تصویر موصول ہوگئی ہے۔ "
                "اصل Visual AI Analysis ابھی شامل نہیں ہوا۔"
            )

        for msg in st.session_state.mentor_messages:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

        question = st.chat_input(
            "Trading کے بارے میں سوال پوچھیں..."
        )

        if question:
            st.session_state.mentor_messages.append({
                "role": "user",
                "content": question
            })

            st.session_state.mentor_messages.append({
                "role": "assistant",
                "content": (
                    "آپ کا سوال موصول ہوگیا ہے۔ "
                    "AI Knowledge Engine اگلے مرحلے میں شامل ہوگا۔"
                )
            })

            st.rerun()

    with tab2:

        st.subheader("Chart Dashboard")

        st.info(
            "اس Dashboard میں تاریخی CSV ڈیٹا کی "
            "بنیادی جانچ کی جا سکتی ہے۔"
        )

        uploaded_csv = st.file_uploader(
            "Upload Historical OHLCV CSV",
            type=["csv"],
            key="mentor_csv"
        )

        if uploaded_csv:

            try:
                df = pd.read_csv(uploaded_csv)

                report = inspect_chart_data(df)

                if report["status"] == "success":

                    st.session_state.chart_report = report

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Latest Close",
                        report["latest_close"]
                    )

                    col2.metric(
                        "Latest Volume",
                        report["latest_volume"]
                    )

                    col3.metric(
                        "Candles",
                        report["candles_analyzed"]
                    )

                    st.success("Basic data reading successful.")

                else:
                    st.error(report["message"])

            except Exception as error:
                st.error(f"CSV Error: {error}")

    with tab3:

        st.subheader("Analysis Report")

        report = st.session_state.chart_report

        if report:

            st.write("Latest Open:", report["latest_open"])
            st.write("Latest High:", report["latest_high"])
            st.write("Latest Low:", report["latest_low"])
            st.write("Latest Close:", report["latest_close"])
            st.write("Latest Volume:", report["latest_volume"])
            st.write("Candles Analyzed:", report["candles_analyzed"])

        else:
            st.info(
                "Analysis report بنانے کے لیے پہلے CSV اپ لوڈ کریں۔"
            )

        st.warning(
            "یہ بنیادی ڈیٹا ریڈنگ ہے، "
            "مکمل Technical Analysis ابھی شامل نہیں ہے۔"
        )
