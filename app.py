import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

data = pd.read_csv("scam.csv")
model = make_pipeline(
    TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)),
    LogisticRegression(max_iter=1000))
model.fit(data["message"], data["label"])

st.title("UPI & KYC Scam Bot")
st.chat_message("assistant").write("Paste a message and I'll check it.")

text = st.chat_input("Paste a message")
if text:
    st.chat_message("user").text(text)
    if model.predict([text])[0] == "scam":
        reply = ("This looks like a **scam**. Don't click links or share "
                 "your OTP or PIN. In India, report fraud on 1930.")
    else:
        reply = ("I don't see strong scam signs, but I can be wrong. "
                 "Check with your bank using its official number.")
    st.chat_message("assistant").write(reply)
