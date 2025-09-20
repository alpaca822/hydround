import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="Hydround Prototype", layout="wide")
st.title("💧 Hydround – Groundwater Safety Prototype")
st.markdown("### Test Your Well Water")
st.write("Adjust the sliders to simulate groundwater sensor readings.")

# --- Initialize session state for trends ---
if 'trend_data' not in st.session_state:
    st.session_state.trend_data = pd.DataFrame(columns=['Reading','Nitrate','pH','Conductivity','Status'])

# --- Input sliders ---
nitrate = st.slider("Nitrate (mg/L)", 0.0, 20.0, 5.0)
ph = st.slider("pH", 4.0, 10.0, 7.0)
temperature = st.slider("Temperature (°C)", 0.0, 40.0, 20.0)
conductivity = st.slider("Conductivity (µS/cm)", 100, 2000, 500)

# --- Water safety logic ---
def water_status(nitrate, ph, temperature, conductivity):
    if nitrate > 10 or ph < 6.5 or ph > 8.5 or conductivity > 1500 or temperature < 5 or temperature > 35:
        return "Unsafe"
    elif nitrate > 5 or (6.5 <= ph <= 7.5 and conductivity > 1000):
        return "Risky"
    else:
        return "Safe"

status = water_status(nitrate, ph, temperature, conductivity)

# --- Show result ---
st.subheader("✅ Water Safety Result:")
if status == "Safe":
    st.success("🟢 Safe – Water is drinkable and safe for irrigation.")
elif status == "Risky":
    st.warning("🟡 Risky – Water is usable but contamination is building up. Monitor closely.")
else:
    st.error("🔴 Unsafe – Water is contaminated. Do not drink. Test further.")

# --- Health guidance box ---
st.markdown("### 🩺 Health Guidance")
st.markdown("""
- **Safe (🟢)** → Meets WHO standards.  
- **Risky (🟡)** → May lead to long-term health or crop issues.  
- **Unsafe (🔴)** → Immediate risk of nitrate poisoning or contamination.  
""")

# --- Add current reading to trend ---
if st.button("Run Test / Add Reading"):
    new_row = pd.DataFrame({
        'Reading': [len(st.session_state.trend_data)+1],
        'Nitrate': [nitrate],
        'pH': [ph],
        'Conductivity': [conductivity],
        'Status': [status]
    })
    st.session_state.trend_data = pd.concat([st.session_state.trend_data, new_row], ignore_index=True)

# --- Trend Graph ---
# --- Trend Graphs for Each Parameter ---
if not st.session_state.trend_data.empty:
    st.subheader("📈 Trend of Water Quality for This Well")
    
    # Nitrate Trend
    st.markdown("**Nitrate (mg/L)**")
    st.line_chart(st.session_state.trend_data.set_index('Reading')['Nitrate'])
    
    # pH Trend
    st.markdown("**pH**")
    st.line_chart(st.session_state.trend_data.set_index('Reading')['pH'])
    
    # Conductivity Trend
    st.markdown("**Conductivity (µS/cm)**")
    st.line_chart(st.session_state.trend_data.set_index('Reading')['Conductivity'])


# --- Global Community Map ---
st.subheader("🗺️ Global Groundwater Safety Map (Simulated)")
wells = [
    (36.7378, -119.7871, "Fresno, USA"),
    (31.1471, 75.3412, "Punjab, India"),
    (-1.2921, 36.8219, "Nairobi, Kenya"),
    (-23.5505, -46.6333, "São Paulo, Brazil"),
    (30.0444, 31.2357, "Cairo, Egypt"),
    (23.8103, 90.4125, "Dhaka, Bangladesh"),
    (-31.9505, 115.8605, "Perth, Australia"),
    (19.4326, -99.1332, "Mexico City, Mexico"),
    (-33.9249, 18.4241, "Cape Town, South Africa"),
    (-6.2088, 106.8456, "Jakarta, Indonesia")
]

statuses = ["Safe", "Risky", "Unsafe"]
map_data = pd.DataFrame({
    "lat": [lat for lat, lon, place in wells],
    "lon": [lon for lat, lon, place in wells],
    "place": [place for lat, lon, place in wells],
    "status": [random.choice(statuses) for _ in wells],
    "nitrate": [random.randint(2,15) for _ in wells],
    "pH": [round(random.uniform(6.5,8.5),1) for _ in wells],
    "conductivity": [random.randint(300,1200) for _ in wells]
})

# Map
st.map(map_data[["lat","lon"]])

# Show table
st.subheader("📋 Well Details")
st.dataframe(map_data[["place","status","nitrate","pH","conductivity"]])

# --- Sidebar summary ---
st.sidebar.header("🌐 Global Summary")
st.sidebar.metric("Safe Wells", len(map_data[map_data['status']=="Safe"]))
st.sidebar.metric("Risky Wells", len(map_data[map_data['status']=="Risky"]))
st.sidebar.metric("Unsafe Wells", len(map_data[map_data['status']=="Unsafe"]))
st.sidebar.metric("Average Nitrate", round(map_data['nitrate'].mean(),1))
st.sidebar.metric("Average Conductivity", round(map_data['conductivity'].mean(),1))
st.sidebar.metric("Average pH", round(map_data['pH'].mean(),1))


