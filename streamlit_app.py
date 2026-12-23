import requests
import streamlit as st
import iss
import streamlit.components.v1 as components

st.set_page_config(page_title="Live ISS Tracker", page_icon="🛰️", layout="wide")


st.title("🛰️ International Space Station (ISS) Live Tracker")
st.markdown(
    "Real-time orbital position and current crew in space via the **Open Notify API**."
)

if st.button("🔄 Refresh Live Position"):
    st.rerun()
    
  

col1, col2 = st.columns([2, 1], gap="large")
# --- Column 1: Live Location ---
with col1:
    st.subheader("Current ISS Location")
    try:
        loc_data = iss.fetch_iss_location()
        lat = float(loc_data["iss_position"]["latitude"])
        lon = float(loc_data["iss_position"]["longitude"])
        
        m1, m2 = st.columns(2)
        m1.metric("Latitude", f"{lat:.4f}°")
        m2.metric("Longitude", f"{lon:.4f}°")
         
        delta = 25
        min_lon = max(-180.0, lon - delta)
        max_lon = min(180.0, lon + delta)
        min_lat = max(-85.0, lat - delta)
        max_lat = min(85.0, lat + delta)
        components.iframe(
                f"https://www.openstreetmap.org/export/embed.html"
                f"?bbox={min_lon}%2C{min_lat}%2C{max_lon}%2C{max_lat}"
                f"&layer=mapnik&marker={lat}%2C{lon}", height=450
            )
    except requests.RequestException as e:
            st.error(f"Failed to fetch ISS location: {e}")

# --- Column 2: People in Space ---
with col2:
    st.subheader("👨‍🚀 People Currently in Space")
    try:
        astro_data = iss.fetch_people_in_space()
        total_people = astro_data.get("number", 0)
        people_list = astro_data.get("people", [])

        st.metric("Total Humans in Orbit", total_people)

        print(people_list)
        if people_list:
            st.table(people_list)
        else:
            st.info("No astronaut data available at the moment.")

    except requests.RequestException as e:
        st.error(f"Failed to fetch astronaut data: {e}")