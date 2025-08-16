import React from 'react';
import { Plus, Pin, Edit3, Trash2 } from 'lucide-react';

const Whiteboard: React.FC = () => {
  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-3xl font-bold text-gray-900">Digital Whiteboard</h1>
        <button className="btn-primary flex items-center space-x-2">
          <Plus className="w-5 h-5" />
          <span>Add Note</span>
        </button>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div className="bg-yellow-100 p-6 rounded-lg border-2 border-yellow-200 relative">
          <div className="absolute top-2 right-2 flex space-x-1">
            <button className="text-yellow-600 hover:text-yellow-800">
              <Pin className="w-4 h-4" />
            </button>
            <button className="text-yellow-600 hover:text-yellow-800">
              <Edit3 className="w-4 h-4" />
            </button>
            <button className="text-yellow-600 hover:text-yellow-800">
              <Trash2 className="w-4 h-4" />
            </button>
          </div>
          <h3 className="font-semibold text-yellow-900 mb-2">Daily Motivation</h3>
          <p className="text-yellow-800 text-sm">
            "The only way to do great work is to love what you do." - Steve Jobs
          </p>
        </div>
        
        <div className="bg-blue-100 p-6 rounded-lg border-2 border-blue-200 relative">
          <div className="absolute top-2 right-2 flex space-x-1">
            <button className="text-blue-600 hover:text-blue-800">
              <Pin className="w-4 h-4" />
            </button>
            <button className="text-blue-600 hover:text-blue-800">
              <Edit3 className="w-4 h-4" />
            </button>
            <button className="text-blue-600 hover:text-blue-800">
              <Trash2 className="w-4 h-4" />
            </button>
          </div>
          <h3 className="font-semibold text-blue-900 mb-2">Weekly Goals</h3>
          <ul className="text-blue-800 text-sm space-y-1">
            <li>• Complete project planning</li>
            <li>• Exercise 5 times</li>
            <li>• Read 2 chapters</li>
          </ul>
        </div>
        
        <div className="bg-green-100 p-6 rounded-lg border-2 border-green-200 relative">
          <div className="absolute top-2 right-2 flex space-x-1">
            <button className="text-green-600 hover:text-green-800">
              <Pin className="w-4 h-4" />
            </button>
            <button className="text-green-600 hover:text-green-800">
              <Edit3 className="w-4 h-4" />
            </button>
            <button className="text-green-600 hover:text-green-800">
              <Trash2 className="w-4 h-4" />
            </button>
          </div>
          <h3 className="font-semibold text-green-900 mb-2">Reminder</h3>
          <p className="text-green-800 text-sm">
            Don't forget to review your progress at the end of the week!
          </p>
        </div>
      </div>
    </div>
  );
};

export default Whiteboard; 