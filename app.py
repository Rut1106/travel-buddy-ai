import streamlit as st
import google.generativeai as genai

# Setup API Key
genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])

st.set_page_config(page_title="Travel-Buddy AI", layout="centered")
st.title("✈️ Travel-Buddy AI")
st.write("Plan your dream trip with AI-powered itineraries.")

# User Inputs
with st.form("trip_form"):
    destination = st.text_input("Destination City", "Tokyo")
    days = st.number_input("Number of Days", min_value=1, max_value=14, value=3)
    budget = st.number_input("Total Budget ($)", min_value=500, value=1500)
    vibe = st.selectbox("What's your vibe?", ["Adventure", "Relaxing", "Luxury", "Foodie", "Budget-Friendly"])
    submit = st.form_submit_button("Generate My Itinerary")

if submit:
    with st.spinner(f"Planning your {vibe} trip to {destination}..."):
        # The Prompt Engineering (The "Agent" part)
        prompt = f"""
        Create a detailed {days}-day travel itinerary for {destination}.
        The traveler wants a '{vibe}' experience.
        The total budget is ${budget}.
        Include:
        1. A daily breakdown of activities.
        2. Estimated costs for each activity to fit the ${budget} budget.
        3. Tips on where to stay and eat.
        Please format this in clear Markdown.
        """
        
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)
        
        st.markdown(response.text)
        st.success("Trip generated! Have a safe flight!")