import React, { useState, useEffect } from 'react';
import { Plus, Target, Settings, MoreVertical, RefreshCw } from 'lucide-react';
import { systemsAPI } from '../services/api';
import toast from 'react-hot-toast';

// Define types for our data
interface System {
  id: number;
  name: string;
  description: string;
  color: string;
  icon: string;
  is_active: boolean;
  task_count: number;
}

const Systems: React.FC = () => {
  const [systems, setSystems] = useState<System[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    loadSystems();
  }, []);

  const loadSystems = async () => {
    try {
      setIsLoading(true);
      const response = await systemsAPI.getSystems();
      setSystems(response.data || []);
    } catch (error) {
      console.error('Error loading systems:', error);
      toast.error('Failed to load systems');
      // Use mock data as fallback
      setSystems([
        {
          id: 1,
          name: 'Morning Routine',
          description: 'My daily morning productivity system',
          color: '#3B82F6',
          icon: 'sun',
          is_active: true,
          task_count: 5
        },
        {
          id: 2,
          name: 'Study System',
          description: 'Academic productivity and learning',
          color: '#10B981',
          icon: 'book',
          is_active: true,
          task_count: 8
        },
        {
          id: 3,
          name: 'Fitness Goals',
          description: 'Health and wellness tracking',
          color: '#8B5CF6',
          icon: 'activity',
          is_active: false,
          task_count: 3
        }
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  const getStatusText = (isActive: boolean) => {
    return isActive ? 'Active' : 'Paused';
  };

  const getStatusColor = (isActive: boolean) => {
    return isActive ? 'text-green-600' : 'text-gray-500';
  };

  if (isLoading) {
    return (
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-3xl font-bold text-gray-900">Productivity Systems</h1>
        <div className="flex space-x-3">
          <button
            onClick={loadSystems}
            className="btn-secondary flex items-center space-x-2"
          >
            <RefreshCw className="w-4 h-4" />
            <span>Refresh</span>
          </button>
          <button className="btn-primary flex items-center space-x-2">
            <Plus className="w-5 h-5" />
            <span>Create System</span>
          </button>
        </div>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {systems.map((system) => (
          <div key={system.id} className="card hover:shadow-lg transition-shadow duration-300">
            <div className="flex items-center justify-between mb-4">
              <div 
                className="w-10 h-10 rounded-lg flex items-center justify-center"
                style={{ backgroundColor: system.color + '20' }}
              >
                <Target 
                  className="w-5 h-5" 
                  style={{ color: system.color }}
                />
              </div>
              <button className="text-gray-400 hover:text-gray-600">
                <MoreVertical className="w-5 h-5" />
              </button>
            </div>
            <h3 className="text-lg font-semibold text-gray-900 mb-2">{system.name}</h3>
            <p className="text-gray-600 mb-4">{system.description}</p>
            <div className="flex items-center justify-between">
              <span className="text-sm text-gray-500">{system.task_count} tasks</span>
              <span className={`text-sm font-medium ${getStatusColor(system.is_active)}`}>
                {getStatusText(system.is_active)}
              </span>
            </div>
          </div>
        ))}
        
        {/* Empty state */}
        {systems.length === 0 && (
          <div className="col-span-full text-center py-12">
            <Target className="w-16 h-16 text-gray-300 mx-auto mb-4" />
            <h3 className="text-lg font-medium text-gray-900 mb-2">No systems yet</h3>
            <p className="text-gray-600 mb-4">Create your first productivity system to get started.</p>
            <button className="btn-primary">
              <Plus className="w-4 h-4 mr-2" />
              Create System
            </button>
          </div>
        )}
      </div>
    </div>
  );
};

export default Systems; 