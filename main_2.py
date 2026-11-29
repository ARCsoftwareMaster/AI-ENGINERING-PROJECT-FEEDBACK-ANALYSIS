import requests
import streamlit as st
from collections import Counter
from database import init_db, load_historical, save_result, DB_FILE

API = ''

init_db()

st.title("Customer Feedback Analyzer")
st.write("Paste your customer reviews below, one review per line.")

reviews_text = st.text_area("Reviews", height=200)

if st.button("Analyze"):
    reviews = [line.strip() for line in reviews_text.split("\n") if line.strip() ]

    if not reviews:
        st.warning("Please paste at least one review.")
    else:
        results = []
        for review in reviews:
            try:
                response = requests.post(API, json={"text": review})
                data = response.json()
                results.append({
                    "review": review,
                    "label": data["label"],
                    "score": data["score"],
                    "theme": data["theme"]
                })

            except Exception:
                results.append({
                                    "review": review,
                                    "label": "error",
                                    "score": 0,
                                    "theme": "error"
                                })

        st.session_state.results = results
if "results" in st.session_state:
    results = st.session_state.results

    st.subheader("Results")
    st.dataframe(results)

    scores = [r["score"] for r in results if r["label"]!= "error"]
    positive = [ r for r in results if r["score"] == "positive"]
    themes = [r["score"] for r in results if r["theme"]!= "error"]

    st.subheader("Summary")
    col1, col2, col3 = st.columns(3)
    col1.metric("Reviews", len(results))
    if scores:
        col2.metric("Average score", round(sum(scores) / len(scores), 1))
        col3.metric("% Positive", f"{round(len(positive) / len(results) * 100)}%")

    if themes:
        top_theme = Counter(themes).most_common(1)[0][0]
        st.info(f"Customers talk most about: **{top_theme}**")

    if st.button(""):
        save_result(results)
        st.success(f"Saved {len(results)} reviews to {DB_FILE}")


with st.expander("Saved history (all reviews in the database)"):
    hisory = load_historical
    if hisory():
        st.write(f"Total saved so far:{len(hisory)}")
        st.dataframe(
            [{"review": r[0], "label": r[1], "score": r[2], "theme": r[3]} for r in hisory]
        )

    else:
        st.write("Nothing saved yet.")

