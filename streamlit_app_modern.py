import streamlit as st
import requests
from PIL import Image
import io
import time

# Page configuration
st.set_page_config(
    page_title="Plant Disease Detector",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

FLASK_API_URL = "http://localhost:5000"

# Modern CSS
st.markdown("""
<style>
    /* Hide Streamlit branding */
    #MainMenu, footer, header {visibility: hidden;}
    
    /* Main background with gradient */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 0 !important;
    }
    
    .block-container {
        padding: 2rem 3rem !important;
        max-width: 1400px !important;
    }
    
    /* Hero card */
    .hero-card {
        background: rgba(255, 255, 255, 0.98);
        border-radius: 25px;
        padding: 3rem 2rem;
        text-align: center;
        box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        margin-bottom: 2rem;
        backdrop-filter: blur(10px);
    }
    
    .hero-title {
        font-size: 3.5rem;
        font-weight: 900;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    .hero-subtitle {
        font-size: 1.3rem;
        color: #6b7280;
        font-weight: 400;
    }
    
    /* Upload card */
    .upload-card {
        background: white;
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        height: 100%;
        transition: transform 0.3s ease;
    }
    
    .upload-card:hover {
        transform: translateY(-5px);
    }
    
    /* Result card */
    .result-card {
        background: white;
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        min-height: 400px;
        animation: fadeIn 0.5s;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    /* Status badge */
    .status-badge {
        display: inline-block;
        padding: 1rem 2rem;
        border-radius: 50px;
        font-size: 1.3rem;
        font-weight: 700;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    
    .badge-healthy {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
    }
    
    .badge-disease {
        background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
        color: white;
    }
    
    /* Info section */
    .info-section {
        background: linear-gradient(135deg, #f3f4f6 0%, #e5e7eb 100%);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        border-left: 5px solid #667eea;
    }
    
    .info-section h4 {
        color: #667eea;
        font-size: 1.2rem;
        margin-bottom: 0.5rem;
    }
    
    /* Buttons */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-size: 1.3rem;
        font-weight: 700;
        padding: 1rem 2rem;
        border-radius: 15px;
        border: none;
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 30px rgba(102, 126, 234, 0.6);
    }
    
    /* Progress bar */
    .stProgress > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        height: 15px;
        border-radius: 10px;
    }
    
    /* File uploader */
    [data-testid="stFileUploader"] {
        background: linear-gradient(135deg, #f9fafb 0%, #f3f4f6 100%);
        border-radius: 15px;
        border: 3px dashed #667eea;
        padding: 2rem;
    }
    
    /* Feature cards */
    .feature-card {
        background: linear-gradient(135deg, #ffffff 0%, #f9fafb 100%);
        border-radius: 15px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
        height: 100%;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .hero-title { font-size: 2.5rem; }
        .hero-subtitle { font-size: 1rem; }
        .block-container { padding: 1rem !important; }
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


# Main app
def main():
    # Header
    st.markdown('<p class="main-header">🌿 Plant Disease Detector</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">AI-Powered Plant Health Analysis</p>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("ℹ️ About")
        st.info("""
        This application uses a Convolutional Neural Network (CNN) trained on the PlantVillage Dataset 
        to classify plant diseases across 15 different categories.
        
        **⚠️ SUPPORTED PLANTS:**
        - �️ Pepper/Bell Pepper (2 classes)
        - � Potato (3 classes)
        - � Tomato (10 classes)
        
        **Total: 15 disease categories**
        
        **❌ Other plants (Apple, Banana, Corn, etc.) are NOT supported and will give incorrect results!**
        """)
        
        # API Status
        st.header("🔌 API Status")
        api_status = check_api_status()
        if api_status:
            st.success("✅ Backend API is running")
        else:
            st.error("❌ Backend API is not responding")
            st.warning("Please make sure the Flask backend is running on port 5000")
        
        st.header("📋 Instructions")
        st.markdown("""
        1. Upload a clear image of a plant leaf
        2. Click 'Analyze Image'
        3. View the prediction results
        4. Read disease information and treatment recommendations
        """)
    
    # Main content
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📸 Upload Image")
        uploaded_file = st.file_uploader(
            "Choose a plant leaf image...",
            type=['jpg', 'jpeg', 'png'],
            help="Upload a clear image of a plant leaf"
        )
        
        if uploaded_file is not None:
            # Display uploaded image
            try:
                # Get the bytes from uploaded file
                uploaded_file.seek(0)  # Reset to beginning first
                image_bytes = uploaded_file.read()
                
                # Debug: Check if we have valid bytes
                if len(image_bytes) == 0:
                    st.error("Uploaded file is empty")
                else:
                    # Open image from bytes
                    image = Image.open(io.BytesIO(image_bytes))
                    st.image(image, caption='Uploaded Image', use_container_width=True)
                    
                    # Reset file pointer for API call
                    uploaded_file.seek(0)
            except Exception as e:
                st.error(f"Error loading image: {str(e)}")
                st.info("Please try uploading a different image file or re-upload the same image.")
            
            # Analyze button
            if st.button("🔍 Analyze Image", type="primary"):
                if not api_status:
                    st.error("⚠️ Backend API is not running. Please start the Flask server first.")
                else:
                    with st.spinner('Analyzing image...'):
                        # Get prediction
                        result = predict_image(uploaded_file)
                        
                        # Store result in session state
                        st.session_state['result'] = result
    
    with col2:
        st.header("📊 Results")
        
        if 'result' in st.session_state:
            result = st.session_state['result']
            
            if result['status'] == 'success':
                prediction = result['prediction']
                
                # Low confidence warning
                if prediction['confidence'] < 0.7:
                    st.warning(f"""
                    ⚠️ **Low Confidence Warning ({prediction['confidence']*100:.1f}%)**
                    
                    The model has low confidence in this prediction. This might mean:
                    - The plant species is NOT in the supported list (Apple, Blueberry, Cherry, Corn, Grape)
                    - The image quality is poor
                    - The leaf is not clearly visible
                    
                    **Please only use images of supported plants for accurate results!**
                    """)
                
                # Main prediction box
                is_healthy = prediction['is_healthy']
                box_class = "healthy-box" if is_healthy else "disease-box"
                
                st.markdown(f"""
                <div class="prediction-box {box_class}">
                    <h2>{'✅ Healthy Plant' if is_healthy else '⚠️ Disease Detected'}</h2>
                    <h3>Plant: {prediction['plant']}</h3>
                    <h3>Condition: {prediction['disease']}</h3>
                    <h3>Confidence: {prediction['confidence']*100:.2f}%</h3>
                </div>
                """, unsafe_allow_html=True)
                
                # Confidence meter
                st.progress(prediction['confidence'])
                
                # Disease information
                st.subheader("📖 Information")
                disease_info = get_disease_info(prediction['disease'])
                
                st.markdown(f"""
                <div class="info-box">
                    <h4>Description:</h4>
                    <p>{disease_info['description']}</p>
                    
                    <h4>Symptoms:</h4>
                    <p>{disease_info['symptoms']}</p>
                    
                    <h4>Treatment:</h4>
                    <p>{disease_info['treatment']}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Top predictions
                st.subheader("🎯 Top Predictions")
                for i, pred in enumerate(result['all_predictions'][:5], 1):
                    class_parts = pred['class'].split('___')
                    plant = class_parts[0].replace('_', ' ')
                    disease = class_parts[1].replace('_', ' ')
                    st.write(f"{i}. **{plant}** - {disease}: {pred['confidence']*100:.2f}%")
            
            else:
                st.error(f"❌ Error: {result.get('message', 'Unknown error')}")
        else:
            st.info("👆 Upload an image and click 'Analyze Image' to see results")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>Plant Disease Classification System | Powered by TensorFlow & Streamlit</p>
        <p>Model trained on PlantVillage Dataset</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
