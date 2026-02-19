import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_folium import folium_static
import folium

# --- CONFIGURATION ---
st.set_page_config(page_title="CV Interactif | Fatou Gaye", page_icon="🌍", layout="wide")

# CSS pour un look "Premium Dark/Light"
st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    .stProgress > div > div > div > div { background-color: #2e7d32; }
    .contact-box {
        padding: 20px;
        border-radius: 10px;
        background-color: #ffffff;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        border-left: 5px solid #2e7d32;
    }
    </style>
    """, unsafe_allow_html=True)

# --- BARRE LATÉRALE ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/684/684908.png", width=100) # Icône Géomatique
    st.title("📍 Fatou Gaye")
    st.info("🎓 Étudiante en Géomatique")
    
    st.markdown("### 📞 Contact")
    st.markdown(f"""
    <div class="contact-box">
    📧 <b>Email:</b><br>Papathiam204@gmail.com<br><br>
    📱 <b>Tel:</b><br>+221 77 986 87 24
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.subheader("🌍 Langues")
    st.write("🇫🇷 Français : **Avancé**")
    st.write("🇬🇧 Anglais : **Intermédiaire**")

# --- CORPS PRINCIPAL ---
col1, col2 = st.columns([2, 1])

with col1:
    st.title("Spécialiste en Analyse Spatiale & SIG")
    st.markdown("""
    > Ma mission : Étudier et cartographier les impacts environnementaux pour une gestion durable des ressources forestières.
    """)
    
    st.header("🧠 Mon Profil")
    st.write("""
    Je suis une étudiante en géomatique rigoureuse et organisée. Mon travail se concentre sur l'**Analyse des impacts de la coupe du bois dans la forêt de Missira (Tambacounda)**. 
    Je combine expertise technique et passion pour l'environnement afin de produire des outils d'aide à la décision précis.
    """)

with col2:
    # Petite carte interactive pour montrer ta zone d'étude
    st.write("**Zone d'étude : Forêt de Missira**")
    m = folium.Map(location=[13.5167, -13.7500], zoom_start=9) # Coordonnées approx de Missira
    folium.Marker([13.5167, -13.7500], popup="Forêt de Missira", tooltip="Zone d'Impact").add_to(m)
    folium_static(m, width=300, height=250)

st.markdown("---")

# --- COMPÉTENCES AVEC BARRES DE PROGRESSION ---
st.header("💻 Expertise Technique")
c1, c2 = st.columns(2)

with c1:
    st.write("SIG (QGIS / ArcGIS)")
    st.progress(90)
    st.write("Traitement de données Raster/Vectoriel")
    st.progress(85)
    st.write("Géoréférencement & Numérisation")
    st.progress(95)

with c2:
    st.write("Gestion de bases de données spatiales")
    st.progress(80)
    st.write("Analyse spatiale")
    st.progress(85)
    st.write("Cartographie thématique")
    st.progress(90)

st.markdown("---")

# --- PROJETS & FORMATION VIA ONGLETS ---
tab1, tab2 = st.tabs(["🛠️ Projets Académiques", "🎓 Parcours Académique"])

with tab1:
    col_p1, col_p2 = st.columns(2)
    with col_p1:
        st.subheader("Aménagement & Occupation")
        st.write("- **Projet d'aménagement du territoire**")
        st.write("- **Cartographie de l'occupation du sol**")
    with col_p2:
        st.subheader("Techniques SIG")
        st.write("- **Numérisation et Géoréférencement de cartes**")
        st.write("- **Analyse d'impact forestier (Missira)**")

with tab2:
    st.write("### 🏫 Diplômes")
    st.success("**BTS en Géomatique**")
    st.info("**Baccalauréat Littéraire**")

# Bouton de contact direct
st.markdown("---")
if st.button('📩 Me contacter pour une opportunité'):
    st.balloons()
    st.write("Merci ! Envoyez-moi un mail à : Papathiam204@gmail.com")