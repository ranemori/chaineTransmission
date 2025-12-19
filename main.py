import streamlit as st
from streamlit_option_menu import option_menu
import soundfile as sf
import matplotlib.pyplot as plt
import numpy as np
from audio_trans import transmit_audio
import os
import scipy.signal as signal
from PIL import Image

st.set_page_config(page_title="R&I",
    page_icon="design.png", 
    layout="wide")
st.markdown("""
    <style>
    .main {
        max-width: 95%;
        padding-left: 5rem;
        padding-right: 5rem;
    }
    </style>
    """, unsafe_allow_html=True)

if os.path.exists("design.png"):
    image = Image.open("design.png")
    col1, col2, col3 = st.columns([1, 3, 1])
    with col1:
        st.markdown('<div class="design">', unsafe_allow_html=True)
        st.image(image, width=350)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <h2 style=' color: violet; margin-left: 80px; font-size: 50px; margin-top: 0px; margin-bottom: 80px; font-family: Arial, sans-serif'>
              <strong>Simulation Transmission Audio Numérique</strong>
            </h2>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="design">', unsafe_allow_html=True)
        st.image(image, width=350)
        st.markdown('</div>', unsafe_allow_html=True)
else:
    st.markdown("""
        <h2 style=' color: violet; text-align: center; font-size: 50px; margin-top: 0px; margin-bottom: 80px; font-family: Arial, sans-serif'>
          <strong>Simulation Transmission Audio Numérique</strong>
        </h2>
    """, unsafe_allow_html=True)

st.markdown("<hr style='border-top: 1px solid #bbb; margin-top:20px;'>", unsafe_allow_html=True)

