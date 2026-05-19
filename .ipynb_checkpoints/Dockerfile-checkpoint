# ======================================
# BASE IMAGE
# ======================================

FROM python:3.12-slim


# ======================================
# WORK DIRECTORY
# ======================================

WORKDIR /app


# ======================================
# INSTALL SYSTEM DEPENDENCIES
# ======================================

RUN apt-get update && apt-get install -y \
    build-essential \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*


# ======================================
# COPY REQUIREMENTS FIRST
# ======================================

COPY requirements.txt .


# ======================================
# UPGRADE PIP
# ======================================

RUN pip install --upgrade pip


# ======================================
# INSTALL CPU VERSION OF PYTORCH
# ======================================

RUN pip install --no-cache-dir \
    torch==2.2.2+cpu \
    torchvision==0.17.2+cpu \
    torchaudio==2.2.2+cpu \
    --index-url https://download.pytorch.org/whl/cpu


# ======================================
# INSTALL OTHER REQUIREMENTS
# ======================================

RUN pip install --default-timeout=1000 --no-cache-dir -r requirements.txt


# ======================================
# COPY PROJECT FILES
# ======================================

COPY . .


# ======================================
# EXPOSE PORT
# ======================================

EXPOSE 8501


# ======================================
# START STREAMLIT
# ======================================

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]