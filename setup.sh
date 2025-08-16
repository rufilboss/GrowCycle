#!/bin/bash

echo "🌱 Setting up GrowCycle Project..."

# Create virtual environment
echo "📦 Creating virtual environment..."
python -m venv venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install backend dependencies
echo "📥 Installing backend dependencies..."
cd backend
pip install -r requirements.txt
cd ..

# Create .env file
echo "⚙️ Creating environment file..."
cat > backend/.env << EOF
# Database
DATABASE_URL=postgresql://user:password@localhost/growcycle

# Security
SECRET_KEY=your-secret-key-change-this-in-production

# Email
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password

# Redis
REDIS_URL=redis://localhost:6379

# CORS
ALLOWED_ORIGINS=["http://localhost:3000","http://localhost:3001"]
EOF

echo "✅ Setup completed!"
echo ""
echo "🚀 Next steps:"
echo "   1. Update backend/.env with your actual credentials"
echo "   2. Set up PostgreSQL database"
echo "   3. Run: cd backend && python main.py"
echo "   4. Frontend setup will come next!"
echo ""
echo "📝 Don't forget to:"
echo "   - Change the SECRET_KEY in production"
echo "   - Set up your email credentials"
echo "   - Configure your database connection" 