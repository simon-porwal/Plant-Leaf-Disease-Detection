"""
Flask Backend API for Plant Disease Classification
Provides REST API endpoints for model predictions
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
import numpy as np
from PIL import Image
import io
import logging
import os
import shutil
from tensorflow.keras.applications.efficientnet import preprocess_input

app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Class names for PlantVillage Dataset (15 classes)
# Actual class order from the trained model
CLASS_NAMES = [
    'Pepper_bell___Bacterial_spot',
    'Pepper_bell___healthy',
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
    'Tomato___Bacterial_spot',
    'Tomato___Early_blight',
    'Tomato___Late_blight',
    'Tomato___Leaf_Mold',
    'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites_Two_spotted_spider_mite',
    'Tomato___Target_Spot',
    'Tomato___Tomato_YellowLeaf_Curl_Virus',
    'Tomato___Tomato_mosaic_virus',
    'Tomato___healthy'
]

# Load the NEW trained model (EfficientNet Transfer Learning)
def resolve_model_path():
    """Find or create the model file path for TensorFlow Keras."""
    base_dir = os.path.dirname(__file__)
    keras_file = os.path.join(base_dir, 'plant_disease_efficientnet_v2.keras')
    zip_file = os.path.join(base_dir, 'plant_disease_efficientnet_v2.keras.zip')

    if os.path.exists(keras_file):
        return keras_file

    if os.path.exists(zip_file):
        logger.info(f"Found zip archive {zip_file}. Copying to {keras_file} for Keras loading.")
        shutil.copy(zip_file, keras_file)
        return keras_file

    return keras_file


MODEL_PATH = resolve_model_path()
try:
    model = tf.keras.models.load_model(MODEL_PATH)
    logger.info("Model loaded successfully!")
    logger.info(f"Model expects {model.output_shape[-1]} classes")
    logger.info(f"Loaded {len(CLASS_NAMES)} class names:")
    for i, name in enumerate(CLASS_NAMES):
        logger.info(f"  Class {i}: {name}")
except Exception as e:
    logger.error(f"Error loading model: {e}")
    model = None

# Image preprocessing parameters
IMG_SIZE = 224  # Adjust based on your model's input size


def preprocess_image(image):
    """Preprocess image for EfficientNet model prediction"""
    try:
        # Resize image to model's expected size
        image = image.resize((IMG_SIZE, IMG_SIZE))
        
        # Convert to array
        image_array = np.array(image)
        
        # Ensure RGB (3 channels)
        if len(image_array.shape) == 2:  # Grayscale
            image_array = np.stack([image_array] * 3, axis=-1)
        elif image_array.shape[2] == 4:  # RGBA
            image_array = image_array[:, :, :3]
        
        # Add batch dimension
        image_array = np.expand_dims(image_array, axis=0)
        
        # Apply EfficientNet preprocessing (ImageNet normalization)
        image_array = preprocess_input(image_array)
        
        return image_array
    except Exception as e:
        logger.error(f"Error preprocessing image: {e}")
        return None


@app.route('/', methods=['GET'])
def home():
    """Health check endpoint"""
    return jsonify({
        'status': 'success',
        'message': 'Plant Disease Classification API is running',
        'model_loaded': model is not None,
        'num_classes': len(CLASS_NAMES)
    })


@app.route('/predict', methods=['POST'])
def predict():
    """Endpoint for plant disease prediction"""
    try:
        # Check if model is loaded
        if model is None:
            return jsonify({
                'status': 'error',
                'message': 'Model not loaded'
            }), 500

        # Check if image is in request
        if 'file' not in request.files:
            return jsonify({
                'status': 'error',
                'message': 'No file provided'
            }), 400

        file = request.files['file']
        
        # Check if file is selected
        if file.filename == '':
            return jsonify({
                'status': 'error',
                'message': 'No file selected'
            }), 400

        # Read and preprocess image
        image_bytes = file.read()
        image = Image.open(io.BytesIO(image_bytes))
        
        # Convert to RGB if necessary
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Preprocess
        processed_image = preprocess_image(image)
        
        if processed_image is None:
            return jsonify({
                'status': 'error',
                'message': 'Error processing image'
            }), 500

        # Make prediction
        predictions = model.predict(processed_image)
        predicted_class_idx = np.argmax(predictions[0])
        confidence = float(predictions[0][predicted_class_idx])
        
        # Debug logging
        logger.info(f"Predicted class index: {predicted_class_idx}")
        logger.info(f"Confidence: {confidence:.4f}")
        logger.info(f"Top 3 predictions:")
        top_3_indices = np.argsort(predictions[0])[::-1][:3]
        for i, idx in enumerate(top_3_indices, 1):
            logger.info(f"  {i}. Index {idx}: {CLASS_NAMES[idx]} = {predictions[0][idx]:.4f}")
        
        # Get all predictions sorted by confidence
        all_predictions = []
        for idx, prob in enumerate(predictions[0]):
            all_predictions.append({
                'class': CLASS_NAMES[idx],
                'confidence': float(prob)
            })
        all_predictions.sort(key=lambda x: x['confidence'], reverse=True)

        # Parse predicted class
        predicted_class = CLASS_NAMES[predicted_class_idx]
        plant_name = predicted_class.split('___')[0].replace('_', ' ')
        disease_name = predicted_class.split('___')[1].replace('_', ' ')

        return jsonify({
            'status': 'success',
            'prediction': {
                'class': predicted_class,
                'plant': plant_name,
                'disease': disease_name,
                'confidence': confidence,
                'is_healthy': 'healthy' in disease_name.lower()
            },
            'all_predictions': all_predictions[:5]  # Top 5 predictions
        })

    except Exception as e:
        logger.error(f"Prediction error: {e}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/classes', methods=['GET'])
def get_classes():
    """Get all available classes"""
    return jsonify({
        'status': 'success',
        'classes': CLASS_NAMES,
        'total': len(CLASS_NAMES)
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
