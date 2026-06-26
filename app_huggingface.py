"""
Plant Disease Detection - Hugging Face Spaces Version
Beautiful Dark-themed UI with direct model loading (no Flask backend)
"""

import streamlit as st
from PIL import Image
import numpy as np
import tensorflow as tf
import time

# Page configuration
st.set_page_config(
    page_title="Plant Disease Detector",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Disease Information Database
DISEASE_INFO = {
    "Pepper__bell___Bacterial_spot": {
        "plant": "Pepper",
        "disease": "Bacterial spot",
        "description": "Bacterial spot is caused by several species of Xanthomonas bacteria and affects pepper plants.",
        "symptoms": "Small, dark brown spots with yellow halos on leaves; spots may merge causing leaf death.",
        "treatment": "Apply copper-based bactericides; remove infected plants; avoid overhead watering.",
        "prevention": "Use disease-free seeds; practice crop rotation; maintain proper plant spacing for air circulation."
    },
    "Pepper__bell___healthy": {
        "plant": "Pepper",
        "disease": "healthy",
        "description": "Your pepper plant appears to be healthy with no signs of disease.",
        "symptoms": "No symptoms detected - plant is healthy.",
        "treatment": "No treatment needed. Continue regular care and monitoring.",
        "prevention": "Maintain good growing conditions, proper watering, and regular inspection."
    },
    "Potato___Early_blight": {
        "plant": "Potato",
        "disease": "Early blight",
        "description": "Early blight is a fungal disease caused by Alternaria solani affecting potato plants.",
        "symptoms": "Dark brown spots with concentric rings (target-like); yellowing leaves; premature leaf drop.",
        "treatment": "Apply fungicides containing chlorothalonil or copper; remove infected leaves.",
        "prevention": "Use resistant varieties; practice crop rotation; avoid overhead irrigation; mulch around plants."
    },
    "Potato___Late_blight": {
        "plant": "Potato",
        "disease": "Late blight",
        "description": "Late blight is caused by Phytophthora infestans, the same pathogen that caused the Irish Potato Famine.",
        "symptoms": "Water-soaked spots on leaves; white fungal growth on undersides; rapid plant death; tuber rot.",
        "treatment": "Remove and destroy infected plants; apply fungicides immediately; avoid wet foliage.",
        "prevention": "Plant resistant varieties; ensure good drainage; avoid overhead watering; destroy volunteer plants."
    },
    "Potato___healthy": {
        "plant": "Potato",
        "disease": "healthy",
        "description": "Your potato plant appears to be healthy with no signs of disease.",
        "symptoms": "No symptoms detected - plant is healthy.",
        "treatment": "No treatment needed. Continue regular care and monitoring.",
        "prevention": "Maintain good growing conditions, proper watering, and regular inspection."
    },
    "Tomato_Bacterial_spot": {
        "plant": "Tomato",
        "disease": "Bacterial spot",
        "description": "Bacterial spot is caused by Xanthomonas species and is one of the most devastating diseases of tomatoes.",
        "symptoms": "Small, dark brown spots on leaves and fruit; yellow halos around spots; defoliation.",
        "treatment": "Apply copper-based bactericides; remove infected plants; avoid working with wet plants.",
        "prevention": "Use disease-free transplants; practice crop rotation; avoid overhead irrigation."
    },
    "Tomato_Early_blight": {
        "plant": "Tomato",
        "disease": "Early blight",
        "description": "Early blight is a common fungal disease caused by Alternaria solani.",
        "symptoms": "Dark brown spots with concentric rings; yellowing leaves; spots on stems and fruit.",
        "treatment": "Apply fungicides; remove lower infected leaves; improve air circulation.",
        "prevention": "Mulch plants; water at base; practice crop rotation; use resistant varieties."
    },
    "Tomato_Late_blight": {
        "plant": "Tomato",
        "disease": "Late blight",
        "description": "Late blight is caused by Phytophthora infestans and can destroy entire crops quickly.",
        "symptoms": "Large, dark brown lesions on leaves; white mold on undersides; fruit rot.",
        "treatment": "Remove infected plants immediately; apply fungicides; improve air flow.",
        "prevention": "Choose resistant varieties; avoid overhead watering; ensure proper spacing."
    },
    "Tomato_Leaf_Mold": {
        "plant": "Tomato",
        "disease": "Leaf Mold",
        "description": "Leaf mold is caused by the fungus Passalora fulva and thrives in humid conditions.",
        "symptoms": "Pale green or yellow spots on upper leaf surfaces; olive-green to brown fuzzy growth underneath.",
        "treatment": "Increase air circulation; reduce humidity; apply fungicides if severe.",
        "prevention": "Use resistant varieties; ensure proper ventilation; avoid overhead watering."
    },
    "Tomato_Septoria_leaf_spot": {
        "plant": "Tomato",
        "disease": "Septoria leaf spot",
        "description": "Septoria leaf spot is caused by the fungus Septoria lycopersici.",
        "symptoms": "Small circular spots with gray centers and dark borders; leaves turn yellow and drop.",
        "treatment": "Remove infected leaves; apply fungicides; mulch around plants.",
        "prevention": "Practice crop rotation; avoid overhead watering; space plants properly."
    },
    "Tomato_Spider_mites_Two_spotted_spider_mite": {
        "plant": "Tomato",
        "disease": "Spider mites (Two-spotted spider mite)",
        "description": "Spider mites are tiny arachnids that feed on plant sap.",
        "symptoms": "Fine webbing on leaves; yellow stippling; leaves may turn bronze and drop.",
        "treatment": "Spray with water to dislodge mites; apply insecticidal soap or neem oil.",
        "prevention": "Maintain plant health; encourage beneficial insects; avoid water stress."
    },
    "Tomato__Target_Spot": {
        "plant": "Tomato",
        "disease": "Target Spot",
        "description": "Target spot is caused by the fungus Corynespora cassiicola.",
        "symptoms": "Small brown spots with concentric rings; spots may have a yellow halo.",
        "treatment": "Apply fungicides; remove infected leaves; improve air circulation.",
        "prevention": "Use resistant varieties; practice crop rotation; avoid overhead irrigation."
    },
    "Tomato__Tomato_YellowLeaf__Curl_Virus": {
        "plant": "Tomato",
        "disease": "Yellow Leaf Curl Virus",
        "description": "Yellow Leaf Curl Virus is transmitted by whiteflies and causes severe damage.",
        "symptoms": "Upward curling of leaves; yellowing of leaf margins; stunted plant growth; reduced fruit production.",
        "treatment": "No cure; remove infected plants; control whitefly populations with insecticides.",
        "prevention": "Use virus-free transplants; control whiteflies; use reflective mulches."
    },
    "Tomato__Tomato_mosaic_virus": {
        "plant": "Tomato",
        "disease": "Tomato mosaic virus",
        "description": "Tomato mosaic virus causes mottling and distortion of leaves and fruit.",
        "symptoms": "Mottled light and dark green patterns on leaves; leaf distortion; stunted growth.",
        "treatment": "No cure; remove and destroy infected plants; sanitize tools and hands.",
        "prevention": "Use resistant varieties; avoid tobacco products; sanitize equipment."
    },
    "Tomato_healthy": {
        "plant": "Tomato",
        "disease": "healthy",
        "description": "Your tomato plant appears to be healthy with no signs of disease.",
        "symptoms": "No symptoms detected - plant is healthy.",
        "treatment": "No treatment needed. Continue regular care and monitoring.",
        "prevention": "Maintain good growing conditions, proper watering, and regular inspection."
    }
}

# Load model
@st.cache_resource(show_spinner=False)
def load_model():
    """Load the trained model"""
    try:
        import os
        model_path = 'plant_disease_efficientnet_v2.keras'
        
        # Check if model file exists
        if not os.path.exists(model_path):
            st.error(f"❌ Model file not found: {model_path}")
            st.info("Available files: " + str(os.listdir('.')))
            return None
        
        # Load model
        model = tf.keras.models.load_model(model_path, compile=False)
        return model
    except Exception as e:
        st.error(f"❌ Error loading model: {str(e)}")
        import traceback
        st.code(traceback.format_exc())
        return None

# Preprocess image
def preprocess_image(image):
    """Preprocess image for model prediction"""
    # Resize to 224x224
    img = image.resize((224, 224))
    # Convert to RGB if needed
    if img.mode != 'RGB':
        img = img.convert('RGB')
    # Convert to array
    img_array = np.array(img)
    # Normalize
    img_array = img_array / 255.0
    # Add batch dimension
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

# Get prediction
def predict_disease(model, image):
    """Predict disease from image"""
    # Class names
    class_names = [
        'Pepper__bell___Bacterial_spot',
        'Pepper__bell___healthy',
        'Potato___Early_blight',
        'Potato___Late_blight',
        'Potato___healthy',
        'Tomato_Bacterial_spot',
        'Tomato_Early_blight',
        'Tomato_Late_blight',
        'Tomato_Leaf_Mold',
        'Tomato_Septoria_leaf_spot',
        'Tomato_Spider_mites_Two_spotted_spider_mite',
        'Tomato__Target_Spot',
        'Tomato__Tomato_YellowLeaf__Curl_Virus',
        'Tomato__Tomato_mosaic_virus',
        'Tomato_healthy'
    ]
    
    # Preprocess
    processed_img = preprocess_image(image)
    
    # Predict
    predictions = model.predict(processed_img, verbose=0)
    
    # Get top prediction
    predicted_class_idx = np.argmax(predictions[0])
    confidence = float(predictions[0][predicted_class_idx])
    predicted_class = class_names[predicted_class_idx]
    
    # Get all predictions sorted
    all_predictions = []
    for idx, prob in enumerate(predictions[0]):
        all_predictions.append({
            'class': class_names[idx],
            'confidence': float(prob)
        })
    all_predictions = sorted(all_predictions, key=lambda x: x['confidence'], reverse=True)
    
    return predicted_class, confidence, all_predictions

# Custom CSS
st.markdown("""
<style>
    /* Dark theme */
    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        animation: gradientShift 15s ease infinite;
        background-size: 200% 200%;
    }
    
    @keyframes gradientShift {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Title styling */
    .main-title {
        font-size: 3rem;
        font-weight: 900;
        background: linear-gradient(135deg, #60a5fa 0%, #a78bfa 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 1rem;
        animation: pulse 8s ease-in-out infinite;
    }
    
    /* Card styling */
    .info-card {
        background: rgba(30, 30, 46, 0.8);
        border: 1px solid rgba(96, 165, 250, 0.3);
        border-radius: 1rem;
        padding: 1.5rem;
        margin: 1rem 0;
        backdrop-filter: blur(10px);
    }
    
    /* Result styling */
    .result-healthy {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
        font-size: 1.2rem;
        font-weight: bold;
    }
    
    .result-disease {
        background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
        color: white;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
        font-size: 1.2rem;
        font-weight: bold;
    }
    
    /* Progress bar */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #10b981 0%, #059669 100%);
    }
</style>
""", unsafe_allow_html=True)

# Main app
def main():
    # Title
    st.markdown('<h1 class="main-title">🌿 Plant Disease Detection</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: #cbd5e1; font-size: 1.1rem;">AI-Powered Plant Health Diagnosis</p>', unsafe_allow_html=True)
    
    # Load model with progress indicator
    with st.spinner("🔄 Loading AI model... This may take a minute on first load."):
        model = load_model()
    
    if model is None:
        st.error("⚠️ Failed to load the model. Please check the logs above.")
        st.info("💡 **Tip for Hugging Face:** Make sure the model file is uploaded via Git LFS.")
        return
    
    st.success("✅ Model loaded successfully! Ready to analyze your plants.")
    st.divider()
    
    # Create columns
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<div class="info-card">', unsafe_allow_html=True)
        st.markdown("### 📤 Upload Plant Image")
        
        # File uploader
        uploaded_file = st.file_uploader(
            "Choose an image...",
            type=['jpg', 'jpeg', 'png'],
            help="Upload a clear image of a plant leaf"
        )
        
        if uploaded_file:
            # Display image
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_column_width=True)
            
            # Analyze button
            if st.button("🔍 Analyze Now", use_container_width=True):
                with st.spinner("🤖 AI is analyzing your image..."):
                    # Predict
                    predicted_class, confidence, all_predictions = predict_disease(model, image)
                    
                    # Store in session state
                    st.session_state['result'] = {
                        'predicted_class': predicted_class,
                        'confidence': confidence,
                        'all_predictions': all_predictions
                    }
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="info-card">', unsafe_allow_html=True)
        st.markdown("### 💡 Pro Tips")
        st.markdown("""
        - 📸 Use **clear, well-lit** images
        - 🎯 **Focus on the leaf** with visible symptoms
        - ☀️ Take photos in **natural daylight** when possible
        - 🔍 Ensure the leaf fills most of the frame
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Display results if available
        if 'result' in st.session_state:
            result = st.session_state['result']
            predicted_class = result['predicted_class']
            confidence = result['confidence']
            all_predictions = result['all_predictions']
            
            # Get disease info
            disease_data = DISEASE_INFO.get(predicted_class, {})
            plant = disease_data.get('plant', 'Unknown')
            disease = disease_data.get('disease', 'Unknown')
            is_healthy = 'healthy' in disease.lower()
            
            st.markdown('<div class="info-card">', unsafe_allow_html=True)
            st.markdown("### 📊 Detection Results")
            
            # Status badge
            if is_healthy:
                st.markdown(f'<div class="result-healthy">✅ HEALTHY PLANT</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="result-disease">⚠️ DISEASE DETECTED</div>', unsafe_allow_html=True)
            
            st.markdown(f"**🌱 Plant Type:** {plant}")
            st.markdown(f"**🔬 Condition:** {disease}")
            st.markdown(f"**📈 Confidence:** {confidence*100:.2f}%")
            st.progress(confidence)
            
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Detailed information
            st.markdown('<div class="info-card">', unsafe_allow_html=True)
            st.markdown("### 📖 Detailed Information")
            
            with st.expander("📝 Description", expanded=True):
                st.write(disease_data.get('description', 'No description available.'))
            
            with st.expander("🔍 Symptoms"):
                st.write(disease_data.get('symptoms', 'No symptoms information available.'))
            
            with st.expander("💊 Treatment"):
                st.write(disease_data.get('treatment', 'No treatment information available.'))
            
            with st.expander("🛡️ Prevention"):
                st.write(disease_data.get('prevention', 'No prevention information available.'))
            
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Alternative predictions
            if len(all_predictions) > 1:
                st.markdown('<div class="info-card">', unsafe_allow_html=True)
                st.markdown("### 🔄 Alternative Predictions")
                for i, pred in enumerate(all_predictions[1:6], 1):
                    pred_info = DISEASE_INFO.get(pred['class'], {})
                    pred_plant = pred_info.get('plant', 'Unknown')
                    pred_disease = pred_info.get('disease', 'Unknown')
                    st.markdown(f"{i}. **{pred_plant} - {pred_disease}** ({pred['confidence']*100:.2f}%)")
                st.markdown('</div>', unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #cbd5e1; padding: 2rem 0;">
        <p style="font-size: 1.2rem; font-weight: 600;">🌿 Plant Disease Detection System</p>
        <p style="font-size: 0.9rem;">Powered by EfficientNetV2 | 95.49% Accuracy</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
