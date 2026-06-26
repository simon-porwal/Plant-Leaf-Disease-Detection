import streamlit as st
import requests
from PIL import Image
import io
import time

# Page configuration - Modern UI Version
st.set_page_config(
    page_title="Plant Disease Detector",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

FLASK_API_URL = "http://localhost:5000"

# Modern Dynamic CSS - Dark Theme
st.markdown("""
<style>
    /* Hide Streamlit branding */
    #MainMenu, footer, header {visibility: hidden !important;}
    
    /* Dark animated gradient background */
    .main, .stApp, [data-testid="stAppViewContainer"] {
        background: linear-gradient(-45deg, #1a1a2e, #16213e, #0f3460, #1a1a2e) !important;
        background-size: 400% 400% !important;
        animation: gradientShift 15s ease infinite !important;
        min-height: 100vh !important;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .block-container, [data-testid="stVerticalBlock"] > [data-testid="stVerticalBlock"] {
        padding: 2rem 3rem !important;
        max-width: 1600px !important;
    }
    
    /* Hero section with glassmorphism - Dark */
    .hero-card {
        background: rgba(30, 30, 46, 0.95) !important;
        border-radius: 30px !important;
        padding: 4rem 3rem !important;
        text-align: center !important;
        box-shadow: 0 25px 80px rgba(0,0,0,0.5), 
                    0 0 50px rgba(96, 165, 250, 0.3),
                    inset 0 1px 0 rgba(255,255,255,0.1) !important;
        margin-bottom: 3rem !important;
        backdrop-filter: blur(20px) !important;
        border: 1px solid rgba(96, 165, 250, 0.2) !important;
        position: relative !important;
        overflow: hidden !important;
    }
    
    .hero-card::before {
        content: '' !important;
        position: absolute !important;
        top: -50% !important;
        left: -50% !important;
        width: 200% !important;
        height: 200% !important;
        background: radial-gradient(circle, rgba(96, 165, 250, 0.15) 0%, transparent 70%) !important;
        animation: pulse 8s ease-in-out infinite !important;
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); opacity: 0.5; }
        50% { transform: scale(1.1); opacity: 0.8; }
    }
    
    .hero-title {
        font-size: 4rem !important;
        font-weight: 900 !important;
        background: linear-gradient(135deg, #60a5fa 0%, #a78bfa 50%, #ec4899 100%) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
        margin-bottom: 1rem !important;
        text-shadow: 2px 2px 20px rgba(102,126,234,0.3);
        position: relative;
        z-index: 1;
        animation: titleFloat 3s ease-in-out infinite;
    }
    
    @keyframes titleFloat {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }
    
    .hero-subtitle {
        font-size: 1.3rem !important;
        color: #94a3b8 !important;
        font-weight: 500 !important;
        position: relative !important;
        z-index: 1 !important;
        text-shadow: 0 2px 10px rgba(0,0,0,0.3) !important;
    }
    
    /* Upload section with dark modern design */
    .upload-container {
        background: rgba(30, 30, 46, 0.95) !important;
        border-radius: 25px !important;
        padding: 2.5rem !important;
        box-shadow: 0 20px 60px rgba(0,0,0,0.6), 
                    0 10px 30px rgba(96, 165, 250, 0.2),
                    inset 0 1px 0 rgba(255,255,255,0.1) !important;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
        border: 1px solid rgba(96, 165, 250, 0.3) !important;
        position: relative !important;
        overflow: hidden !important;
        backdrop-filter: blur(10px) !important;
    }
    
    .upload-container::after {
        content: '' !important;
        position: absolute !important;
        top: 0 !important;
        left: -100% !important;
        width: 100% !important;
        height: 100% !important;
        background: linear-gradient(90deg, transparent, rgba(96, 165, 250, 0.15), transparent) !important;
        transition: left 0.5s !important;
    }
    
    .upload-container:hover {
        transform: translateY(-8px) scale(1.02) !important;
        box-shadow: 0 25px 70px rgba(0,0,0,0.7),
                    0 15px 40px rgba(96, 165, 250, 0.4),
                    inset 0 1px 0 rgba(255,255,255,0.15) !important;
        border-color: rgba(96, 165, 250, 0.5) !important;
    }
    
    .upload-container:hover::after {
        left: 100% !important;
    }
    
    /* Result container with premium dark look */
    .result-container {
        background: rgba(30, 30, 46, 0.95) !important;
        border-radius: 25px !important;
        padding: 2.5rem !important;
        box-shadow: 0 20px 60px rgba(0,0,0,0.6),
                    0 10px 30px rgba(167, 139, 250, 0.2),
                    inset 0 1px 0 rgba(255,255,255,0.1) !important;
        min-height: 500px !important;
        animation: slideInRight 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
        border: 1px solid rgba(167, 139, 250, 0.3) !important;
        position: relative !important;
        backdrop-filter: blur(10px) !important;
    }
    
    @keyframes slideInRight {
        from { opacity: 0; transform: translateX(50px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    /* Premium status badges - Dark Theme */
    .status-badge {
        display: inline-block !important;
        padding: 1.2rem 2.5rem !important;
        border-radius: 60px !important;
        font-size: 1.4rem !important;
        font-weight: 800 !important;
        margin: 1.5rem 0 !important;
        box-shadow: 0 8px 25px rgba(0,0,0,0.5),
                    inset 0 1px 0 rgba(255,255,255,0.2) !important;
        position: relative !important;
        overflow: hidden !important;
    }
    
    .status-badge::before {
        content: '' !important;
        position: absolute !important;
        top: 0 !important;
        left: -100% !important;
        width: 100% !important;
        height: 100% !important;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent) !important;
        animation: shimmer 2s infinite !important;
    }
    
    @keyframes shimmer {
        to { left: 100%; }
    }
    
    .badge-healthy {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important;
        color: white !important;
    }
    
    .badge-disease {
        background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%) !important;
        color: white !important;
    }
    
    /* Premium info cards - Dark Theme */
    .info-card {
        background: rgba(30, 30, 46, 0.9) !important;
        border-radius: 20px !important;
        padding: 2rem !important;
        margin: 1.5rem 0 !important;
        border-left: 6px solid #60a5fa !important;
        box-shadow: 0 10px 30px rgba(0,0,0,0.5),
                    inset 0 1px 0 rgba(255,255,255,0.1) !important;
        transition: all 0.3s ease !important;
        position: relative !important;
        overflow: hidden !important;
        border: 1px solid rgba(96, 165, 250, 0.2) !important;
    }
    
    .info-card::before {
        content: '' !important;
        position: absolute !important;
        top: 0 !important;
        left: 0 !important;
        width: 6px !important;
        height: 100% !important;
        background: linear-gradient(180deg, #60a5fa 0%, #a78bfa 100%) !important;
    }
    
    .info-card:hover {
        transform: translateX(5px) !important;
        box-shadow: 0 15px 40px rgba(96, 165, 250, 0.3) !important;
        border-color: rgba(96, 165, 250, 0.4) !important;
    }
    
    .info-card h4 {
        color: #60a5fa !important;
        font-size: 1.3rem !important;
        font-weight: 700 !important;
        margin-bottom: 0.8rem !important;
        display: flex !important;
        align-items: center !important;
    }
    
    .info-card p {
        color: #cbd5e1 !important;
        line-height: 1.8 !important;
        font-size: 1.05rem !important;
    }
    
    /* Enhanced buttons with animations - Dark Theme */
    .stButton>button {
        width: 100% !important;
        background: linear-gradient(135deg, #1e293b 0%, #334155 100%) !important;
        color: #f1f5f9 !important;
        font-size: 1.5rem !important;
        font-weight: 900 !important;
        padding: 1.5rem 2.5rem !important;
        border-radius: 18px !important;
        border: 2px solid rgba(96, 165, 250, 0.5) !important;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6),
                    0 0 30px rgba(96, 165, 250, 0.3),
                    inset 0 1px 0 rgba(255,255,255,0.15) !important;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
        position: relative !important;
        overflow: hidden !important;
        text-shadow: 0 2px 10px rgba(0,0,0,0.5) !important;
        letter-spacing: 1px !important;
    }
    
    .stButton>button::before {
        content: '' !important;
        position: absolute !important;
        top: 50% !important;
        left: 50% !important;
        width: 0 !important;
        height: 0 !important;
        border-radius: 50% !important;
        background: rgba(96, 165, 250, 0.3) !important;
        transform: translate(-50%, -50%) !important;
        transition: width 0.6s, height 0.6s !important;
    }
    
    .stButton>button:hover::before {
        width: 300px !important;
        height: 300px !important;
    }
    
    .stButton>button:hover {
        transform: translateY(-4px) scale(1.02) !important;
        background: linear-gradient(135deg, #334155 0%, #475569 100%) !important;
        box-shadow: 0 15px 40px rgba(96, 165, 250, 0.6),
                    0 5px 15px rgba(0,0,0,0.5) !important;
        border-color: rgba(96, 165, 250, 0.8) !important;
    }
    
    .stButton>button:active {
        transform: translateY(-2px) scale(0.98) !important;
    }
    
    /* Animated progress bar - Dark Theme */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #10b981 0%, #059669 100%) !important;
        background-size: 200% 100% !important;
        animation: progressFlow 2s linear infinite !important;
        border-radius: 12px !important;
        box-shadow: 0 0 20px rgba(16, 185, 129, 0.5),
                    inset 0 1px 0 rgba(255,255,255,0.2) !important;
    }
    
    .stProgress > div > div {
        background: rgba(30, 30, 46, 0.8) !important;
        border-radius: 12px !important;
        height: 12px !important;
        border: 1px solid rgba(16, 185, 129, 0.3) !important;
        box-shadow: inset 0 2px 4px rgba(0,0,0,0.5) !important;
    }
    
    .stProgress {
        margin: 1.5rem 0 !important;
    }
    
    @keyframes progressFlow {
        0% { background-position: 0% 50%; }
        100% { background-position: 200% 50%; }
    }
    
    /* Modern file uploader - Dark Theme */
    [data-testid="stFileUploader"] {
        background: rgba(30, 30, 46, 0.7) !important;
        border-radius: 20px !important;
        border: 3px dashed #60a5fa !important;
        padding: 2.5rem !important;
        transition: all 0.3s ease !important;
        box-shadow: inset 0 2px 8px rgba(0,0,0,0.3),
                    0 5px 20px rgba(96, 165, 250, 0.2) !important;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: #a78bfa !important;
        background: rgba(30, 30, 46, 0.9) !important;
        transform: scale(1.01) !important;
        box-shadow: inset 0 2px 8px rgba(0,0,0,0.4),
                    0 8px 30px rgba(96, 165, 250, 0.4) !important;
    }
    
    /* Premium feature cards - Dark Theme */
    .feature-card {
        background: rgba(30, 30, 46, 0.9) !important;
        border-radius: 20px !important;
        padding: 2rem !important;
        text-align: center !important;
        box-shadow: 0 8px 25px rgba(0,0,0,0.5),
                    0 2px 8px rgba(0,0,0,0.3),
                    inset 0 1px 0 rgba(255,255,255,0.1) !important;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
        height: 100% !important;
        border: 1px solid rgba(96, 165, 250, 0.3) !important;
        position: relative !important;
        overflow: hidden !important;
        backdrop-filter: blur(10px) !important;
    }
    
    .feature-card::before {
        content: '' !important;
        position: absolute !important;
        top: -50% !important;
        left: -50% !important;
        width: 200% !important;
        height: 200% !important;
        background: radial-gradient(circle, rgba(96, 165, 250, 0.2) 0%, transparent 70%) !important;
        opacity: 0 !important;
        transition: opacity 0.4s !important;
    }
    
    .feature-card:hover::before {
        opacity: 1 !important;
    }
    
    .feature-card:hover {
        transform: translateY(-10px) scale(1.05) !important;
        box-shadow: 0 20px 50px rgba(96, 165, 250, 0.4),
                    0 8px 20px rgba(0,0,0,0.4),
                    inset 0 1px 0 rgba(255,255,255,0.2) !important;
        border-color: rgba(96, 165, 250, 0.6) !important;
    }
    
    .feature-icon {
        font-size: 3.5rem;
        margin-bottom: 1.2rem;
        filter: drop-shadow(0 4px 8px rgba(0,0,0,0.1));
        animation: bounce 2s ease-in-out infinite;
    }
    
    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-10px); }
    }
    
    .feature-card:hover .feature-icon {
        animation: spin 0.6s ease-in-out;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg) scale(1); }
        50% { transform: rotate(180deg) scale(1.2); }
        100% { transform: rotate(360deg) scale(1); }
    }
    
    /* Tips container - Dark Theme */
    .tips-container {
        background: rgba(30, 30, 46, 0.95) !important;
        border-radius: 20px !important;
        padding: 2rem !important;
        margin-top: 1.5rem !important;
        box-shadow: 0 8px 25px rgba(0,0,0,0.5),
                    0 0 30px rgba(251, 191, 36, 0.2),
                    inset 0 1px 0 rgba(255,255,255,0.1) !important;
        border: 1px solid rgba(251, 191, 36, 0.3) !important;
        backdrop-filter: blur(10px) !important;
    }
    
    .tip-item {
        display: flex !important;
        align-items: center !important;
        margin: 1rem 0 !important;
        padding: 0.8rem !important;
        border-radius: 12px !important;
        transition: all 0.3s ease !important;
        color: #cbd5e1 !important;
    }
    
    .tip-item:hover {
        background: rgba(251, 191, 36, 0.15) !important;
        transform: translateX(5px) !important;
    }
    
    .tip-icon {
        font-size: 2rem !important;
        margin-right: 1rem !important;
        filter: drop-shadow(0 2px 4px rgba(251, 191, 36, 0.3)) !important;
    }
    
    /* Empty state with animation - Dark Theme */
    .empty-state {
        text-align: center !important;
        padding: 4rem 2rem !important;
        animation: float 3s ease-in-out infinite !important;
        color: #94a3b8 !important;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-15px); }
    }
    
    .empty-icon {
        font-size: 7rem !important;
        margin-bottom: 2rem !important;
        filter: drop-shadow(0 8px 16px rgba(96, 165, 250, 0.3)) !important;
    }
    
    /* Plant info display - Dark Theme */
    .plant-info-label {
        font-size: 0.95rem !important;
        color: #94a3b8 !important;
        font-weight: 600 !important;
        letter-spacing: 1.5px !important;
        margin-bottom: 0.5rem !important;
    }
    
    .plant-info-value {
        font-size: 2.5rem !important;
        font-weight: 900 !important;
        color: #f1f5f9 !important;
        margin-bottom: 2rem !important;
        text-shadow: 0 2px 10px rgba(96, 165, 250, 0.4) !important;
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .hero-title { 
            font-size: 2.2rem !important; 
            line-height: 1.2 !important;
        }
        .hero-subtitle { 
            font-size: 1rem !important; 
            line-height: 1.5 !important;
        }
        .hero-card {
            padding: 2.5rem 1.5rem !important;
            margin-bottom: 2rem !important;
        }
        .block-container { 
            padding: 1rem !important; 
        }
        .upload-container, .result-container { 
            padding: 1.5rem !important; 
        }
        .feature-card { 
            margin-bottom: 1rem !important; 
            padding: 1.5rem !important;
        }
        .feature-icon {
            font-size: 2.5rem !important;
        }
        .tips-container {
            padding: 1.5rem !important;
        }
        .status-badge {
            font-size: 1.1rem !important;
            padding: 1rem 2rem !important;
        }
        .plant-info-value {
            font-size: 2rem !important;
        }
        .plant-info-label {
            font-size: 0.85rem !important;
        }
        .info-card {
            padding: 1.5rem !important;
            margin: 1rem 0 !important;
        }
        .empty-icon {
            font-size: 5rem !important;
        }
        .stButton>button {
            font-size: 1.2rem !important;
            padding: 1.2rem 2rem !important;
        }
    }
    
    /* Extra small devices */
    @media (max-width: 480px) {
        .hero-title { 
            font-size: 1.8rem !important; 
        }
        .hero-subtitle { 
            font-size: 0.9rem !important; 
        }
        .hero-card {
            padding: 2rem 1rem !important;
        }
        .status-badge {
            font-size: 1rem !important;
            padding: 0.8rem 1.5rem !important;
        }
        .plant-info-value {
            font-size: 1.5rem !important;
        }
        .feature-icon {
            font-size: 2rem !important;
        }
        .stButton>button {
            font-size: 1.1rem !important;
            padding: 1rem 1.5rem !important;
        }
    }
    
    /* Modal responsive - only for mobile */
    @media (max-width: 768px) {
        [data-testid="stDialog"] {
            width: 95% !important;
            max-width: 95% !important;
        }
    }
    
    /* Text styling for dark theme */
    h1, h2, h3, h4, h5, h6 {
        color: #f1f5f9 !important;
    }
    
    p, div, span, label {
        color: #cbd5e1 !important;
    }
    
    .stMarkdown, .stMarkdown p {
        color: #cbd5e1 !important;
    }
    
    /* Image styling */
    img {
        border-radius: 15px !important;
        box-shadow: 0 10px 40px rgba(0,0,0,0.5),
                    0 0 20px rgba(96, 165, 250, 0.2) !important;
    }
    
    /* Modal/Dialog styling */
    [data-testid="stDialog"] {
        background: rgba(30, 30, 46, 0.98) !important;
        border: 1px solid rgba(96, 165, 250, 0.3) !important;
        border-radius: 20px !important;
        box-shadow: 0 25px 80px rgba(0,0,0,0.7),
                    0 0 50px rgba(96, 165, 250, 0.3) !important;
        margin-left: auto !important;
        margin-right: auto !important;
    }
    
    [data-testid="stDialog"] h2 {
        color: #f1f5f9 !important;
        font-weight: 800 !important;
    }
    
    [data-testid="stDialog"] h2 {
        color: #f1f5f9 !important;
        font-weight: 800 !important;
    }
    
    /* Spinner styling - centered in dialog */
    [data-testid="stDialog"] [data-testid="stSpinner"] {
        text-align: center !important;
        display: flex !important;
        justify-content: center !important;
        align-items: center !important;
        margin: 2rem auto !important;
        width: 100% !important;
    }
    
    [data-testid="stDialog"] [data-testid="stSpinner"] > div {
        margin: 0 auto !important;
        display: block !important;
        text-align: center !important;
    }
    
    [data-testid="stDialog"] .stSpinner {
        margin-left: auto !important;
        margin-right: auto !important;
    }
    
    /* Force spinner circle to center */
    [data-testid="stDialog"] div[data-testid="stSpinner"] div {
        margin-left: auto !important;
        margin-right: auto !important;
    }
    
    /* Expander styling for dark theme */
    .streamlit-expanderHeader {
        background: rgba(30, 30, 46, 0.6) !important;
        color: #f1f5f9 !important;
        border-radius: 10px !important;
        border: 1px solid rgba(96, 165, 250, 0.2) !important;
    }
    
    .streamlit-expanderContent {
        background: rgba(30, 30, 46, 0.4) !important;
        border: 1px solid rgba(96, 165, 250, 0.2) !important;
        border-radius: 0 0 10px 10px !important;
    }
</style>
""", unsafe_allow_html=True)


def check_api_status():
    """Check if Flask API is running"""
    try:
        response = requests.get(f"{FLASK_API_URL}/", timeout=5)
        return response.status_code == 200
    except:
        return False


def get_disease_info(disease_name):
    """Get information about the disease"""
    disease_info = {
        'Bacterial spot': {
            'desc': 'Bacterial infection affecting leaves, stems, and fruit.',
            'symptoms': 'Dark brown/black spots on leaves, yellowing, defoliation.',
            'treatment': 'Copper-based sprays, remove infected plants, crop rotation.',
            'prevent': 'Disease-resistant varieties, proper spacing, avoid overhead watering.'
        },
        'Early blight': {
            'desc': 'Fungal disease causing leaf spots and blight.',
            'symptoms': 'Concentric ring patterns (target spots), yellowing leaves.',
            'treatment': 'Fungicide application, remove infected leaves, improve air flow.',
            'prevent': 'Mulching, drip irrigation, crop rotation.'
        },
        'Late blight': {
            'desc': 'Devastating fungal disease that spreads rapidly.',
            'symptoms': 'Water-soaked spots, white mold underneath, rapid wilting.',
            'treatment': 'Immediate fungicide, destroy infected plants, improve drainage.',
            'prevent': 'Resistant varieties, monitor weather, ensure ventilation.'
        },
        'Leaf Mold': {
            'desc': 'Fungal disease thriving in humid conditions.',
            'symptoms': 'Yellow spots above, olive-green mold below leaves.',
            'treatment': 'Reduce humidity, improve air flow, fungicide application.',
            'prevent': 'Proper ventilation, avoid overcrowding, water at soil level.'
        },
        'Septoria leaf spot': {
            'desc': 'Common fungal disease with distinctive spots.',
            'symptoms': 'Small circular spots with gray centers and dark borders.',
            'treatment': 'Fungicides, remove infected leaves, mulch to prevent splash.',
            'prevent': 'Stake plants, water at base, remove debris.'
        },
        'Spider mites': {
            'desc': 'Tiny pests feeding on plant sap.',
            'symptoms': 'Fine webbing, yellow stippling, bronze leaves.',
            'treatment': 'Insecticidal soap, increase humidity, predatory mites.',
            'prevent': 'Regular monitoring, maintain moisture, avoid over-fertilizing.'
        },
        'Target Spot': {
            'desc': 'Fungal disease with target-like patterns.',
            'symptoms': 'Brown concentric ring spots, leaf yellowing.',
            'treatment': 'Fungicide, remove infected leaves, improve circulation.',
            'prevent': 'Resistant varieties, crop rotation, proper spacing.'
        },
        'YellowLeaf Curl Virus': {
            'desc': 'Viral disease spread by whiteflies.',
            'symptoms': 'Upward leaf curling, yellowing, stunted growth.',
            'treatment': 'Control whiteflies, remove infected plants, reflective mulch.',
            'prevent': 'Virus-resistant varieties, control insects, use screens.'
        },
        'mosaic virus': {
            'desc': 'Viral disease causing mottled leaf patterns.',
            'symptoms': 'Light/dark green mottling, leaf distortion, stunting.',
            'treatment': 'Remove infected plants, disinfect tools, control aphids.',
            'prevent': 'Resistant varieties, control vectors, avoid wet handling.'
        },
        'healthy': {
            'desc': 'Plant shows no disease symptoms.',
            'symptoms': 'Normal growth, healthy coloration.',
            'treatment': 'No treatment needed.',
            'prevent': 'Continue good care practices, regular monitoring.'
        }
    }
    
    for key, value in disease_info.items():
        if key.lower() in disease_name.lower():
            return value
    
    return {
        'desc': 'Information unavailable.',
        'symptoms': 'Consult expert.',
        'treatment': 'Seek professional advice.',
        'prevent': 'Follow best practices.'
    }


@st.dialog("🧠 AI Analysis", width="large")
def show_analysis_modal():
    """Display analysis results in a modal popup"""
    
    # Check if still analyzing
    if st.session_state.get('analyzing', False):
        st.markdown("""
        <div style='text-align: center; padding: 3rem 2rem 1rem 2rem;'>
            <div style='font-size: 5rem; margin-bottom: 1rem;'>🔍</div>
            <h2 style='color: #60a5fa; font-weight: 800; margin-bottom: 1rem;'>Analyzing Your Image</h2>
            <p style='color: #94a3b8; font-size: 1.2rem; margin-bottom: 2rem;'>AI is processing your plant image...</p>
            <div style='display: flex; justify-content: center; align-items: center; margin-top: 2rem;'>
                <div style='border: 4px solid rgba(96, 165, 250, 0.3); border-radius: 50%; border-top: 4px solid #60a5fa; width: 50px; height: 50px; animation: spin 1s linear infinite;'></div>
            </div>
        </div>
        <style>
            @keyframes spin {
                0% { transform: rotate(0deg); }
                100% { transform: rotate(360deg); }
            }
        </style>
        """, unsafe_allow_html=True)
        
        # Perform analysis in background
        time.sleep(1.5)  # Show analyzing message for at least 1.5 seconds
        
        # Get uploaded file from session state
        if 'uploaded_file_data' in st.session_state:
            # Perform the actual prediction
            result = predict_image_from_data(st.session_state['uploaded_file_data'])
            st.session_state['result'] = result
            st.session_state['analyzing'] = False
            st.rerun()
        
        return
    
    # Display results
    if 'result' in st.session_state and st.session_state['result'] is not None:
        result = st.session_state['result']
        
        if result['status'] == 'success':
            prediction = result['prediction']
            
            is_healthy = prediction['is_healthy']
            conf = prediction['confidence']
            
            badge_class = "badge-healthy" if is_healthy else "badge-disease"
            icon = "✅" if is_healthy else "⚠️"
            status = "Healthy Plant" if is_healthy else "Disease Detected"
            
            # Status Badge
            st.markdown(f"""
            <div style='text-align: center; margin-bottom: 2rem;'>
                <div class='status-badge {badge_class}'>{icon} {status}</div>
            </div>
            """, unsafe_allow_html=True)
            
            # Create scrollable content with two columns
            col_a, col_b = st.columns(2)
            
            with col_a:
                st.markdown("### 📊 Detection Results")
                
                # Plant Type
                st.markdown("<div class='plant-info-label'>PLANT TYPE</div>", unsafe_allow_html=True)
                st.markdown(f"<div class='plant-info-value' style='font-size: 2rem;'>{prediction['plant']}</div>", unsafe_allow_html=True)
                
                # Condition
                st.markdown("<div class='plant-info-label'>CONDITION</div>", unsafe_allow_html=True)
                st.markdown(f"<div style='font-size: 1.8rem; font-weight: 800; color: #60a5fa; margin-bottom: 1.5rem;'>{prediction['disease']}</div>", unsafe_allow_html=True)
                
                # Confidence
                st.markdown("<div class='plant-info-label'>CONFIDENCE</div>", unsafe_allow_html=True)
                st.markdown(f"<div style='font-size: 2.5rem; font-weight: 900; background: linear-gradient(135deg, #10b981 0%, #059669 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>{conf*100:.1f}%</div>", unsafe_allow_html=True)
                
                st.progress(conf)
                
                if conf < 0.7:
                    st.warning(f"⚠️ Low confidence. Try a clearer image.")
            
            with col_b:
                st.markdown("### 📚 Detailed Information")
                
                disease_info = get_disease_info(prediction['disease'])
                
                for title, key in [
                    ("📋 Description", 'desc'),
                    ("🔍 Symptoms", 'symptoms'),
                    ("💊 Treatment", 'treatment'),
                    ("🛡️ Prevention", 'prevent')
                ]:
                    with st.expander(title, expanded=False):
                        st.write(disease_info[key])
            
            # Alternative predictions at bottom
            st.markdown("---")
            with st.expander("🎯 View Alternative Predictions"):
                for i, pred in enumerate(result['all_predictions'][:5], 1):
                    class_parts = pred['class'].split('___')
                    plant = class_parts[0].replace('_', ' ')
                    disease = class_parts[1].replace('_', ' ')
                    st.write(f"**{i}.** {plant} - {disease} ({pred['confidence']*100:.2f}%)")
            
            # Close button
            if st.button("✅ Close", type="primary", use_container_width=True):
                st.session_state['show_modal'] = False
                st.rerun()
        
        else:
            st.error(f"### ❌ Analysis Failed\n{result.get('message', 'Unknown error')}")
            if st.button("Close", type="primary"):
                st.session_state['show_modal'] = False
                st.rerun()


def predict_image(image_file):
    """Send image to Flask API for prediction"""
    try:
        files = {'file': (image_file.name, image_file.getvalue(), image_file.type)}
        response = requests.post(f"{FLASK_API_URL}/predict", files=files, timeout=30)
        
        if response.status_code == 200:
            return response.json()
        else:
            return {'status': 'error', 'message': f'API error: {response.status_code}'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}


def predict_image_from_data(file_data):
    """Send image to Flask API for prediction using stored file data"""
    try:
        files = {'file': (file_data['name'], file_data['bytes'], file_data['type'])}
        response = requests.post(f"{FLASK_API_URL}/predict", files=files, timeout=30)
        
        if response.status_code == 200:
            return response.json()
        else:
            return {'status': 'error', 'message': f'API error: {response.status_code}'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}


# Main app
def main():
    # Hero section with modern card - MUST BE FIRST!
    st.markdown("""
    <div class="hero-card">
        <div class="hero-title">🌿 Plant Disease Detector</div>
        <div class="hero-subtitle">AI-Powered Plant Health Analysis • Real-time Detection</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Check API but don't stop the app
    api_status = check_api_status()
    
    # Main content with modern containers
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.markdown("### 📸 Upload Plant Image")
        st.caption("🌱 Supported: Pepper • Potato • Tomato")
        
        # Show API status warning if offline
        if not api_status:
            st.warning("⚠️ Backend service is offline. Please start the Flask server to enable analysis.")
        
        uploaded_file = st.file_uploader("", type=['jpg', 'jpeg', 'png'], label_visibility="collapsed")
        
        if uploaded_file is not None:
            try:
                uploaded_file.seek(0)
                image_bytes = uploaded_file.read()
                
                if len(image_bytes) == 0:
                    st.error("⚠️ Empty file detected")
                else:
                    image = Image.open(io.BytesIO(image_bytes))
                    st.image(image, use_container_width=True)
                    
                    uploaded_file.seek(0)
            except Exception as e:
                st.error(f"⚠️ Error: {str(e)}")
            
            # Analyze button that opens modal
            if st.button("🔍 Analyze Now", type="primary", disabled=not api_status):
                # Store file data in session state for analysis in modal
                uploaded_file.seek(0)
                st.session_state['uploaded_file_data'] = {
                    'name': uploaded_file.name,
                    'bytes': uploaded_file.read(),
                    'type': uploaded_file.type
                }
                # Set analyzing state and show modal
                st.session_state['show_modal'] = True
                st.session_state['analyzing'] = True
                st.session_state['result'] = None  # Clear previous results
                st.rerun()
        else:
            st.markdown("""
            <div class='empty-state'>
                <div class='empty-icon'>📷</div>
                <h3 style='color: #60a5fa; font-weight: 700;'>No Image Selected</h3>
                <p style='color: #94a3b8; font-size: 1.15rem;'>Upload a plant image to begin</p>
            </div>
            """, unsafe_allow_html=True)
    
    with col2:
        # Tips section at top of col2
        st.markdown("""
        <div class='tips-container'>
            <h4 style='color: #f59e0b; font-weight: 700; margin-bottom: 1.2rem; font-size: 1.3rem;'>💡 Pro Tips</h4>
            <div class='tip-item'>
                <span class='tip-icon'>☀️</span>
                <span style='font-weight: 500;'>Use natural daylight</span>
            </div>
            <div class='tip-item'>
                <span class='tip-icon'>🎯</span>
                <span style='font-weight: 500;'>Focus on the leaf</span>
            </div>
            <div class='tip-item'>
                <span class='tip-icon'>📏</span>
                <span style='font-weight: 500;'>Clear close-ups</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Show empty state in col2
        st.markdown("""
        <div class='empty-state'>
            <div class='empty-icon'>🔍</div>
            <h3 style='color: #60a5fa; font-weight: 800;'>Ready to Analyze</h3>
            <p style='color: #94a3b8; font-size: 1.2rem;'>Results will appear in a popup window</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Show modal if triggered
    if st.session_state.get('show_modal', False):
        show_analysis_modal()
    
    # Feature showcase
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    feat1, feat2, feat3, feat4 = st.columns(4)
    
    features = [
        ("⚡", "Lightning Fast", "Results in seconds"),
        ("🎯", "High Accuracy", "95%+ success rate"),
        ("📱", "Mobile Friendly", "Works anywhere"),
        ("🤖", "AI Powered", "Deep learning")
    ]
    
    for col, (icon, title, text) in zip([feat1, feat2, feat3, feat4], features):
        with col:
            st.markdown(f"""
            <div class='feature-card'>
                <div class='feature-icon'>{icon}</div>
                <div style='font-size: 1.15rem; font-weight: 800; color: #f1f5f9; margin-bottom: 0.6rem;'>{title}</div>
                <div style='font-size: 0.95rem; color: #94a3b8; font-weight: 500;'>{text}</div>
            </div>
            """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("""
    <div style='text-align: center; padding: 4rem 1rem 2rem 1rem; color: rgba(255,255,255,0.9);'>
        <p style='font-size: 1.3rem; font-weight: 700; margin-bottom: 0.5rem;'>🌿 Plant Disease Detection System</p>
        <p style='font-size: 1rem; font-weight: 400; opacity: 0.8;'>Protecting crops with advanced AI</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()

