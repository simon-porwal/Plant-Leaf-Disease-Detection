# Script to start both Flask backend and Streamlit frontend
# Save this file and run it with: python run_app.py

import subprocess
import sys
import os
import time
import webbrowser

def start_flask():
    """Start Flask backend"""
    print("🚀 Starting Flask Backend...")
    flask_process = subprocess.Popen(
        [sys.executable, "app.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    return flask_process

def start_streamlit():
    """Start Streamlit frontend"""
    print("🚀 Starting Streamlit Frontend...")
    streamlit_process = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", "streamlit_app.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    return streamlit_process

def main():
    print("=" * 60)
    print("🌿 Plant Disease Classification Application")
    print("=" * 60)
    
    # Check if model exists
    model_candidates = [
        "plant_disease_efficientnet_v2.keras",
        "plant_disease_efficientnet_v2.keras.zip",
    ]
    if not any(os.path.exists(candidate) for candidate in model_candidates):
        print("❌ Error: Model file 'plant_disease_efficientnet_v2.keras' not found!")
        print("Please ensure the model file or its .zip archive is in the current directory.")
        sys.exit(1)
    
    try:
        # Start Flask
        flask_proc = start_flask()
        print("✅ Flask backend started on http://localhost:5000")
        
        # Wait a bit for Flask to start
        time.sleep(3)
        
        # Start Streamlit
        streamlit_proc = start_streamlit()
        print("✅ Streamlit frontend started on http://localhost:8501")
        
        print("\n" + "=" * 60)
        print("✨ Application is running!")
        print("=" * 60)
        print("📱 Open your browser and go to: http://localhost:8501")
        print("\n💡 Press Ctrl+C to stop both servers")
        print("=" * 60)
        
        # Wait a bit then open browser
        time.sleep(2)
        webbrowser.open("http://localhost:8501")
        
        # Keep running
        flask_proc.wait()
        streamlit_proc.wait()
        
    except KeyboardInterrupt:
        print("\n\n🛑 Stopping servers...")
        flask_proc.terminate()
        streamlit_proc.terminate()
        print("✅ Application stopped successfully!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
