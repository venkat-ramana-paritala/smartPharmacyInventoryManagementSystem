# SmartPharmacy 💊

An intelligent pharmacy management system that tracks medicine inventories, alerts users of near-expiry/low-stock items via automated emails, and integrates a local AI Assistant chatbot for inventory Q&A.

## 📂 Project Structure

This workspace is structured as a multi-tier monorepo:

*   **`code-frontend/`**: The client-side dashboard UI built with **React**, featuring modern data visualization, authorization panels, inventory lists, and a floating interactive **AI Chatbot** widget.
*   **`code-backend/`**: Operational **Node.js/Express** backend storing user data and inventory records in **MongoDB Atlas** database, handling user authentications and XLS imports.
*   **`backend-python/`**: Local AI intelligence middleware built with **FastAPI** which integrates with a local running **Ollama** model and triggers stock checks, low stock reports, and predictive sales email dispatching.

---

## 🛠 Tech Stack

*   **Frontend**: React, CSS3, Axios
*   **Backend**: Node.js, Express, Multer, xlsx parser, MongoDB & Mongoose
*   **AI Microservice**: Python, FastAPI, Requests, Uvicorn, Local Ollama (`phi3` model default)
*   **Mail service**: SMTPLib email alert dispatcher

---

## 🚀 Quick Start Guide

Open three terminal sessions to run the application components:

### 1. Database & REST API (Node.js)
```bash
cd code-backend
npm install
# Ensure .env is populated with MONGO_URI
npm start
```
*Port: 5001*

### 2. AI Assistant (Python)
Ensure [Ollama](https://ollama.com) is running locally and the model is pulled (`ollama pull phi3`).
```bash
cd backend-python
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```
*Port: 8000*

### 3. Client Dashboard (React)
```bash
cd code-frontend
npm install
npm start
```
*Port: 3000*

---

## 🤖 Chatbot Troubleshooting

If you send messages in the chatbot and receive:
`⚠️ AI model 'phi3' is not installed in Ollama`

Run this command in any terminal to download the language model:
```bash
ollama pull phi3
```
*You can configure the active model name or Ollama host inside the [backend-python/.env](file:///c:/Users/parit/OneDrive/Desktop/smartPharmacy/backend-python/.env) file.*

For a full breakdown of the application workflow and detailed folder responsibilities, please review [system_walkthrough.md](file:///C:/Users/parit/.gemini/antigravity-ide/brain/4c0c78df-52f7-4838-8a4d-2bc81ceee9e1/system_walkthrough.md).
