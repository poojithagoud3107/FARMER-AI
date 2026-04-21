import streamlit as st

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="FARMER AI 🚜", layout="centered")

st.title("🚜 FARMER AI - Crop Disease Support System")
st.write("Select a crop disease and get Telugu advice + insurance schemes")

# =========================
# DISEASE DATA (STATIC)
# =========================
disease_info = {
    "Healthy": "మీ పంట ఆరోగ్యంగా ఉంది. సాధారణ నీటిపారుదల కొనసాగించండి.",
    "Leaf Blight": "ఆకు కాల్చు వ్యాధి ఉంది. ప్రభావిత ఆకులను తొలగించి ఫంగిసైడ్ వాడండి.",
    "Rust Disease": "రస్ట్ వ్యాధి ఉంది. సరైన స్ప్రే మందులు ఉపయోగించండి.",
    "Powdery Mildew": "పొడి మచ్చ వ్యాధి ఉంది. సల్ఫర్ ఆధారిత మందులు వాడండి.",
    "Bacterial Spot": "బ్యాక్టీరియా మచ్చలు ఉన్నాయి. కాపర్ ఫంగిసైడ్ వాడండి."
}

# =========================
# INSURANCE SCHEMES + LINKS
# =========================
insurance_schemes = [
    {
        "name": "PMFBY - Pradhan Mantri Fasal Bima Yojana",
        "desc": "Government crop insurance scheme for all farmers",
        "link": "https://pmfby.gov.in"
    },
    {
        "name": "Crop Insurance Scheme (PMFBY Info)",
        "desc": "Detailed scheme explanation and benefits",
        "link": "https://www.ibef.org/government-schemes/fasal-bima-yojana"
    },
    {
        "name": "Agricultural Insurance Info Portal",
        "desc": "Crop insurance rules, eligibility & claims",
        "link": "https://pmfme.org/pmfby-scheme/"
    },
    {
        "name": "Government Agriculture Portal",
        "desc": "Official agriculture & insurance support system",
        "link": "https://agricoop.nic.in"
    }
]

# =========================
# USER INPUT
# =========================
disease = st.selectbox(
    "🌾 Select Crop Disease / Condition",
    list(disease_info.keys())
)

# =========================
# OUTPUT SECTION
# =========================
if disease:
    st.subheader("🌱 Selected Condition")
    st.success(disease)

    st.subheader("🗣 Telugu Advice")
    st.info(disease_info[disease])

    st.subheader("🛡 Insurance Schemes for Farmers")

    for scheme in insurance_schemes:
        st.markdown(f"""
        **{scheme['name']}**  
        {scheme['desc']}  
        🔗 [Apply / Learn More]({scheme['link']})
        """)

# =========================
# FOOTER
# =========================
st.markdown("---")
st.caption("FARMER AI 🚜 | Streamlit Version (No TensorFlow / No ML)")