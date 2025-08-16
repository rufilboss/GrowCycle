import React from 'react';
import { TrendingUp, Calendar, Target, Award } from 'lucide-react';

const Progress: React.FC = () => {
  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Progress & Analytics</h1>
      
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Weekly Overview */}
        <div className="card">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Weekly Overview</h2>
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <span className="text-gray-600">Tasks Completed</span>
              <span className="font-semibold text-gray-900">24/30</span>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div className="bg-green-600 h-2 rounded-full" style={{ width: '80%' }}></div>
            </div>
            
            <div className="flex items-center justify-between">
              <span className="text-gray-600">Focus Hours</span>
              <span className="font-semibold text-gray-900">32.5h</span>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div className="bg-blue-600 h-2 rounded-full" style={{ width: '65%' }}></div>
            </div>
            
            <div className="flex items-center justify-between">
              <span className="text-gray-600">Systems Active</span>
              <span className="font-semibold text-gray-900">3/3</span>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div className="bg-purple-600 h-2 rounded-full" style={{ width: '100%' }}></div>
            </div>
          </div>
        </div>
        
        {/* Achievements */}
        <div className="card">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Recent Achievements</h2>
          <div className="space-y-4">
            <div className="flex items-center space-x-3 p-3 bg-yellow-50 rounded-lg">
              <Award className="w-6 h-6 text-yellow-600" />
              <div>
                <p className="font-medium text-gray-900">7-Day Streak</p>
                <p className="text-sm text-gray-600">Completed tasks for 7 consecutive days</p>
              </div>
            </div>
            
            <div className="flex items-center space-x-3 p-3 bg-green-50 rounded-lg">
              <Target className="w-6 h-6 text-green-600" />
              <div>
                <p className="font-medium text-gray-900">System Master</p>
                <p className="text-sm text-gray-600">Created and maintained 3 productivity systems</p>
              </div>
            </div>
            
            <div className="flex items-center space-x-3 p-3 bg-blue-50 rounded-lg">
              <TrendingUp className="w-6 h-6 text-blue-600" />
              <div>
                <p className="font-medium text-gray-900">Focus Champion</p>
                <p className="text-sm text-gray-600">Achieved 30+ focus hours this week</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Progress; 