st.markdown("""
    <style>
        .st-emotion-cache-b95f0i {
            margin-top: -40px;
        }
        .design{
            margin-left: 40px;
        }
        .st-emotion-cache-z51zy0 {
            width: 276px;
            display: flex;
            flex: 1 1 0%;
            flex-direction: column;
            gap: 1rem;
        }
        .st-emotion-cache-12fmjuu {
            margin-top: -100px;
        }
        .st-emotion-cache-1p71mm7{
            margin-top: -20px;
            width: 180px;
            margin-bottom: 20px;
            margin-left: 50px;
            border-radius: 50px;
            border-color: violet;
            
        }
        .st-emotion-cache-10u0ki3{
            margin-top: -20px;
            width: 180px;
            margin-bottom: 20px;
            margin-left: 50px;
            border-radius: 50px;
            border-color: violet;
        }

        :host canvas{
            margin-top: -20px;
        }
        .st-emotion-cache-1pbsqtx{
           width: 2.25rem;
           height:200px
        }

        element.style {
            font-size: 22px;
        }
        .menu-title[data-v-5af006b8] {
            font-size: 25px;
        }

        .st-emotion-cache-16tyu1 h2 {
            margin-top: -15px;
        }
        .st-emotion-cache-br351g{
            font-size: 25px;
        }

        .st-emotion-cache-16tyu1 h3 {
            margin-top: -70px;
            margin-bottom: 10px;
        }
        .st-emotion-cache-10c9vv9 {
            font-size: 30px;
        }

        .st-af {
            font-size: 25px;
        }
        .st-emotion-cache-129gw94{
            width: 100% !important;
            height: 3.25rem !important;
            border-radius: 10px;
            background-color: #f0f2f6;
            border: 2px solid #3498db;
        }
        
        .st-emotion-cache-ocsh0s {
            color: violet;
        }

        .st-emotion-cache-1rpn56r{
            color: violet;
            margin-left: 20px;
        }
        .st-emotion-cache-9ycgxx{
            margin-left: 20px;
            color: black;
        }
        .st-emotion-cache-6rlrad {
            color: blue;
            width: 200px;
            height:60px;
            
        }
        .st-emotion-cache-1s2v671 {
            color: blue;
            
        }
        .st-emotion-cache-cql3pb {
        color: #000;
            font-size: 1.18rem;
            margin-top: -20px;
        }
        .st-emotion-cache-170ctm9{
            background-image: radial-gradient(#000 50%, #fff 50%);
            margin-top: -30px;
        }
        html{
            font-size: 20px;
        }
        button:not(:disabled), [role="button"]:not(:disabled) {
            cursor: pointer;
            font-size: 25px;
        }
        .st-emotion-cache-w5y5y9 > button {
            color: violet;
        }
        .st-emotion-cache-c6r4ts{
            margin-top: -30px;
        }
        div.stSelectbox {
            font-size: 18px !important;
            padding: 10px 15px !important;
            border-radius: 10px !important;
            border: 2px solid #3498db !important;
            background-color: #f0f2f6 !important;
            color: #3498db !important;
            margin-top : 15px;
        }
        div.stAudioInput {
            width: 100% !important;
            height: 6.25rem !important;
            border-radius: 10px;
            background-color: #f0f2f6;
            border: 2px solid #3498db;
        }
        div.stFileUploader {
            margin-top : 15px;
            width: 100% !important;
            height: 8.25rem !important;
            border-radius: 10px;
            background-color: #f0f2f6;
            border: 2px solid #3498db;
        }
        div.stButton {
            margin-top: 20px; 
            display: flex;
            justify-content: center;
        }
        div.stButton > button:first-child {
            outline: none;
            cursor: pointer;
            border: none;
            padding: 2.5rem 4rem;
            margin: 0;
            font-family: inherit;
            font-size: 30px !important;
            position: relative;
            display: inline-block;
            letter-spacing: 0.05rem;
            font-weight: 700;
            border-radius: 500px;
            overflow: hidden;
            background: blue;
            color: ghostwhite;
            z-index: 1;
            transition: color 0.4s;
        }
        div.stButton > button > span {
            font-size: 30px !important;  
        }
        div.stButton > button:first-child::before,
        div.stButton > button:first-child::after {
            content: "";
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: 0;
        }

        div.stButton > button:first-child::before {
            background: violet;
            width: 120%;
            left: -10%;
            transform: skew(30deg);
            transition: transform 0.4s cubic-bezier(0.3, 1, 0.8, 1);
        }

        div.stButton > button:first-child:hover::before {
            transform: translate3d(100%, 0, 0);
        }

        div.stButton > button:first-child > * {
            position: relative;
            z-index: 2;
            transition: color 0.4s;
        }

        div.stButton > button:first-child:hover > * {
            color: black;
        }
 
        .sidebar .css-1kyxreq {
            display: flex;
            justify-content: center;
            align-items: center;
            margin-bottom: 20px;
        }
        
        div.sidebar img {
            max-width: 80%;
            margin: 0 auto;
            display: block;
        }
    </style>
""", unsafe_allow_html=True)

for key in ['transmission_done', 'original_audio', 'received_audio', 'samplerate',
            'bits', 'noisy_bits', 'filtre_tx', 'modulation', 'noise_snr', 'demodulation',
            'filtre_rx', 'input_file']:
    if key not in st.session_state:
        st.session_state[key] = {
            'transmission_done': False,
            'original_audio': None,
            'received_audio': None,
            'samplerate': None,
            'bits': None,
            'noisy_bits': None,
            'filtre_tx': "Aucun",
            'modulation': "Aucune",
            'noise_snr': 20,
            'demodulation': "Aucune",
            'filtre_rx': "Aucun",
            'input_file': None
        }[key]


if 'transmission_done' not in st.session_state:
    st.session_state.transmission_done = False
if 'original_audio' not in st.session_state:
    st.session_state.original_audio = None
if 'received_audio' not in st.session_state:
    st.session_state.received_audio = None
if 'samplerate' not in st.session_state:
    st.session_state.samplerate = None
