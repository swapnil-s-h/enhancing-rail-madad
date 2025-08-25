# **🚆 Enhancing Rail Madad with AI-powered Complaint Management**

## **📌 Overview**

This project addresses **Problem Statement ID: 179** from **Smart India Hackathon (SIH) 2024**:

**Title:** Enhancing Rail Madad with AI-powered Complaint Management

**Background:**

Rail Madad is an essential platform for passengers to report issues and seek assistance during train journeys. The existing process depends heavily on manual complaint registration, which introduces delays and inefficiencies. The challenge is to leverage **Artificial Intelligence (AI)** to streamline complaint management, particularly when passengers share **images, videos, or audio recordings** instead of text-based complaints.

## **🎯 Problem Statement**

- Manual categorization and routing of complaints lead to delays.
- Handling **image, video, and audio-based complaints** is inefficient.
- Need for **automation** in:
  - Categorization of complaints using AI.
  - Prioritization based on severity.
  - Smart routing to the correct department.
- Enhanced **user experience** through intelligent automation.

## **✅ Our Solution**

We built an **AI-powered complaint management system** with the following key features:

### **1. Complaint Categorization (Image-based)**

- Our model classifies complaints into **4 categories**:
  - **Cleaning:** Unclean toilets, basins, etc.
  - **Garbage:** Trash like wrappers, bottles in trains/stations.
  - **Electrical:** Non-working sockets, fans, lights.
  - **Damage:** Broken windows, torn seats, damaged equipment.

### **2. Chatbot Interface**

- Integrated **FastAPI-based chatbot** for complaint submission.
- Accepts **text, image, and audio inputs**.
- **Image classification works fully**, while **audio processing using Whisper** is partially implemented (speech-to-text not fully integrated yet).

### **3. AI Components**

- **PyTorch-based image classification model** trained on a custom dataset.
- **Whisper** for speech-to-text (for audio complaints, partially implemented).
- **Transformers** for potential NLP integration in the future.
- **OCR, sentiment analysis, and predictive maintenance** planned for future iterations.

## **📊 Why Only 4 Categories?**

Indian Railways has **numerous departments and sub-departments**.

(Example: **Safety, Electrical, Civil, Mechanical, Signaling, Medical, Commercial**, etc. There are **30+ departments and hundreds of sub-departments** under Indian Railways administration.)

Since datasets for all categories were unavailable, we **created our own dataset** for the 4 most common complaint types listed above.

## **🏗 Development Context**

We developed this project as part of our **EDAI (Engineering, Design and Innovation)** subject.

**Team Members (Vishwakarma Institute of Technology, Pune):**

- Tejas Desale
- Tejas Deshmukh
- Shreya Dhaytonde
- Shreya Damkondwar
- Swapnil Hajare

## **🔑 Features Implemented**

✔ AI-based image classification for complaint categorization

✔ Chatbot interface for complaint submission

✔ MySQL integration for complaint storage

✔ Whisper integration for future audio support

✔ Secure authentication using passlib

✔ APIs built with **FastAPI**

## **🛠 Tech Stack**

- **Backend:** FastAPI, Uvicorn
- **AI Models:** PyTorch, Transformers, Whisper
- **Database:** MySQL
- **Other Tools:** OpenCV, TensorFlow (for future integrations), Label Studio (for dataset labeling)

## **🚀 How to Run Locally**

### **✅ Prerequisites**

- Python **3.9.13**
- Git
- MySQL installed and running

### **✅ Steps**

1. **Clone the repository**

2. **Create a virtual environment (Python 3.9):**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # For Windows (PowerShell: .\venv\Scripts\Activate.ps1)
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the FastAPI server:**
   Navigate to the app directory and run:
   ```bash
   cd app
   python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

### **✅ Access the application**

- API Docs: http://localhost:8000/docs
- Frontend Web Interface: start **frontend\login.html** with valid user/admin credentials. If user has not created account yet, he will have to register first.
- Admin credentials are:

1. **Username**: cleaningAdmin  
   **Password**: cleaning@123

2. **Username**: garbageAdmin  
   **Password**: garbage@123

3. **Username**: electricalAdmin  
   **Password**: electrical@123

4. **Username**: damageAdmin  
   **Password**: damage@123

## **🔮 Future Scope**

- Full integration of **audio and video complaints**.
- Advanced **OCR for text extraction** from images.
- **Sentiment analysis** for better prioritization.
- **Predictive maintenance** using ML models.
- Full-scale **integration with official Rail Madad system**.