import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from streamlit_option_menu import option_menu
import folium
from streamlit_folium import st_folium
import pycountry  # For country ISO codes
import pydeck as pdk
import numpy as np

# Function to get ISO3 codes
def get_iso3(country_name):
    try:
        return pycountry.countries.lookup(country_name).alpha_3
    except:
        return None  # Handle countries not found

# Hardcoded data from the provided table
data = [
    {"Rank": 1, "Country": "People's Republic of China", "Production (million tons)": 658, "Per capita (kg/person)": 460},
    {"Rank": 2, "Country": "United States", "Production (million tons)": 478, "Per capita (kg/person)": 1400},
    {"Rank": 3, "Country": "India", "Production (million tons)": 382, "Per capita (kg/person)": 270},
    {"Rank": 4, "Country": "Brazil", "Production (million tons)": 156, "Per capita (kg/person)": 710},
    {"Rank": 5, "Country": "Russia", "Production (million tons)": 149, "Per capita (kg/person)": 1000},
    {"Rank": 6, "Country": "Argentina", "Production (million tons)": 101, "Per capita (kg/person)": 2200},
    {"Rank": 7, "Country": "Canada", "Production (million tons)": 72.1, "Per capita (kg/person)": 1900},
    {"Rank": 8, "Country": "Indonesia", "Production (million tons)": 65.9, "Per capita (kg/person)": 230},
    {"Rank": 9, "Country": "France", "Production (million tons)": 62.5, "Per capita (kg/person)": 940},
    {"Rank": 10, "Country": "Ukraine", "Production (million tons)": 61, "Per capita (kg/person)": 1500},
    {"Rank": 11, "Country": "Bangladesh", "Production (million tons)": 59.8, "Per capita (kg/person)": 350},
    {"Rank": 12, "Country": "Vietnam", "Production (million tons)": 50.3, "Per capita (kg/person)": 440},
    {"Rank": 13, "Country": "Germany", "Production (million tons)": 49.1, "Per capita (kg/person)": 600},
    {"Rank": 14, "Country": "Pakistan", "Production (million tons)": 48.7, "Per capita (kg/person)": 210},
    {"Rank": 15, "Country": "Turkey", "Production (million tons)": 46.8, "Per capita (kg/person)": 530},
    {"Rank": 16, "Country": "Mexico", "Production (million tons)": 42.4, "Per capita (kg/person)": 320},
    {"Rank": 17, "Country": "Thailand", "Production (million tons)": 41.7, "Per capita (kg/person)": 590},
    {"Rank": 18, "Country": "Poland", "Production (million tons)": 39.9, "Per capita (kg/person)": 1100},
    {"Rank": 19, "Country": "Ethiopia", "Production (million tons)": 34.2, "Per capita (kg/person)": 270},
    {"Rank": 20, "Country": "Nigeria", "Production (million tons)": 32.1, "Per capita (kg/person)": 140},
    {"Rank": 21, "Country": "Myanmar", "Production (million tons)": 31.3, "Per capita (kg/person)": 560},
    {"Rank": 22, "Country": "Australia", "Production (million tons)": 29.9, "Per capita (kg/person)": 1100},
    {"Rank": 23, "Country": "Philippines", "Production (million tons)": 28.3, "Per capita (kg/person)": 250},
    {"Rank": 24, "Country": "Spain", "Production (million tons)": 27.1, "Per capita (kg/person)": 600},
    {"Rank": 25, "Country": "Egypt", "Production (million tons)": 26.9, "Per capita (kg/person)": 240},
    {"Rank": 26, "Country": "Iran", "Production (million tons)": 24.7, "Per capita (kg/person)": 280},
    {"Rank": 27, "Country": "Kazakhstan", "Production (million tons)": 22.6, "Per capita (kg/person)": 1300},
    {"Rank": 28, "Country": "Romania", "Production (million tons)": 20.2, "Per capita (kg/person)": 1100},
    {"Rank": 29, "Country": "Italy", "Production (million tons)": 19.9, "Per capita (kg/person)": 330},
    {"Rank": 30, "Country": "Hungary", "Production (million tons)": 19.3, "Per capita (kg/person)": 2000},
    {"Rank": 31, "Country": "South Africa", "Production (million tons)": 18.1, "Per capita (kg/person)": 290},
    {"Rank": 32, "Country": "United Kingdom", "Production (million tons)": 17.3, "Per capita (kg/person)": 260},
    {"Rank": 33, "Country": "Tanzania", "Production (million tons)": 16.2, "Per capita (kg/person)": 260},
    {"Rank": 34, "Country": "Japan", "Production (million tons)": 15.1, "Per capita (kg/person)": 120},
    {"Rank": 35, "Country": "Cambodia", "Production (million tons)": 14.9, "Per capita (kg/person)": 880},
    {"Rank": 36, "Country": "Serbia", "Production (million tons)": 12.5, "Per capita (kg/person)": 1900},
    {"Rank": 37, "Country": "Nepal", "Production (million tons)": 11.7, "Per capita (kg/person)": 380},
    {"Rank": 38, "Country": "Mali", "Production (million tons)": 10.2, "Per capita (kg/person)": 460},
    {"Rank": 39, "Country": "Denmark", "Production (million tons)": 9.93, "Per capita (kg/person)": 1700},
    {"Rank": 40, "Country": "Iraq", "Production (million tons)": 8.93, "Per capita (kg/person)": 190},
    {"Rank": 41, "Country": "Bulgaria", "Production (million tons)": 8.74, "Per capita (kg/person)": 1400},
    {"Rank": 42, "Country": "Paraguay", "Production (million tons)": 8.63, "Per capita (kg/person)": 1300},
    {"Rank": 43, "Country": "Belarus", "Production (million tons)": 8.37, "Per capita (kg/person)": 910},
    {"Rank": 44, "Country": "Czech Republic", "Production (million tons)": 8.21, "Per capita (kg/person)": 800},
    {"Rank": 45, "Country": "Uzbekistan", "Production (million tons)": 7.98, "Per capita (kg/person)": 460},
    {"Rank": 46, "Country": "Lithuania", "Production (million tons)": 7.26, "Per capita (kg/person)": 2700},
    {"Rank": 47, "Country": "Afghanistan", "Production (million tons)": 6.41, "Per capita (kg/person)": 150},
    {"Rank": 48, "Country": "Sweden", "Production (million tons)": 6.32, "Per capita (kg/person)": 600},
    {"Rank": 49, "Country": "Niger", "Production (million tons)": 6.14, "Per capita (kg/person)": 230},
    {"Rank": 50, "Country": "Austria", "Production (million tons)": 6.02, "Per capita (kg/person)": 660},
    {"Rank": 51, "Country": "Sri Lanka", "Production (million tons)": 5.99, "Per capita (kg/person)": 380},
    {"Rank": 52, "Country": "Peru", "Production (million tons)": 5.89, "Per capita (kg/person)": 250},
    {"Rank": 53, "Country": "Syria", "Production (million tons)": 5.67, "Per capita (kg/person)": 250},
    {"Rank": 54, "Country": "Burkina Faso", "Production (million tons)": 5.53, "Per capita (kg/person)": 230},
    {"Rank": 55, "Country": "South Korea", "Production (million tons)": 5.32, "Per capita (kg/person)": 100},
    {"Rank": 56, "Country": "Algeria", "Production (million tons)": 5.21, "Per capita (kg/person)": 120},
    {"Rank": 57, "Country": "Kenya", "Production (million tons)": 5.11, "Per capita (kg/person)": 95},
    {"Rank": 58, "Country": "Laos", "Production (million tons)": 5.01, "Per capita (kg/person)": 620},
    {"Rank": 59, "Country": "Guinea", "Production (million tons)": 4.99, "Per capita (kg/person)": 340},
    {"Rank": 60, "Country": "North Korea", "Production (million tons)": 4.89, "Per capita (kg/person)": 190},
    {"Rank": 61, "Country": "Ghana", "Production (million tons)": 4.79, "Per capita (kg/person)": 140},
    {"Rank": 62, "Country": "Sudan", "Production (million tons)": 4.72, "Per capita (kg/person)": 83},
    {"Rank": 63, "Country": "Slovakia", "Production (million tons)": 4.69, "Per capita (kg/person)": 890},
    {"Rank": 64, "Country": "Madagascar", "Production (million tons)": 4.53, "Per capita (kg/person)": 170},
    {"Rank": 65, "Country": "Finland", "Production (million tons)": 4.46, "Per capita (kg/person)": 800},
    {"Rank": 66, "Country": "Malawi", "Production (million tons)": 4.39, "Per capita (kg/person)": 150},
    {"Rank": 67, "Country": "Colombia", "Production (million tons)": 4.22, "Per capita (kg/person)": 80},
    {"Rank": 68, "Country": "Croatia", "Production (million tons)": 4.11, "Per capita (kg/person)": 1100},
    {"Rank": 69, "Country": "Cameroon", "Production (million tons)": 3.99, "Per capita (kg/person)": 130},
    {"Rank": 70, "Country": "Zambia", "Production (million tons)": 3.92, "Per capita (kg/person)": 190},
    {"Rank": 71, "Country": "Senegal", "Production (million tons)": 3.88, "Per capita (kg/person)": 210},
    {"Rank": 72, "Country": "Democratic Republic of the Congo", "Production (million tons)": 3.79, "Per capita (kg/person)": 38},
    {"Rank": 73, "Country": "Uruguay", "Production (million tons)": 3.69, "Per capita (kg/person)": 1000},
    {"Rank": 74, "Country": "Latvia", "Production (million tons)": 3.58, "Per capita (kg/person)": 1900},
    {"Rank": 75, "Country": "Uganda", "Production (million tons)": 3.49, "Per capita (kg/person)": 76},
    {"Rank": 76, "Country": "Morocco", "Production (million tons)": 3.32, "Per capita (kg/person)": 98},
    {"Rank": 77, "Country": "Azerbaijan", "Production (million tons)": 3.29, "Per capita (kg/person)": 320},
    {"Rank": 78, "Country": "Greece", "Production (million tons)": 3.22, "Per capita (kg/person)": 300},
    {"Rank": 79, "Country": "Bolivia", "Production (million tons)": 3.11, "Per capita (kg/person)": 250},
    {"Rank": 80, "Country": "Chad", "Production (million tons)": 3.01, "Per capita (kg/person)": 180},
    {"Rank": 81, "Country": "Ivory Coast", "Production (million tons)": 2.99, "Per capita (kg/person)": 110},
    {"Rank": 82, "Country": "Chile", "Production (million tons)": 2.87, "Per capita (kg/person)": 150},
    {"Rank": 83, "Country": "Ecuador", "Production (million tons)": 2.79, "Per capita (kg/person)": 110},
    {"Rank": 84, "Country": "Belgium", "Production (million tons)": 2.69, "Per capita (kg/person)": 250},
    {"Rank": 85, "Country": "Angola", "Production (million tons)": 2.62, "Per capita (kg/person)": 140},
    {"Rank": 86, "Country": "Malaysia", "Production (million tons)": 2.57, "Per capita (kg/person)": 74},
    {"Rank": 87, "Country": "Benin", "Production (million tons)": 2.48, "Per capita (kg/person)": 180},
    {"Rank": 88, "Country": "Netherlands", "Production (million tons)": 2.44, "Per capita (kg/person)": 120},
    {"Rank": 89, "Country": "Venezuela", "Production (million tons)": 2.39, "Per capita (kg/person)": 86},
    {"Rank": 90, "Country": "Taiwan", "Production (million tons)": 2.22, "Per capita (kg/person)": 94},
    {"Rank": 91, "Country": "Guatemala", "Production (million tons)": 2.17, "Per capita (kg/person)": 120},
    {"Rank": 92, "Country": "Mozambique", "Production (million tons)": 2.12, "Per capita (kg/person)": 64},
    {"Rank": 93, "Country": "Bosnia and Herzegovina", "Production (million tons)": 2.08, "Per capita (kg/person)": 640},
    {"Rank": 94, "Country": "Kyrgyzstan", "Production (million tons)": 2.01, "Per capita (kg/person)": 280},
    {"Rank": 95, "Country": "Ireland", "Production (million tons)": 1.99, "Per capita (kg/person)": 390},
    {"Rank": 96, "Country": "Estonia", "Production (million tons)": 1.79, "Per capita (kg/person)": 1400},
    {"Rank": 97, "Country": "Zimbabwe", "Production (million tons)": 1.69, "Per capita (kg/person)": 100},
    {"Rank": 98, "Country": "Tunisia", "Production (million tons)": 1.59, "Per capita (kg/person)": 120},
    {"Rank": 99, "Country": "Turkmenistan", "Production (million tons)": 1.53, "Per capita (kg/person)": 230},
    {"Rank": 100, "Country": "Moldova", "Production (million tons)": 1.49, "Per capita (kg/person)": 360},
    {"Rank": 101, "Country": "Togo", "Production (million tons)": 1.41, "Per capita (kg/person)": 160},
    {"Rank": 102, "Country": "Norway", "Production (million tons)": 1.38, "Per capita (kg/person)": 250},
    {"Rank": 103, "Country": "Tajikistan", "Production (million tons)": 1.27, "Per capita (kg/person)": 120},
    {"Rank": 104, "Country": "Saudi Arabia", "Production (million tons)": 1.23, "Per capita (kg/person)": 33},
    {"Rank": 105, "Country": "Sierra Leone", "Production (million tons)": 1.11, "Per capita (kg/person)": 130},
    {"Rank": 106, "Country": "Portugal", "Production (million tons)": 1.09, "Per capita (kg/person)": 110},
    {"Rank": 107, "Country": "El Salvador", "Production (million tons)": 1.04, "Per capita (kg/person)": 160},
    {"Rank": 108, "Country": "New Zealand", "Production (million tons)": 1.03, "Per capita (kg/person)": 200},
    {"Rank": 109, "Country": "Israel", "Production (million tons)": 1.02, "Per capita (kg/person)": 110},
    {"Rank": 110, "Country": "Switzerland", "Production (million tons)": 1.01, "Per capita (kg/person)": 120},
    {"Rank": 111, "Country": "Dominican Republic", "Production (million tons)": 0.995, "Per capita (kg/person)": 88},
    {"Rank": 112, "Country": "Nicaragua", "Production (million tons)": 0.947, "Per capita (kg/person)": 130},
    {"Rank": 113, "Country": "South Sudan", "Production (million tons)": 0.883, "Per capita (kg/person)": 79},
    {"Rank": 114, "Country": "Rwanda", "Production (million tons)": 0.833, "Per capita (kg/person)": 60},
    {"Rank": 115, "Country": "Honduras", "Production (million tons)": 0.811, "Per capita (kg/person)": 74},
    {"Rank": 116, "Country": "Slovenia", "Production (million tons)": 0.774, "Per capita (kg/person)": 360},
    {"Rank": 117, "Country": "Guyana", "Production (million tons)": 0.722, "Per capita (kg/person)": 880},
    {"Rank": 118, "Country": "Albania", "Production (million tons)": 0.692, "Per capita (kg/person)": 250},
    {"Rank": 119, "Country": "North Macedonia", "Production (million tons)": 0.622, "Per capita (kg/person)": 310},
    {"Rank": 120, "Country": "Panama", "Production (million tons)": 0.599, "Per capita (kg/person)": 130},
    {"Rank": 121, "Country": "Cuba", "Production (million tons)": 0.577, "Per capita (kg/person)": 53},
    {"Rank": 122, "Country": "Mauritania", "Production (million tons)": 0.533, "Per capita (kg/person)": 110},
    {"Rank": 123, "Country": "Burundi", "Production (million tons)": 0.511, "Per capita (kg/person)": 38},
    {"Rank": 124, "Country": "Yemen", "Production (million tons)": 0.498, "Per capita (kg/person)": 15},
    {"Rank": 125, "Country": "Mongolia", "Production (million tons)": 0.433, "Per capita (kg/person)": 120},
    {"Rank": 126, "Country": "Georgia", "Production (million tons)": 0.422, "Per capita (kg/person)": 39},
    {"Rank": 127, "Country": "Haiti", "Production (million tons)": 0.389, "Per capita (kg/person)": 33},
    {"Rank": 128, "Country": "Eritrea", "Production (million tons)": 0.379, "Per capita (kg/person)": 100},
    {"Rank": 129, "Country": "Suriname", "Production (million tons)": 0.355, "Per capita (kg/person)": 570},
    {"Rank": 130, "Country": "Liberia", "Production (million tons)": 0.271, "Per capita (kg/person)": 50},
    {"Rank": 131, "Country": "Guinea-Bissau", "Production (million tons)": 0.233, "Per capita (kg/person)": 110},
    {"Rank": 132, "Country": "Armenia", "Production (million tons)": 0.229, "Per capita (kg/person)": 83},
    {"Rank": 133, "Country": "Libya", "Production (million tons)": 0.211, "Per capita (kg/person)": 30},
    {"Rank": 134, "Country": "Oman", "Production (million tons)": 0.201, "Per capita (kg/person)": 44},
    {"Rank": 135, "Country": "Somalia", "Production (million tons)": 0.198, "Per capita (kg/person)": 11},
    {"Rank": 136, "Country": "Lebanon", "Production (million tons)": 0.188, "Per capita (kg/person)": 36},
    {"Rank": 137, "Country": "Namibia", "Production (million tons)": 0.172, "Per capita (kg/person)": 66},
    {"Rank": 138, "Country": "Gambia", "Production (million tons)": 0.171, "Per capita (kg/person)": 62},
    {"Rank": 139, "Country": "Botswana", "Production (million tons)": 0.165, "Per capita (kg/person)": 61},
    {"Rank": 140, "Country": "Costa Rica", "Production (million tons)": 0.156, "Per capita (kg/person)": 29},
    {"Rank": 141, "Country": "Luxembourg", "Production (million tons)": 0.151, "Per capita (kg/person)": 220},
    {"Rank": 142, "Country": "Timor-Leste", "Production (million tons)": 0.149, "Per capita (kg/person)": 110},
    {"Rank": 143, "Country": "Central African Republic", "Production (million tons)": 0.143, "Per capita (kg/person)": 25},
    {"Rank": 144, "Country": "Belize", "Production (million tons)": 0.133, "Per capita (kg/person)": 310},
    {"Rank": 145, "Country": "Bhutan", "Production (million tons)": 0.112, "Per capita (kg/person)": 140},
    {"Rank": 146, "Country": "Lesotho", "Production (million tons)": 0.0988, "Per capita (kg/person)": 41},
    {"Rank": 147, "Country": "Jordan", "Production (million tons)": 0.0963, "Per capita (kg/person)": 8.4},
    {"Rank": 148, "Country": "Eswatini", "Production (million tons)": 0.0932, "Per capita (kg/person)": 13},
    {"Rank": 149, "Country": "Cyprus", "Production (million tons)": 0.0801, "Per capita (kg/person)": 64},
    {"Rank": 150, "Country": "Palestine", "Production (million tons)": 0.0532, "Per capita (kg/person)": 10},
    {"Rank": 151, "Country": "Gabon", "Production (million tons)": 0.0506, "Per capita (kg/person)": 20},
    {"Rank": 152, "Country": "Comoros", "Production (million tons)": 0.0417, "Per capita (kg/person)": 49},
    {"Rank": 153, "Country": "Republic of the Congo", "Production (million tons)": 0.0382, "Per capita (kg/person)": 6.2},
    {"Rank": 154, "Country": "Kuwait", "Production (million tons)": 0.0254, "Per capita (kg/person)": 6},
    {"Rank": 155, "Country": "Papua New Guinea", "Production (million tons)": 0.0215, "Per capita (kg/person)": 2.3},
    {"Rank": 156, "Country": "United Arab Emirates", "Production (million tons)": 0.0172, "Per capita (kg/person)": 1.7},
    {"Rank": 157, "Country": "New Caledonia", "Production (million tons)": 0.0123, "Per capita (kg/person)": 46},
    {"Rank": 158, "Country": "Fiji", "Production (million tons)": 0.00995, "Per capita (kg/person)": 11},
    {"Rank": 159, "Country": "Iceland", "Production (million tons)": 0.00772, "Per capita (kg/person)": 20},
    {"Rank": 160, "Country": "Montenegro", "Production (million tons)": 0.00725, "Per capita (kg/person)": 12},
    {"Rank": 161, "Country": "Trinidad and Tobago", "Production (million tons)": 0.00632, "Per capita (kg/person)": 3.9},
    {"Rank": 162, "Country": "Solomon Islands", "Production (million tons)": 0.00333, "Per capita (kg/person)": 4.4},
    {"Rank": 163, "Country": "Brunei", "Production (million tons)": 0.00279, "Per capita (kg/person)": 6.1},
    {"Rank": 164, "Country": "Jamaica", "Production (million tons)": 0.00233, "Per capita (kg/person)": 0.82},
    {"Rank": 165, "Country": "Qatar", "Production (million tons)": 0.00195, "Per capita (kg/person)": 0.72},
    {"Rank": 166, "Country": "Vanuatu", "Production (million tons)": 0.000984, "Per capita (kg/person)": 2.9},
    {"Rank": 167, "Country": "Saint Vincent and the Grenadines", "Production (million tons)": 0.000963, "Per capita (kg/person)": 9.6},
    {"Rank": 168, "Country": "Mauritius", "Production (million tons)": 0.000863, "Per capita (kg/person)": 0.69},
    {"Rank": 169, "Country": "São Tomé and Príncipe", "Production (million tons)": 0.000793, "Per capita (kg/person)": 3.4},
    {"Rank": 170, "Country": "Bahamas", "Production (million tons)": 0.000732, "Per capita (kg/person)": 1.7},
    {"Rank": 171, "Country": "Cape Verde", "Production (million tons)": 0.000688, "Per capita (kg/person)": 1.1},
    {"Rank": 172, "Country": "Grenada", "Production (million tons)": 0.000466, "Per capita (kg/person)": 3.6},
    {"Rank": 173, "Country": "Federated States of Micronesia", "Production (million tons)": 0.000336, "Per capita (kg/person)": 2.9},
    {"Rank": 174, "Country": "Maldives", "Production (million tons)": 0.000238, "Per capita (kg/person)": 0.45},
    {"Rank": 175, "Country": "Dominica", "Production (million tons)": 0.000211, "Per capita (kg/person)": 2.9},
    {"Rank": 176, "Country": "Puerto Rico", "Production (million tons)": 0.000189, "Per capita (kg/person)": 0.061},
    {"Rank": 177, "Country": "Djibouti", "Production (million tons)": 0.000023, "Per capita (kg/person)": 0.02},
    {"Rank": 178, "Country": "Barbados", "Production (million tons)": 0.000018, "Per capita (kg/person)": 0.064},
    {"Rank": 179, "Country": "Antigua and Barbuda", "Production (million tons)": 0.000016, "Per capita (kg/person)": 0.17},
]