if 'bits' not in st.session_state:
    st.session_state.bits = None
if 'noisy_bits' not in st.session_state:
    st.session_state.noisy_bits = None
if 'filtre_tx' not in st.session_state:
    st.session_state.filtre_tx = "Aucun"
if 'modulation' not in st.session_state:
    st.session_state.modulation = "Aucune"
if 'noise_snr' not in st.session_state:
    st.session_state.noise_snr = 20
if 'demodulation' not in st.session_state:
    st.session_state.demodulation = "Aucune"
if 'filtre_rx' not in st.session_state:
    st.session_state.filtre_rx = "Aucun"
if 'input_file' not in st.session_state:
    st.session_state.input_file = None

with st.sidebar:
    if os.path.exists("logo.jfif"):
        st.image("logo.jfif")
    
    selected = option_menu(
        menu_title="Menu Principal",
        options=["Send", "Noise", "Receive", "Visualisation"],
        icons=["mic", "volume-up", "download", "bar-chart"],
        menu_icon="cast",
        default_index=0,
        styles={
            "menu_title":{"font-size": "30px","padding": "20px 10px",},
            "container": {"padding": "5!important", "background-color": "#f0f2f6"},
            "icon": {"color": "violet", "font-size": "40px"},
            "nav-link": {
                "font-size": "25px",
                "text-align": "left",
                "padding": "20px 10px",
                "margin": "40px 0",
                "margin-top":"40px",
                "--hover-color": "#eee",
            },
            "nav-link-selected": {"background-color": "blue", "color": "white"},
        }
    )

if selected == "Send":
    st.markdown("<h3 style='color: #3498db; font-size: 40px;'>Enregistrement ou Téléchargement d'un fichier audio</h3>", unsafe_allow_html=True)

    audio_value = st.audio_input("")
    if audio_value:
        st.audio(audio_value)
        with open("recorded_audio.wav", "wb") as f:
            f.write(audio_value.read())
        st.session_state.input_file = "recorded_audio.wav"

    uploaded_file = st.file_uploader("Télécharger un fichier WAV", type=["wav"])
    if uploaded_file is not None:
        with open("input.wav", "wb") as f:
            f.write(uploaded_file.read())
        st.audio("input.wav", format="audio/wav")
        st.session_state.input_file = "input.wav"

    st.session_state.filtre_tx = st.selectbox(
        "Choisissez un filtre à appliquer", 
        ["Aucun", "Passe-bas", "Passe-haut", "Passe-bande", "Réjecteur de bande"],
        index=["Aucun", "Passe-bas", "Passe-haut", "Passe-bande", "Réjecteur de bande"].index(st.session_state.filtre_tx)
    )
    
    st.session_state.modulation = st.selectbox(
        "Choisissez une modulation", 
        ["Aucune", "ASK", "FSK", "PSK"],
        index=["Aucune", "ASK", "FSK", "PSK"].index(st.session_state.modulation)
    )

    if st.button("Lancer la transmission"):
        if st.session_state.input_file and os.path.exists(st.session_state.input_file):
            with st.spinner("Transmission en cours..."):
                try:
                    original_audio, received_audio, samplerate, bits, noisy_bits = transmit_audio(
                        st.session_state.input_file, 
                        st.session_state.noise_snr, 
                        st.session_state.filtre_tx, 
                        st.session_state.modulation,
                        st.session_state.demodulation,
                        st.session_state.filtre_rx
                    )
                    sf.write("output.wav", received_audio, samplerate)

                    st.session_state.original_audio = original_audio
                    st.session_state.received_audio = received_audio
                    st.session_state.samplerate = samplerate
                    st.session_state.bits = bits
                    st.session_state.noisy_bits = noisy_bits
                    st.session_state.transmission_done = True
                    
                    st.success("Transmission terminée !")
                except Exception as e:
                    st.error(f"Erreur lors de la transmission: {str(e)}")
        else:
            st.error("Veuillez enregistrer ou télécharger un fichier audio d'abord.")

