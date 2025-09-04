import streamlit as st
import requests

st.title("AI-Driven Customer Support Multi-Agent System")
st.markdown("Enter a customer conversation to process it through the multi-agent system.")

conversation = st.text_area("Customer Conversation", height=200)

if st.button("Process Conversation"):
    if conversation:
        try:
            response = requests.post("http://localhost:8000/process", json={"conversation": conversation})
            if response.status_code == 200:
                result = response.json()
                st.subheader("Results")
                st.write(f"**Summary:** {result['summary']}")
                st.write(f"**Actions:** {', '.join(result['actions'])}")
                st.write(f"**Sentiment:** {result['sentiment']}")
                st.write(f"**Resolution Recommendation:** {result['resolution_recommendation']}")
                st.write(f"**Routed To:** {result['routed_to']}")
                st.write(f"**Estimated Resolution Time:** {result['estimated_resolution_time_days']} days")
            else:
                st.error("Error processing conversation.")
        except Exception as e:
            st.error(f"Connection error: {e}")
    else:
        st.warning("Please enter a conversation.")

st.markdown("---")
st.markdown("**Features:** Summary generation, action extraction, sentiment analysis, resolution recommendation, task routing, time estimation, and proactive notifications.")