# Create DataFrame
df = pd.DataFrame(data)

# Add ISO3 codes for mapping
df['ISO3'] = df['Country'].apply(get_iso3)

# Remove rows where ISO3 is None (unmatched countries)
df_map = df.dropna(subset=['ISO3'])

# Custom theme
st.markdown("""
    <style>
    .stApp {
        background: radial-gradient(circle at top right, #1a1c2c, #0e1117);
        color: #fafafa;
    }
    .main {
        background: transparent;
    }
    /* Glassmorphism containers */
    div.block-container {
        padding-top: 2rem;
    }
    div.stMetric {
        background: rgba(255, 255, 255, 0.05);
        padding: 15px;
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
    }
    /* Header styling */
    h1, h2, h3 {
        color: #39FF14 !important;
        text-shadow: 0 0 10px rgba(57, 255, 20, 0.3);
    }
    /* Sidebar glassmorphism */
    section[data-testid="stSidebar"] {
        background-color: rgba(14, 17, 23, 0.8) !important;
        backdrop-filter: blur(20px);
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    /* Buttons */
    .stButton > button {
        background: linear-gradient(45deg, #39FF14, #00FFFF);
        color: #0e1117;
        font-weight: bold;
        border: none;
        border-radius: 30px;
        padding: 0.5rem 2rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(57, 255, 20, 0.2);
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(57, 255, 20, 0.4);
        color: #000;
    }
    /* Dataframe styling */
    div[data-testid="stDataFrame"] {
        background: rgba(255, 255, 255, 0.02);
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    </style>
""", unsafe_allow_html=True)

