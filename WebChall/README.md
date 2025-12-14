# Parent Support AI

A web application that analyzes child-bot conversations and generates personalized parenting advice using AI.

## Features

- 🔐 Secure login page for parents
- 🤖 AI-powered conversation analysis
- 📊 Child behavior summarization
- 💡 Personalized parenting advice
- 📚 Book and article recommendations

## Project Structure

```
model2/
├── backend/
│   ├── app.py              # Flask API server
│   └── requirements.txt    # Python dependencies
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/
│   │   │   ├── Login.js
│   │   │   ├── Login.css
│   │   │   ├── Dashboard.js
│   │   │   └── Dashboard.css
│   │   ├── App.js
│   │   ├── App.css
│   │   ├── index.js
│   │   └── index.css
│   └── package.json
├── support_parent.py       # Original CLI script
└── README.md
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend folder:
   ```bash
   cd backend
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Flask server:
   ```bash
   python app.py
   ```
   The backend will run on `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend folder:
   ```bash
   cd frontend
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

3. Start the React development server:
   ```bash
   npm start
   ```
   The frontend will run on `http://localhost:3000`

## Usage

1. Open your browser and go to `http://localhost:3000`

2. Login with demo credentials:
   - Email: `parent@example.com`
   - Password: `password123`

3. The dashboard will automatically generate personalized parenting advice based on an example child-bot conversation

4. Click "Generate New Advice" to refresh the advice

## API Endpoints

- `POST /api/login` - Authenticate parent user
- `POST /api/generate-advice` - Generate parenting advice from conversation

## Technologies Used

- **Frontend**: React, Axios
- **Backend**: Flask, Flask-CORS
- **AI**: OpenRouter API (GPT-OSS-120B)
- **Styling**: Custom CSS

## Demo Credentials

- Email: parent@example.com
- Password: password123
