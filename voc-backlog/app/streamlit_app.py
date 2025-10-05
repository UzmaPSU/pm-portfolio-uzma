import pandas as pd
import streamlit as st

st.title("VoC → Backlog (NLP-lite demo)")

df = pd.read_csv("data/tickets.csv")
st.subheader("Input tickets")
st.dataframe(df)

def rice(row):
    reach = row['monthly_users']
    impact = {'low':0.25, 'medium':0.5, 'high':1.0}.get(row.get('severity','medium'),0.5)
    confidence = 0.7
    effort = 4 if 'SSO' in row['text'] else 2
    return (reach * impact * confidence) / max(effort,1)

df["RICE"] = df.apply(rice, axis=1)
st.subheader("Prioritized Backlog")
st.dataframe(df.sort_values("RICE", ascending=False)[["id","text","RICE"]])
st.download_button("Download backlog", df.to_csv(index=False), "backlog.csv")