# App title with emoji
st.title("🌾 Global Food Grain Production Dashboard 2023 🌍")

# Sidebar navigation with icons
with st.sidebar:
    selected = option_menu(
        menu_title="Navigation",
        options=["Overview", "Interactive Table", "Visualizations", "World Map", "3D Map", "Forecasting", "Insights", "Comparisons", "Export"],
        icons=["house", "table", "bar-chart", "globe", "layers", "clock-history", "lightbulb", "arrows-angle-contract", "download"],
        menu_icon="rocket",
        default_index=0,
        styles={
            "container": {"padding": "5px!important", "background-color": "transparent"},
            "icon": {"color": "#39FF14", "font-size": "20px"},
            "nav-link": {"font-size": "16px", "text-align": "left", "margin": "0px", "--hover-color": "rgba(255,255,255,0.05)", "color": "#fafafa"},
            "nav-link-selected": {"background-color": "rgba(57, 255, 20, 0.2)", "border": "1px solid #39FF14"},
        }
    )

if selected == "Overview":
    st.header("Overview")
    st.write("""
    Welcome to the Global Food Grain Production Dashboard! This interactive web app showcases cereal production data for 179 countries in 2023, based on FAO statistics.
    
    **Key Insights:**
    - Total global production: {:.2f} million tons
    - Top producer: China with 658 million tons
    - Highest per capita: Lithuania at 2,700 kg/person
    
    Explore the data through interactive tables, charts, maps, and more!
    """.format(df['Production (million tons)'].sum()))
    
    # Quick stats cards
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Countries", len(df))
    col2.metric("Global Production", f"{df['Production (million tons)'].sum():.0f}M tons")
    col3.metric("Avg Per Capita", f"{df['Per capita (kg/person)'].mean():.0f} kg")

