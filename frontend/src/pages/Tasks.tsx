import React from 'react';
import { Plus, CheckCircle, Clock, Calendar } from 'lucide-react';

const Tasks: React.FC = () => {
  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-3xl font-bold text-gray-900">Tasks</h1>
        <button className="btn-primary flex items-center space-x-2">
          <Plus className="w-5 h-5" />
          <span>Add Task</span>
        </button>
      </div>
      
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Today's Tasks */}
        <div className="card">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Today</h2>
          <div className="space-y-3">
            <div className="flex items-center space-x-3 p-3 bg-gray-50 rounded-lg">
              <CheckCircle className="w-5 h-5 text-green-600" />
              <div className="flex-1">
                <p className="font-medium text-gray-900">Morning Exercise</p>
                <p className="text-sm text-gray-600">06:00 - 06:30</p>
              </div>
            </div>
            
            <div className="flex items-center space-x-3 p-3 bg-gray-50 rounded-lg">
              <Clock className="w-5 h-5 text-blue-600" />
              <div className="flex-1">
                <p className="font-medium text-gray-900">Read 30 minutes</p>
                <p className="text-sm text-gray-600">07:00 - 07:30</p>
              </div>
            </div>
            
            <div className="flex items-center space-x-3 p-3 bg-gray-50 rounded-lg">
              <Clock className="w-5 h-5 text-orange-600" />
              <div className="flex-1">
                <p className="font-medium text-gray-900">Study Session</p>
                <p className="text-sm text-gray-600">14:00 - 16:00</p>
              </div>
            </div>
          </div>
        </div>
        
        {/* This Week */}
        <div className="card">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">This Week</h2>
          <div className="space-y-3">
            <div className="flex items-center space-x-3 p-3 bg-gray-50 rounded-lg">
              <Calendar className="w-5 h-5 text-purple-600" />
              <div className="flex-1">
                <p className="font-medium text-gray-900">Weekly Review</p>
                <p className="text-sm text-gray-600">Friday, 18:00</p>
              </div>
            </div>
            
            <div className="flex items-center space-x-3 p-3 bg-gray-50 rounded-lg">
              <Calendar className="w-5 h-5 text-indigo-600" />
              <div className="flex-1">
                <p className="font-medium text-gray-900">Project Planning</p>
                <p className="text-sm text-gray-600">Wednesday, 10:00</p>
              </div>
            </div>
          </div>
        </div>
        
        {/* Quick Add */}
        <div className="card">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Quick Add</h2>
          <div className="space-y-3">
            <button className="w-full p-3 border-2 border-dashed border-gray-300 rounded-lg text-gray-600 hover:border-primary-500 hover:text-primary-600 transition-colors">
              <Plus className="w-5 h-5 mx-auto mb-2" />
              <span className="text-sm">Add new task</span>
            </button>
            
            <button className="w-full p-3 border-2 border-dashed border-gray-300 rounded-lg text-gray-600 hover:border-primary-500 hover:text-primary-600 transition-colors">
              <Calendar className="w-5 h-5 mx-auto mb-2" />
              <span className="text-sm">Schedule task</span>
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Tasks; 