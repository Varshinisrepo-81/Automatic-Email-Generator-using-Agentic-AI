import streamlit as st
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

GOOGLE_API_KEY =  "AIzaSyBiAj5BJWtSwLv8KmlYEkiLri941SeEwu4"
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY
)
parser = StrOutputParser()

sender_email = "bvarshini736@gmail.com"
app_password = "vquuxghuvjnqqbcs"

st.title("📧 Agentic AI Email Generator")

goal = st.text_input("Enter your goal (Example: request leave, meeting reminder)")
receiver_email = st.text_input("Enter Receiver Email")

if st.button("Run AI Agent"):

    if goal == "" or receiver_email == "":
        st.warning("Please enter all fields")

    else:

        prompt = ChatPromptTemplate.from_template(
        """
        You are an AI email assistant.

        Step 1: Understand the goal
        Step 2: Decide the email purpose
        Step 3: Write a professional email

        Goal: {goal}

        Generate the final email.
        """
        )

        chain = prompt | llm | parser

        email_body = chain.invoke({"goal": goal})

        st.subheader("Generated Email")
        st.text_area("Email Content", email_body, height=250)

        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = receiver_email
        message["Subject"] = goal
        message.attach(MIMEText(email_body, "plain"))

        try:
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender_email, app_password)

            server.send_message(message)
            server.quit()

            st.success("✅ Email Sent Successfully!")

        except Exception as e:
            st.error(f"❌ Error: {e}")