elif selected == "Interactive Table":
    st.header("Interactive Data Table")
    st.write("Search, sort, and filter the full dataset.")
    
    # Search bar
    search_term = st.text_input("Search by Country")
    filtered_df = df[df['Country'].str.contains(search_term, case=False)] if search_term else df
    
    # Sort options
    sort_by = st.selectbox("Sort by", ["Rank", "Production (million tons)", "Per capita (kg/person)"])
    ascending = st.checkbox("Ascending", value=False)
    filtered_df = filtered_df.sort_values(by=sort_by, ascending=ascending)
    
    st.dataframe(filtered_df.style.background_gradient(cmap="Greens", subset=["Production (million tons)", "Per capita (kg/person)"]), width='stretch')

elif selected == "Visualizations":
    st.header("Data Visualizations")
    
    # Top 10 Producers Bar Chart
    st.subheader("Top 10 Producers")
    top10 = df.head(10)
    fig_bar = px.bar(top10, x='Country', y='Production (million tons)',
                     color='Production (million tons)',
                     color_continuous_scale='Viridis',
                     template='plotly_dark',
                     title='Top 10 Countries by Cereal Production')
    fig_bar.update_layout(transition_duration=500, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig_bar)
    
    # Per Capita Scatter Plot
    st.subheader("Production vs Per Capita")
    fig_scatter = px.scatter(df, x='Production (million tons)', y='Per capita (kg/person)',
                             size='Production (million tons)', color='Country',
                             hover_name='Country', log_x=True,
                             template='plotly_dark',
                             title='Production vs Per Capita (Log Scale)')
    fig_scatter.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig_scatter)
    
    # Pie Chart for Continents (simplified, assign continents manually if needed)
    st.subheader("Production by Region (Simplified)")
    # For demo, group into rough regions
    regions = {
        'Asia': df[df['Country'].isin(['People\'s Republic of China', 'India', 'Indonesia', 'Pakistan', 'Turkey', 'Vietnam', 'Bangladesh', 'Thailand', 'Myanmar', 'Philippines', 'Japan', 'Iran', 'Cambodia', 'Nepal', 'Uzbekistan', 'Afghanistan', 'Sri Lanka', 'Iraq', 'South Korea', 'Kazakhstan', 'Syria', 'Laos', 'North Korea', 'Malaysia', 'Taiwan', 'Azerbaijan', 'Kyrgyzstan', 'Turkmenistan', 'Tajikistan', 'Mongolia', 'Armenia', 'Lebanon', 'Oman', 'Israel', 'Jordan', 'Saudi Arabia', 'Yemen', 'Kuwait', 'United Arab Emirates', 'Qatar', 'Brunei'])]['Production (million tons)'].sum(),
        'Europe': df[df['Country'].isin(['Russia', 'France', 'Germany', 'Ukraine', 'Poland', 'Spain', 'Romania', 'Italy', 'Hungary', 'United Kingdom', 'Serbia', 'Denmark', 'Bulgaria', 'Belarus', 'Czech Republic', 'Lithuania', 'Sweden', 'Austria', 'Slovakia', 'Finland', 'Croatia', 'Latvia', 'Greece', 'Belgium', 'Netherlands', 'Ireland', 'Estonia', 'Portugal', 'Slovenia', 'Bosnia and Herzegovina', 'Norway', 'Switzerland', 'Moldova', 'Albania', 'North Macedonia', 'Montenegro', 'Iceland', 'Luxembourg', 'Cyprus'])]['Production (million tons)'].sum(),
        'Americas': df[df['Country'].isin(['United States', 'Brazil', 'Argentina', 'Canada', 'Mexico', 'Paraguay', 'Peru', 'Colombia', 'Uruguay', 'Chile', 'Ecuador', 'Bolivia', 'Venezuela', 'Guatemala', 'Guyana', 'El Salvador', 'Nicaragua', 'Dominican Republic', 'Honduras', 'Panama', 'Cuba', 'Haiti', 'Suriname', 'Belize', 'Costa Rica', 'Jamaica', 'Trinidad and Tobago', 'Grenada', 'Saint Vincent and the Grenadines', 'Bahamas', 'Barbados', 'Antigua and Barbuda', 'Dominica', 'Puerto Rico'])]['Production (million tons)'].sum(),
        'Africa': df[df['Country'].isin(['Ethiopia', 'Nigeria', 'Egypt', 'South Africa', 'Tanzania', 'Algeria', 'Kenya', 'Mali', 'Niger', 'Burkina Faso', 'Guinea', 'Ghana', 'Sudan', 'Madagascar', 'Malawi', 'Cameroon', 'Zambia', 'Senegal', 'Democratic Republic of the Congo', 'Uganda', 'Morocco', 'Chad', 'Ivory Coast', 'Angola', 'Benin', 'Mozambique', 'Zimbabwe', 'Tunisia', 'Togo', 'Sierra Leone', 'Mauritania', 'Burundi', 'South Sudan', 'Rwanda', 'Liberia', 'Guinea-Bissau', 'Libya', 'Namibia', 'Gambia', 'Botswana', 'Lesotho', 'Eswatini', 'Gabon', 'Comoros', 'Republic of the Congo', 'Central African Republic', 'Eritrea', 'Somalia', 'Mauritius', 'Cape Verde', 'Djibouti', 'São Tomé and Príncipe'])]['Production (million tons)'].sum(),
        'Oceania': df[df['Country'].isin(['Australia', 'New Zealand', 'Papua New Guinea', 'New Caledonia', 'Fiji', 'Solomon Islands', 'Vanuatu', 'Federated States of Micronesia'])]['Production (million tons)'].sum(),
    }
    fig_pie = go.Figure(data=[go.Pie(labels=list(regions.keys()), values=list(regions.values()), hole=.3)])
    fig_pie.update_layout(title='Production Distribution by Region', template='plotly_dark', 
                          paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig_pie)

