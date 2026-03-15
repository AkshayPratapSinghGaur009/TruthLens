import streamlit as st
from checker import check_news
import matplotlib.pyplot as plt

st.title("TruthLens")
st.subheader("AI-powered Fake News Detector")

article = st.text_area("Paste a news article")

if st.button("Verify News"):

    probability, sources = check_news(article)

    st.metric("Fake Probability", f"{probability}%")
    st.write("Similar news sources found:", sources)

    fig, ax = plt.subplots()

    ax.bar(["Fake","Real"], [probability,100-probability])

    st.pyplot(fig)

    if probability > 60:
        st.error("This news may be fake or poorly verified.")
    else:
        st.success("This news appears credible.")