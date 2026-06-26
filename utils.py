"""
Utility functions for the Plant Disease Classification application
"""

import tensorflow as tf
import numpy as np
from PIL import Image


class PlantDiseaseClassifier:
    """Class to handle model loading and predictions"""
    
    def __init__(self, model_path):
        self.model_path = model_path
        self.model = None
        self.class_names = [
            'Apple___Apple_scab',
            'Apple___Black_rot',
            'Apple___Cedar_apple_rust',
            'Apple___healthy',
            'Blueberry___healthy',
            'Cherry_(including_sour)___Powdery_mildew',
            'Cherry_(including_sour)___healthy',
            'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot',
            'Corn_(maize)___Common_rust_',
            'Corn_(maize)___Northern_Leaf_Blight',
            'Corn_(maize)___healthy',
            'Grape___Black_rot',
            'Grape___Esca_(Black_Measles)',
            'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
            'Grape___healthy'
        ]
        self.img_size = 224
        
    def load_model(self):
        """Load the trained model"""
        try:
            self.model = tf.keras.models.load_model(self.model_path)
            print(f"Model loaded successfully from {self.model_path}")
            return True
        except Exception as e:
            print(f"Error loading model: {e}")
            return False
    
    def preprocess_image(self, image):
        """Preprocess image for prediction"""
        if isinstance(image, str):
            # If image is a file path
            image = Image.open(image)
        
        # Convert to RGB if necessary
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Resize
        image = image.resize((self.img_size, self.img_size))
        
        # Convert to array and normalize
        image_array = np.array(image) / 255.0
        
        # Add batch dimension
        image_array = np.expand_dims(image_array, axis=0)
        
        return image_array
    
    def predict(self, image):
        """Make prediction on an image"""
        if self.model is None:
            raise ValueError("Model not loaded. Call load_model() first.")
        
        # Preprocess image
        processed_image = self.preprocess_image(image)
        
        # Make prediction
        predictions = self.model.predict(processed_image)
        
        # Get predicted class
        predicted_class_idx = np.argmax(predictions[0])
        confidence = float(predictions[0][predicted_class_idx])
        predicted_class = self.class_names[predicted_class_idx]
        
        # Parse class name
        parts = predicted_class.split('___')
        plant_name = parts[0].replace('_', ' ')
        disease_name = parts[1].replace('_', ' ')
        
        return {
            'class': predicted_class,
            'plant': plant_name,
            'disease': disease_name,
            'confidence': confidence,
            'is_healthy': 'healthy' in disease_name.lower(),
            'all_predictions': self._get_all_predictions(predictions[0])
        }
    
    def _get_all_predictions(self, predictions):
        """Get all predictions sorted by confidence"""
        all_preds = []
        for idx, prob in enumerate(predictions):
            all_preds.append({
                'class': self.class_names[idx],
                'confidence': float(prob)
            })
        all_preds.sort(key=lambda x: x['confidence'], reverse=True)
        return all_preds


# Disease information database
DISEASE_DATABASE = {
    'Apple___Apple_scab': {
        'plant': 'Apple',
        'disease': 'Apple Scab',
        'severity': 'Moderate to Severe',
        'description': 'A fungal disease caused by Venturia inaequalis affecting apple trees.',
        'symptoms': [
            'Olive-green or brown spots on leaves',
            'Scabby lesions on fruit',
            'Premature leaf drop',
            'Reduced fruit quality'
        ],
        'treatment': [
            'Apply fungicides preventatively in spring',
            'Remove and destroy infected leaves',
            'Ensure good air circulation through pruning',
            'Plant resistant varieties'
        ],
        'prevention': [
            'Remove fallen leaves in autumn',
            'Avoid overhead watering',
            'Maintain tree spacing for air circulation'
        ]
    },
    'Apple___Black_rot': {
        'plant': 'Apple',
        'disease': 'Black Rot',
        'severity': 'Severe',
        'description': 'A fungal disease affecting apples, causing fruit rot and leaf spots.',
        'symptoms': [
            'Brown spots with purple margins on leaves',
            'Fruit rot with concentric rings',
            'Mummified fruit',
            'Cankers on branches'
        ],
        'treatment': [
            'Remove infected fruit and leaves',
            'Prune out cankers on limbs',
            'Apply appropriate fungicides',
            'Destroy mummified fruit'
        ],
        'prevention': [
            'Good sanitation practices',
            'Regular pruning',
            'Avoid tree stress'
        ]
    },
    'Apple___Cedar_apple_rust': {
        'plant': 'Apple',
        'disease': 'Cedar Apple Rust',
        'severity': 'Moderate',
        'description': 'A fungal disease requiring both cedar and apple trees to complete its lifecycle.',
        'symptoms': [
            'Yellow-orange spots on upper leaf surface',
            'Raised spots with small black dots',
            'Premature defoliation',
            'Reduced fruit quality'
        ],
        'treatment': [
            'Apply fungicides in spring',
            'Remove nearby cedar trees if possible',
            'Use resistant apple varieties',
            'Remove infected leaves'
        ],
        'prevention': [
            'Plant resistant varieties',
            'Avoid planting near cedar trees',
            'Monitor regularly during spring'
        ]
    },
    'Apple___healthy': {
        'plant': 'Apple',
        'disease': 'Healthy',
        'severity': 'None',
        'description': 'The apple plant appears healthy with no visible disease symptoms.',
        'symptoms': ['No disease symptoms observed'],
        'treatment': ['Continue regular plant care and monitoring'],
        'prevention': ['Maintain good agricultural practices']
    },
    # Add more disease information as needed
}


def get_disease_details(class_name):
    """Get detailed information about a disease"""
    if class_name in DISEASE_DATABASE:
        return DISEASE_DATABASE[class_name]
    
    # Parse class name if not in database
    parts = class_name.split('___')
    plant_name = parts[0].replace('_', ' ')
    disease_name = parts[1].replace('_', ' ')
    
    return {
        'plant': plant_name,
        'disease': disease_name,
        'severity': 'Unknown',
        'description': f'Information about {disease_name} in {plant_name}.',
        'symptoms': ['Consult agricultural resources for specific symptoms'],
        'treatment': ['Consult with a plant pathologist or agricultural extension service'],
        'prevention': ['Follow general plant health practices']
    }