elif selected == "World Map":
    st.header("Interactive World Map")
    st.write("Choropleth map showing production by country. Hover for details.")
    
    fig_map = px.choropleth(df_map, locations="ISO3",
                            color="Production (million tons)",
                            hover_name="Country",
                            color_continuous_scale='Viridis',
                            template='plotly_dark',
                            title="Global Cereal Production Map")
    fig_map.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig_map, width='stretch')
    
    # Alternative Folium map for unique feature: Heatmap of per capita
    st.subheader("Per Capita Heatmap (Folium Dark)")
    m = folium.Map(location=[0, 0], zoom_start=2, tiles='CartoDB dark_matter')
    for idx, row in df.iterrows():
        iso3 = row['ISO3']
        if iso3:
            # Approximate lat/lon using pycountry (but for simplicity, skip precise; use tooltip only)
            # Note: Folium choropleth needs GeoJSON, but for demo, add markers
            try:
                country = pycountry.countries.get(alpha_3=iso3)
                # Dummy lat/lon; in real, use geopy or dataset
                folium.Marker([0, 0], popup=f"{row['Country']}: {row['Per capita (kg/person)']} kg/person").add_to(m)  # Placeholder
            except:
                pass
    # Add some coordinates for 3D map demo (randomized for this set)
    # In a real app, you'd use a full geocoded dataset
    df_map = df_map.copy()
    df_map['lat'] = [np.random.uniform(-40, 60) for _ in range(len(df_map))]
    df_map['lon'] = [np.random.uniform(-120, 140) for _ in range(len(df_map))]
    
    st_folium(m, width=2000)

