# 🌱 GrowCycle

**Personal Productivity Tracking & Growth System**
A comprehensive web application that helps users create, track, and optimize their personal productivity systems with advanced analytics, notifications, and a digital whiteboard.

## 🎯 **Features**

### **Core Functionality**

- ✅ **Multiple Systems** - Create and manage different productivity systems
- ✅ **Timetable Interface** - Visual timeline with start/end times for tasks
- ✅ **Progress Tracking** - Monitor daily, weekly, monthly, and yearly progress
- ✅ **Advanced Statistics** - Comprehensive analytics and insights
- ✅ **Notifications & Reminders** - Smart alerts and scheduling
- ✅ **Email Reports** - Automated weekly, monthly, yearly summaries

### **Special Features**

- 🎨 **Digital Whiteboard** - Visual workspace for notes, quotes, and ideas
- 🔄 **Cycle Visualization** - Circular display of daily life cycles
- 🏆 **Achievement Tracking** - Gamification and milestone recognition
- 📊 **Real-time Analytics** - Live progress monitoring and insights

## 🏗️ **Architecture**

### **Backend (FastAPI)**

- **Framework**: FastAPI with async support
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Authentication**: JWT tokens with bcrypt
- **Email**: FastAPI-Mail for automated reports
- **Notifications**: Redis + Celery for background tasks
- **File Upload**: Support for images and documents

### **Frontend (React.js)**
- **Framework**: React 18 with hooks
- **Styling**: Tailwind CSS + Framer Motion
- **State Management**: React Context + localStorage
- **Charts**: Chart.js for analytics
- **UI Components**: Custom components + Headless UI

### **Database Schema**
```
Users
├── Systems (Productivity systems)
│   ├── Tasks (Individual tasks with scheduling)
│   └── Progress Records (Completion tracking)
├── Notifications (Alerts and reminders)
└── Whiteboard Items (Digital whiteboard)
```

## 🚀 **Quick Start**

### **Prerequisites**
- Python 3.8+
- Node.js 16+
- PostgreSQL
- Redis (optional, for notifications)

### **Setup**

1. **Clone and Setup**
   ```bash
   git clone <repository>
   cd GrowCycle
   ./setup.sh
   ```

2. **Configure Environment**
   ```bash
   # Edit backend/.env with your credentials
   DATABASE_URL=postgresql://user:password@localhost/growcycle
   SECRET_KEY=your-secret-key
   SMTP_USER=your-email@gmail.com
   SMTP_PASSWORD=your-app-password
   ```

3. **Start Backend**
   ```bash
   cd backend
   source ../venv/bin/activate
   python main.py
   ```

4. **Start Frontend** (coming next)
   ```bash
   cd frontend
   npm install
   npm start
   ```

## 📁 **Project Structure**

```
GrowCycle/
├── backend/
│   ├── api/routes/          # API endpoints
│   ├── models/              # Database models
│   ├── schemas/             # Pydantic schemas
│   ├── utils/               # Utilities and helpers
│   ├── services/            # Business logic
│   ├── main.py              # FastAPI app
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── pages/           # Page components
│   │   ├── context/         # React context
│   │   ├── utils/           # Frontend utilities
│   │   └── styles/          # CSS and styling
│   ├── public/              # Static assets
│   └── package.json         # Node.js dependencies
├── scripts/                 # Utility scripts
├── docs/                    # Documentation
└── README.md               # This file
```

## 🎨 **UI/UX Design**

### **Key Interfaces**
- **Dashboard** - Overview of all systems and progress
- **Timetable View** - Visual timeline of daily tasks
- **System Manager** - Create and configure productivity systems
- **Statistics Dashboard** - Analytics and insights
- **Digital Whiteboard** - Visual workspace
- **Progress Tracker** - Detailed progress monitoring

### **Design Principles**
- **Clean & Modern** - Minimalist design with focus on usability
- **Responsive** - Works seamlessly on desktop, tablet, and mobile
- **Accessible** - WCAG compliant with keyboard navigation
- **Fast** - Optimized performance with lazy loading

## 🔧 **Development**

### **Backend Development**
```bash
cd backend
source ../venv/bin/activate
uvicorn main:app --reload --port 8000
```

### **Frontend Development**
```bash
cd frontend
npm start
```

### **Database Migrations**
```bash
cd backend
alembic revision --autogenerate -m "Description"
alembic upgrade head
```

## 📊 **API Documentation**

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🚀 **Deployment**

### **Backend (Render/Heroku)**
- PostgreSQL database
- Redis for notifications
- Environment variables configuration

### **Frontend (Netlify/Vercel)**
- Static site hosting
- Environment-based API configuration
- Automatic deployments

## 🤝 **Contributing**

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 **License**

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 **Acknowledgments**

- Inspired by John Maxwell's "How Successful People Grow"
- Built with modern web technologies
- Designed for personal growth and productivity

---

**🌱 Start your growth journey with GrowCycle today!**