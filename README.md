# 🌿 Plant Disease Classification Web Application

A comprehensive web application for detecting plant diseases using deep learning. This application uses a Convolutional Neural Network (CNN) trained on the PlantVillage Dataset to classify plant leaf images into 15 different categories.

## 📋 Features

- **AI-Powered Detection**: CNN model trained on PlantVillage Dataset
- **Multi-Plant Support**: Detects diseases in Apple, Blueberry, Cherry, Corn, and Grape plants
- **User-Friendly Interface**: Clean and intuitive Streamlit frontend
- **RESTful API**: Flask backend for easy integration
- **Detailed Information**: Provides disease descriptions, symptoms, and treatment recommendations
- **Confidence Scores**: Shows prediction confidence and top-5 alternatives

## 🎯 Supported Plants & Diseases

### Pepper/Bell Pepper
- Bacterial Spot
- Healthy

### Potato
- Early Blight
- Late Blight
- Healthy

### Tomato
- Bacterial Spot
- Early Blight
- Late Blight
- Leaf Mold
- Septoria Leaf Spot
- Spider Mites (Two-spotted Spider Mite)
- Target Spot
- Yellow Leaf Curl Virus
- Tomato Mosaic Virus
- Healthy

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Virtual environment (recommended)

### Installation

1. **Clone or navigate to the project directory**
   ```powershell
   cd c:\Users\VERRIL\Desktop\plant_village_app
   ```

2. **Create a virtual environment (recommended)**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

## 🏃‍♂️ Running the Application

You need to run both the backend and frontend simultaneously.

### Step 1: Start the Flask Backend

Open a terminal and run:

```powershell
python app.py
```

The Flask API will start on `http://localhost:5000`

**Expected output:**
```
Model loaded successfully!
 * Running on http://0.0.0.0:5000
```

### Step 2: Start the Streamlit Frontend

Open a **new terminal** and run:

```powershell
streamlit run streamlit_app.py
```

The Streamlit app will open automatically in your browser at `http://localhost:8501`

## 📖 Usage

1. **Access the Application**
   - Open your browser and go to `http://localhost:8501`

2. **Upload an Image**
   - Click on "Browse files" or drag and drop a plant leaf image
   - Supported formats: JPG, JPEG, PNG

3. **Analyze**
   - Click the "🔍 Analyze Image" button
   - Wait for the prediction results

4. **View Results**
   - See the detected disease/health status
   - Check the confidence score
   - Read detailed information about symptoms and treatment
   - View top-5 alternative predictions

## 🔧 API Endpoints

### GET `/`
Health check endpoint

**Response:**
```json
{
    "status": "success",
    "message": "Plant Disease Classification API is running",
    "model_loaded": true,
    "num_classes": 15
}
```

### POST `/predict`
Predict disease from uploaded image

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Body: file (image file)

**Response:**
```json
{
    "status": "success",
    "prediction": {
        "class": "Apple___Apple_scab",
        "plant": "Apple",
        "disease": "Apple scab",
        "confidence": 0.95,
        "is_healthy": false
    },
    "all_predictions": [...]
}
```

### GET `/classes`
Get all available classes

**Response:**
```json
{
    "status": "success",
    "classes": [...],
    "total": 15
}
```

## 📁 Project Structure

```
plant_village_app/
│
├── app.py                      # Flask backend API
├── streamlit_app.py            # Streamlit frontend
├── utils.py                    # Utility functions and disease database
├── requirements.txt            # Python dependencies
├── plant_disease_cnn_model.keras  # Trained CNN model
└── README.md                   # This file
```

## 🛠️ Technology Stack

### Backend
- **Flask**: Lightweight web framework for the API
- **TensorFlow/Keras**: Deep learning framework for model inference
- **Flask-CORS**: Handle Cross-Origin Resource Sharing

### Frontend
- **Streamlit**: Interactive web framework for data applications
- **Pillow**: Image processing
- **Requests**: HTTP library for API communication

### Model
- **CNN Architecture**: Convolutional Neural Network
- **Dataset**: PlantVillage Dataset
- **Classes**: 15 different plant disease categories

## 🔍 How It Works

1. **Image Upload**: User uploads a plant leaf image through the Streamlit interface
2. **API Request**: Frontend sends the image to the Flask backend via POST request
3. **Preprocessing**: Image is resized to 224x224 and normalized
4. **Prediction**: CNN model processes the image and outputs class probabilities
5. **Response**: Backend returns prediction with confidence scores
6. **Display**: Frontend shows results with detailed disease information

## 🎨 Features Breakdown

### Frontend (Streamlit)
- Clean, responsive UI with custom CSS styling
- Real-time API status monitoring
- Image upload with preview
- Progress indicators
- Detailed results display with color-coded health status
- Disease information cards
- Top-5 predictions visualization

### Backend (Flask)
- RESTful API design
- Error handling and validation
- Logging for debugging
- CORS enabled for cross-origin requests
- Efficient image preprocessing
- Fast model inference

## 📊 Model Information

- **Input Size**: 224x224 RGB images
- **Architecture**: Convolutional Neural Network (CNN)
- **Training Dataset**: PlantVillage Dataset
- **Number of Classes**: 15
- **Output**: Softmax probabilities for each class

## 🐛 Troubleshooting

### Backend not starting
- Ensure the model file `plant_disease_cnn_model.keras` exists
- Check if port 5000 is available
- Verify all dependencies are installed

### Frontend shows API error
- Make sure the Flask backend is running first
- Check if backend is accessible at `http://localhost:5000`
- Verify firewall settings

### Low prediction confidence
- Ensure image is clear and well-lit
- Image should show the leaf clearly
- Try different angles or images

### Model loading error
- Verify TensorFlow installation: `pip install tensorflow --upgrade`
- Check model file integrity
- Ensure sufficient memory available

### ⚠️ Predictions are Wrong for External Images

**This is a known limitation!** The model works well on training data but may give incorrect predictions for images from Google or other sources.

**Why?** The model was trained on specific images and may not generalize well to:
- Different lighting conditions
- Different backgrounds
- Different camera quality
- Different leaf angles

**Solutions:**
1. **Use images similar to training data** for best results
2. **Check confidence scores** - low confidence means uncertain prediction
3. **See `MODEL_PERFORMANCE_NOTES.md`** for detailed explanation and solutions
4. **Long-term**: Retrain the model with more diverse data and data augmentation

**For developers:** To improve the model's generalization, see the detailed guide in `MODEL_PERFORMANCE_NOTES.md`

## 🔒 Security Notes

- This is a development version; add authentication for production use
- Validate and sanitize all file uploads
- Implement rate limiting for API endpoints
- Use HTTPS in production

## 📝 Future Enhancements

- [ ] Add more plant species and diseases
- [ ] Implement batch image processing
- [ ] Add user authentication
- [ ] Store prediction history
- [ ] Export results as PDF reports
- [ ] Mobile app version
- [ ] Real-time camera capture
- [ ] Multi-language support

## 📄 License

This project is created for educational and research purposes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📧 Support

For issues and questions, please create an issue in the repository.

## 🙏 Acknowledgments

- PlantVillage Dataset for training data
- TensorFlow team for the deep learning framework
- Streamlit for the amazing frontend framework
- Flask for the lightweight backend framework

---

**Made with ❤️ for plant health monitoring**