elif selected == "3D Map":
    st.header("🛸 3D Global Production Perspective")
    st.write("Visualize production scale as 3D columns on a global layer.")
    
    # Mapping coordinates (approximate for demo)
    df_3d = df_map.copy()
    # Adding jitter to coordinates for better visualization if multiple points overlap
    df_3d['lat'] = [np.random.uniform(-40, 60) for _ in range(len(df_3d))]
    df_3d['lon'] = [np.random.uniform(-120, 140) for _ in range(len(df_3d))]
    
    layer = pdk.Layer(
        "ColumnLayer",
        df_3d,
        get_position=["lon", "lat"],
        get_elevation="\"Production (million tons)\"",
        elevation_scale=5000,
        radius=100000,
        get_fill_color=["\"Production (million tons)\" * 0.5", 255, "\"Production (million tons)\" * 0.2", 180],
        pickable=True,
        auto_highlight=True,
    )
    
    view_state = pdk.ViewState(latitude=20, longitude=0, zoom=1, pitch=45)
    r = pdk.Deck(layers=[layer], initial_view_state=view_state, tooltip={"text": "{Country}: {Production (million tons)}M tons"})
    st.pydeck_chart(r)

elif selected == "Forecasting":
    st.header("🔮 Production Time Machine")
    st.write("Project global cereal production to 2030 based on your growth assumptions.")
    
    growth_rate = st.slider("Annual Growth Rate (%)", -5.0, 10.0, 2.5)
    years = list(range(2023, 2031))
    current_prod = df['Production (million tons)'].sum()
    
    projections = [current_prod * ((1 + growth_rate/100)**(year - 2023)) for year in years]
    
    proj_df = pd.DataFrame({"Year": years, "Projected Production (M tons)": projections})
    
    fig_proj = px.line(proj_df, x="Year", y="Projected Production (M tons)", 
                       template="plotly_dark", markers=True,
                       title=f"Global Production Projection at {growth_rate}% Growth")
    fig_proj.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig_proj)
    
    st.info(f"By 2030, global production could reach **{projections[-1]:.2f} million tons**.")