elif selected == "Noise":
    st.markdown("<h3 style='color: #3498db; font-size: 40px;'>Ajout de bruit au signal</h3>", unsafe_allow_html=True)
    if st.session_state.transmission_done:
        st.session_state.noise_snr = st.slider(
           "Niveau de bruit (SNR en dB)", 
            min_value=0, 
            max_value=50, 
            value=st.session_state.noise_snr
        )
        
        if st.button("Appliquer le bruit"):
            if st.session_state.input_file and os.path.exists(st.session_state.input_file):
                with st.spinner("Application du bruit..."):
                    try:
                        original_audio, received_audio, samplerate, bits, noisy_bits = transmit_audio(
                            st.session_state.input_file, 
                            st.session_state.noise_snr, 
                            st.session_state.filtre_tx, 
                            st.session_state.modulation,
                            st.session_state.demodulation,
                            st.session_state.filtre_rx
                        )
                        sf.write("output.wav", received_audio, samplerate)
                        
                        st.session_state.received_audio = received_audio
                        st.session_state.noisy_bits = noisy_bits
                        
                        st.success("Bruit appliqué avec succès !")
                        st.audio("output.wav", format="audio/wav")
                    except Exception as e:
                        st.error(f"Erreur lors de l'application du bruit: {str(e)}")
            else:
                st.error("Fichier source introuvable.")
    else:
        st.warning("Veuillez d'abord effectuer la transmission dans la section 'Send'.")

elif selected == "Receive":
    st.markdown("<h3 style='color: #3498db; font-size: 40px;'>Réception et traitement du signal</h3>", unsafe_allow_html=True)
    if st.session_state.transmission_done:
        st.session_state.demodulation = st.selectbox(
            "Choisir la méthode de démodulation", 
            ["Aucune", "ASK", "FSK", "PSK"],
            index=["Aucune", "ASK", "FSK", "PSK"].index(st.session_state.demodulation)
        )
        
        st.session_state.filtre_rx = st.selectbox(
            "Filtre de réception", 
            ["Aucun", "Passe-bas", "Passe-haut", "Passe-bande", "Réjecteur de bande"],
            index=["Aucun", "Passe-bas", "Passe-haut", "Passe-bande", "Réjecteur de bande"].index(st.session_state.filtre_rx)
        )
        
        if st.button("Appliquer démodulation et filtre"):
            if st.session_state.input_file and os.path.exists(st.session_state.input_file):
                with st.spinner("Traitement en cours..."):
                    try:
                        original_audio, received_audio, samplerate, bits, noisy_bits = transmit_audio(
                            st.session_state.input_file, 
                            st.session_state.noise_snr, 
                            st.session_state.filtre_tx, 
                            st.session_state.modulation,
                            st.session_state.demodulation,
                            st.session_state.filtre_rx
                        )
                        sf.write("output.wav", received_audio, samplerate)

                        st.session_state.received_audio = received_audio
                        st.session_state.noisy_bits = noisy_bits
                        st.session_state.transmission_done = True

                        st.success("Traitement terminé !")
                        st.audio("output.wav", format="audio/wav")
                    except Exception as e:
                        st.error(f"Erreur lors du traitement: {str(e)}")
            else:
                st.error("Fichier source introuvable.")
    else:
        st.warning("Veuillez d'abord effectuer la transmission dans la section 'Send'.")

