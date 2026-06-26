---
title: Plant Disease Detection
emoji: 🌿
colorFrom: green
colorTo: blue
sdk: docker
pinned: false
license: mit
---

# 🌿 Plant Disease Detection System

An AI-powered web application for detecting diseases in plant leaves using deep learning. This system can identify diseases in Pepper, Potato, and Tomato plants with **95.49% validation accuracy**.

## 🎯 Features

- **High Accuracy**: 95.49% validation accuracy using EfficientNetV2
- **Multi-Plant Support**: Detects diseases in Pepper, Potato, and Tomato plants
- **Real-time Detection**: Instant AI-powered disease diagnosis
- **Detailed Information**: Provides symptoms, treatment, and prevention tips
- **Modern UI**: Beautiful dark-themed interface with smooth animations
- **Mobile Friendly**: Responsive design works on all devices

## 🌱 Supported Plants & Diseases

### Pepper (Bell Pepper)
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

## 🚀 How to Use

1. **Upload Image**: Click on the upload area and select a clear image of a plant leaf
2. **Analyze**: Click the "🔍 Analyze Now" button
3. **View Results**: Get instant diagnosis with confidence scores
4. **Read Details**: Expand sections to learn about symptoms, treatment, and prevention

## 💡 Tips for Best Results

- 📸 Use clear, well-lit images
- 🎯 Focus on the leaf with visible symptoms
- ☀️ Take photos in natural daylight when possible
- 🔍 Ensure the leaf fills most of the frame
- 📏 Use high-resolution images

## 🤖 Model Information

- **Architecture**: EfficientNetV2B0 (Transfer Learning)
- **Framework**: TensorFlow/Keras
- **Input Size**: 224x224 RGB images
- **Classes**: 15 disease categories
- **Validation Accuracy**: 95.49%
- **Dataset**: PlantVillage Dataset

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Deep Learning**: TensorFlow/Keras
- **Model**: EfficientNetV2 (Transfer Learning)
- **Image Processing**: Pillow, NumPy

## ⚠️ Important Notes

- This tool is designed for **educational and research purposes**
- Always consult with agricultural experts for professional diagnosis
- The model works best with images similar to the training dataset
- Low confidence scores indicate uncertain predictions

## 📊 Performance

- Training Accuracy: ~96-98%
- Validation Accuracy: 95.49%
- Inference Time: 1-3 seconds per image

## 🔬 How It Works

1. **Image Upload**: User uploads a plant leaf image
2. **Preprocessing**: Image is resized to 224×224 and normalized
3. **Prediction**: EfficientNetV2 model analyzes the image
4. **Results**: System returns disease classification with confidence scores
5. **Information**: Detailed disease information is displayed

## 📝 Disease Information Included

For each detected disease, the app provides:
- ✅ **Description**: What the disease is
- 🔍 **Symptoms**: How to identify it
- 💊 **Treatment**: How to treat affected plants
- 🛡️ **Prevention**: How to prevent future occurrences

## 🌐 Try It Out

Visit the app and upload a plant leaf image to get started!

## 📄 License

MIT License - Free to use for educational and research purposes

## 🙏 Acknowledgments

- **PlantVillage Dataset** for training data
- **TensorFlow Team** for the deep learning framework
- **Streamlit** for the amazing web framework
- **Google Research** for EfficientNetV2 architecture

---

**Made with ❤️ for plant health monitoring**