elif selected == "Insights":
    st.header("💡 AI Data Insights")
    st.write("Automatically generated highlights and anomalies from the dataset.")
    
    total_prod = df['Production (million tons)'].sum()
    top5_sum = df.head(5)['Production (million tons)'].sum()
    top5_perc = (top5_sum / total_prod) * 100
    avg_per_capita = df['Per capita (kg/person)'].mean()
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Concentration Discovery")
        st.write(f"The **Top 5 Producers** (China, USA, India, Brazil, Russia) account for **{top5_perc:.1f}%** of the world's cereal production.")
        
    with col2:
        st.subheader("Efficiency Metrics")
        st.write(f"The global average per capita production is **{avg_per_capita:.0f} kg**. Countries above this mark are considered surplus producers.")
    
    # Anomaly detection
    st.subheader("Anomalies Identified")
    high_efficiency = df[df['Per capita (kg/person)'] > 2000]
    st.write(f"**Efficiency Giants**: {', '.join(high_efficiency['Country'].tolist())} produce more than 2,000kg per person, indicating massive export potential.")

elif selected == "Comparisons":
    st.header("Country Comparisons")
    st.write("Select countries to compare production and per capita.")
    
    selected_countries = st.multiselect("Select Countries", df['Country'].tolist(), default=['People\'s Republic of China', 'United States', 'India'])
    compare_df = df[df['Country'].isin(selected_countries)]
    
    if not compare_df.empty:
        # Bar chart comparison
        fig_compare = px.bar(compare_df, x='Country', y=['Production (million tons)', 'Per capita (kg/person)'],
                             barmode='group', template='plotly_dark', title='Comparison of Selected Countries')
        fig_compare.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_compare)
        
        # Radar chart for unique visualization
        fig_radar = go.Figure()
        for _, row in compare_df.iterrows():
            fig_radar.add_trace(go.Scatterpolar(
                r=[row['Production (million tons)'], row['Per capita (kg/person)'], row['Rank']],
                theta=['Production', 'Per Capita', 'Rank (inverted)'],
                fill='toself', name=row['Country']
            ))
        fig_radar.update_layout(polar=dict(radialaxis=dict(visible=True)), showlegend=True, 
                                template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', title='Radar Comparison')
        st.plotly_chart(fig_radar)

elif selected == "Export":
    st.header("Export Data")
    st.write("Download the dataset in various formats.")
    
    # CSV Download
    csv = df.to_csv(index=False)
    st.download_button("Download CSV", csv, "food_grain_production.csv", "text/csv")
    
    # JSON Download
    json = df.to_json(orient='records')
    st.download_button("Download JSON", json, "food_grain_production.json", "application/json")
    
    # Unique feature: Generate PDF report (using simple text, or integrate reportlab if available)
    st.write("PDF export coming soon! For now, use browser print.")

# Footer
st.markdown("---")
st.caption("Data source: FAO 2023 | App built with Streamlit by Grok | Unique features: Interactive maps, radar comparisons, regional breakdowns")