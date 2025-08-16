#!/bin/bash

echo "🌱 Starting GrowCycle Demo..."
echo "================================"

# Start backend
echo "🚀 Starting Backend Server..."
cd backend
source ../venv/bin/activate
python main.py &
BACKEND_PID=$!
cd ..

# Wait a moment for backend to start
sleep 3

# Start frontend
echo "🎨 Starting Frontend Server..."
cd frontend
npm start &
FRONTEND_PID=$!
cd ..

echo ""
echo "✅ GrowCycle is starting up!"
echo ""
echo "📱 Frontend: http://localhost:3000"
echo "🔧 Backend:  http://localhost:8000"
echo ""
echo "🎯 Demo Features:"
echo "   ✅ Beautiful modern UI with Tailwind CSS"
echo "   ✅ Authentication system (demo: demo@growcycle.com / demo123)"
echo "   ✅ Dashboard with statistics and quick actions"
echo "   ✅ Systems management interface"
echo "   ✅ Task management with timetable view"
echo "   ✅ Progress tracking and analytics"
echo "   ✅ Digital whiteboard for notes and quotes"
echo ""
echo "🛑 To stop the servers, press Ctrl+C"
echo ""

# Wait for user to stop
wait 