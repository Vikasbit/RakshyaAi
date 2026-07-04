# Rakshya AI

Rakshya AI is an AI-powered volunteer coordination platform that helps NGOs efficiently match volunteers to tasks based on skills, location, and availability. Built with Flask, Firebase, and Google Gemini AI, it enables real-time task management, smart recommendations, and scalable disaster response support.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Configuration](#configuration)
- [Project Structure](#project-structure)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

- **Smart Volunteer Matching**: AI-powered matching system that pairs volunteers with tasks based on skills, location, and availability
- **Real-time Task Management**: Create, update, and track tasks in real-time
- **Google Gemini AI Integration**: Intelligent recommendations and task analysis using cutting-edge AI
- **Firebase Backend**: Scalable cloud infrastructure for reliable data storage
- **NGO Dashboard**: Comprehensive interface for managing volunteers and tasks
- **Location-based Search**: Find volunteers and tasks based on geographic proximity
- **Availability Tracking**: Track volunteer availability and schedule management
- **Disaster Response Support**: Optimized for emergency coordination and rapid deployment

## 🛠️ Tech Stack

- **Backend**: Python (53.3%)
- **Frontend**: HTML (46.7%)
- **Framework**: Flask
- **Database**: Firebase
- **AI/ML**: Google Gemini AI
- **Cloud**: Firebase Cloud Services

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Node.js (optional, for frontend dependencies)
- Firebase account
- Google Gemini API key
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Vikasbit/RakshyaAi.git
   cd RakshyaAi
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Configuration

1. **Set up Firebase**
   - Create a Firebase project at [Firebase Console](https://console.firebase.google.com)
   - Download your service account key
   - Place it in the project directory as `serviceAccountKey.json`

2. **Configure environment variables**
   Create a `.env` file in the root directory:
   ```
   FLASK_ENV=development
   FLASK_DEBUG=True
   GOOGLE_GEMINI_API_KEY=your_api_key_here
   FIREBASE_PROJECT_ID=your_firebase_project_id
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

   The application will be available at `http://localhost:5000`

## 📁 Project Structure

```
RakshyaAi/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── serviceAccountKey.json # Firebase credentials (add this)
├── .env                  # Environment variables (add this)
├── static/               # Static files (CSS, JS, images)
├── templates/            # HTML templates
├── models/               # Database models
├── routes/               # Flask route handlers
├── services/             # Business logic and services
└── utils/                # Utility functions
```

## 💻 Usage

### For NGO Administrators

1. **Register Your Organization**: Create an account and register your NGO
2. **Create Tasks**: Post volunteer tasks with required skills and locations
3. **View Matches**: Receive AI-powered volunteer recommendations
4. **Manage Volunteers**: Track volunteer profiles and assignments
5. **Monitor Progress**: Real-time updates on task completion

### For Volunteers

1. **Create Profile**: Set up your volunteer profile with skills and availability
2. **Discover Tasks**: Browse and filter available volunteer opportunities
3. **Get Recommendations**: Receive personalized task recommendations
4. **Accept Tasks**: Join tasks that match your interests and schedule
5. **Track Activity**: Monitor your volunteer contributions

## 📡 API Endpoints

### Volunteers
- `GET /api/volunteers` - List all volunteers
- `POST /api/volunteers` - Create a new volunteer
- `GET /api/volunteers/<id>` - Get volunteer details
- `PUT /api/volunteers/<id>` - Update volunteer profile

### Tasks
- `GET /api/tasks` - List all tasks
- `POST /api/tasks` - Create a new task
- `GET /api/tasks/<id>` - Get task details
- `PUT /api/tasks/<id>` - Update task
- `DELETE /api/tasks/<id>` - Delete task

### Matching
- `POST /api/match` - Get AI-powered volunteer matches for a task
- `GET /api/recommendations/<volunteer_id>` - Get task recommendations for a volunteer

### Organizations
- `GET /api/organizations` - List organizations
- `POST /api/organizations` - Register new organization
- `GET /api/organizations/<id>` - Get organization details

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Code Style

- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Write tests for new features

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Google Gemini AI for intelligent matching algorithms
- Firebase for scalable cloud infrastructure
- Flask for the robust web framework
- All volunteers and NGO partners contributing to disaster relief efforts

## 📧 Contact

For questions or support, please reach out to:
- **Repository Owner**: Vikasbit
- **GitHub**: [@Vikasbit](https://github.com/Vikasbit)

---

**Built with ❤️ for social impact and disaster relief coordination**