elif selected == "Visualisation":
    st.markdown("<h3 style='color: #3498db; font-size: 40px;'>Visualisation des séquences binaires</h3>", unsafe_allow_html=True)
    if st.session_state.transmission_done:
        required_keys = ['bits', 'noisy_bits', 'original_audio', 'received_audio']
        if all(key in st.session_state and st.session_state[key] is not None for key in required_keys):
            bits = st.session_state.bits
            noisy_bits = st.session_state.noisy_bits
            original_audio = st.session_state.original_audio
            received_audio = st.session_state.received_audio

            if len(bits) == 0 or len(noisy_bits) == 0:
                st.error("Les séquences binaires sont vides. La transmission a peut-être échoué.")
            else:
                max_display = 128
                bits_to_display = min(len(bits), max_display)
                noisy_bits_to_display = min(len(noisy_bits), max_display)
                
                bits_str = ''.join(map(str, bits[:bits_to_display]))
                noisy_bits_str = ''.join(map(str, noisy_bits[:noisy_bits_to_display]))
                
                if len(bits) > max_display:
                    bits_str += " ..."
                if len(noisy_bits) > max_display:
                    noisy_bits_str += " ..."

                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("<h3 style='color: gold; font-size: 25px; margin-top: 15px;'>-Séquence binaire émise :</h3>", unsafe_allow_html=True)
                    st.code(bits_str, language='text')
                with col2:
                    st.markdown("<h3 style='color: gold; font-size: 25px; margin-top: 15px;'>-Séquence binaire reçue :</h3>", unsafe_allow_html=True)
                    st.code(noisy_bits_str, language='text')

                col1, col2 = st.columns(2)

                if len(original_audio) == 0:
                    st.error("Le signal audio émis est vide.")
                
                if len(received_audio) == 0:
                    st.error("Le signal audio reçu est vide.")

                samples_to_display = 1000
                
                with col1:
                    st.markdown("-Signal audio émis :")
                    fig, ax = plt.subplots(figsize=(10, 4))
                    display_samples = min(samples_to_display, len(original_audio))
                    ax.plot(np.arange(display_samples), original_audio[:display_samples])
                    ax.set_title("Signal émis (modulé)")
                    ax.set_xlabel("Échantillons")
                    ax.set_ylabel("Amplitude")
                    ax.grid(True)
                    plt.tight_layout()
                    st.markdown("<div style='margin-top: 80px; width: 650px;'>", unsafe_allow_html=True)
                    st.pyplot(fig)
                    st.markdown("</div>", unsafe_allow_html=True)

                with col2:
                    st.markdown("-Signal audio reçu :")
                    fig, ax = plt.subplots(figsize=(10, 4))
                    display_samples = min(samples_to_display, len(received_audio))
                    ax.plot(np.arange(display_samples), received_audio[:display_samples])
                    ax.set_title("Signal reçu (après transmission)")
                    ax.set_xlabel("Échantillons")
                    ax.set_ylabel("Amplitude")
                    ax.grid(True)
                    plt.tight_layout()
                    st.markdown("<div style='margin-top: 80px; width: 650px;'>", unsafe_allow_html=True)
                    st.pyplot(fig)
                    st.markdown("</div>", unsafe_allow_html=True)

                min_length = min(len(bits), len(noisy_bits))
                if min_length > 0:
                    nb_erreurs = np.sum(bits[:min_length] != noisy_bits[:min_length])
                    taux_erreur = (nb_erreurs / min_length) * 100 if min_length > 0 else 0
                    
                    st.markdown(f"""
                    <div style='background-color: #f0f8ff; padding: 20px; border-radius: 5px;'>
                        <p style='font-size: 24px;'>Nombre de bits erronés : <strong>{nb_erreurs}</strong> sur {min_length} bits</p>
                        <p style='font-size: 20px;'>Taux d'erreur : <strong>{taux_erreur:.2f}%</strong></p>
                    </div>
                    """, unsafe_allow_html=True)
        
                else:
                    st.warning("Impossible de calculer les erreurs: les séquences binaires sont incompatibles.")
        else:
            missing_keys = [key for key in required_keys if key not in st.session_state or st.session_state[key] is None]
            st.error(f"Données manquantes dans la session: {', '.join(missing_keys)}")
    else:
        st.warning("Veuillez d'abord effectuer la transmission dans la section 'Send'.")