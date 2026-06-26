FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py .
COPY streamlit_app.py .
COPY plant_disease_efficientnet_v2.keras .

# Verify files are copied
RUN ls -lh && echo "Model file size:" && du -h plant_disease_efficientnet_v2.keras

# Expose port 7860 for Hugging Face Spaces
EXPOSE 7860

# Create startup script
RUN echo '#!/bin/bash\n\
python app.py &\n\
sleep 5\n\
streamlit run streamlit_app.py --server.port=7860 --server.address=0.0.0.0 --server.enableCORS=false --server.enableXsrfProtection=false\n\
' > /app/start.sh && chmod +x /app/start.sh

# Run both Flask and Streamlit
CMD ["/bin/bash", "/app/start.sh"]
