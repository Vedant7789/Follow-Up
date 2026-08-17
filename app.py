import json
import streamlit as st
from timing_engine import predict_next_contact
from message_generator import generate_followup_message

st.set_page_config(page_title="Sojo Follow-Up Engine (prototype)", page_icon="💇")

st.title("Follow-Up & Return-Timing Prototype")
st.caption(
    "A small exploration of one part of Sojo's product loop: "
    "*Visit completed → Return timing identified → Follow-up prepared*. "
    "Built with mock data, not affiliated with or using any real Metry AI / Sojo data."
)

with open("data/clients.json") as f:
    clients = json.load(f)

names = {c["name"]: c for c in clients}
selected_name = st.selectbox("Select a client", list(names.keys()))
client = names[selected_name]

st.subheader("Visit history")
for v in client["visits"]:
    st.write(f"**{v['date']}** — {v['service']} with {v['staff']}  \n_{v['notes']}_")

timing = predict_next_contact(client)

st.subheader("Predicted return timing")
col1, col2, col3 = st.columns(3)
col1.metric("Predicted due date", timing["predicted_due_date"])
col2.metric("Suggested contact date", timing["suggested_contact_date"])
col3.metric("Interval used (days)", timing["interval_days"])
st.caption(f"Basis: {timing['basis']}")

st.subheader("Generated follow-up message")
if st.button("Generate message"):
    with st.spinner("Writing a personalized message..."):
        message = generate_followup_message(client, timing)
    st.success(message)
