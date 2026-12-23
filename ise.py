# Open Notify API Endpoints
import streamlit as st
import requests

ISS_LOCATION_URL = "http://api.open-notify.org/iss-now.json"
PEOPLE_IN_SPACE_URL = "http://api.open-notify.org/astros.json"


def fetch_iss_location():
    """Fetch current latitude, longitude, and timestamp of the ISS."""
    response = requests.get(ISS_LOCATION_URL, timeout=10)
    response.raise_for_status()
    return response.json()

@st.cache_data(ttl=300)  # Cache astronaut data for 5 minutes
def fetch_people_in_space():
    """Fetch the current list of people in space and their spacecraft."""
    response = requests.get(PEOPLE_IN_SPACE_URL, timeout=10)
    response.raise_for_status()
    return response.json()