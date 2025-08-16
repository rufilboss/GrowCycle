import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { systemsAPI, tasksAPI, progressAPI } from '../services/api';
import { 
  Target, 
  CheckCircle, 
  Clock, 
  TrendingUp,
  Plus,
  Calendar,
  BarChart3,
  RefreshCw
} from 'lucide-react';
import toast from 'react-hot-toast';

// Define types for our data
interface ActivityItem {
  id: number;
  type: string;
  title: string;
  time: string;
  icon: React.ComponentType<any>;
  color: string;
  bgColor: string;
}

const Dashboard: React.FC = () => {
  const { user } = useAuth();
  const [isLoading, setIsLoading] = useState(true);
  const [stats, setStats] = useState({
    activeSystems: 0,
    tasksToday: 0,
    hoursFocused: 0,
    weeklyProgress: 0
  });
  const [recentActivity, setRecentActivity] = useState<ActivityItem[]>([]);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    try {
      setIsLoading(true);
      
      // Fetch systems
      const systemsResponse = await systemsAPI.getSystems();
      const systems = systemsResponse.data || [];
      const activeSystems = systems.filter((sys: any) => sys.is_active).length;
      
      // Fetch tasks
      const tasksResponse = await tasksAPI.getTasks();
      const tasks = tasksResponse.data || [];
      const today = new Date().toISOString().split('T')[0];
      const tasksToday = tasks.filter((task: any) => {
        const taskDate = new Date(task.created_at).toISOString().split('T')[0];
        return taskDate === today;
      }).length;
      
      // Fetch progress
      const progressResponse = await progressAPI.getProgress();
      const progress = progressResponse.data || [];
      const hoursFocused = progress.reduce((total: number, record: any) => {
        return total + (record.time_spent_minutes || 0);
      }, 0) / 60; // Convert minutes to hours
      
      // Calculate weekly progress
      const weeklyProgress = progress.length > 0 ? 
        Math.round((progress.filter((p: any) => p.is_completed).length / progress.length) * 100) : 0;
      
      setStats({
        activeSystems,
        tasksToday,
        hoursFocused: Math.round(hoursFocused * 10) / 10,
        weeklyProgress
      });
      
      // Set recent activity (for now, use mock data until we have real activity tracking)
      setRecentActivity([
        {
          id: 1,
          type: 'task_completed',
          title: 'Completed "Morning Exercise"',
          time: '2 hours ago',
          icon: CheckCircle,
          color: 'text-green-600',
          bgColor: 'bg-green-100'
        },
        {
          id: 2,
          type: 'system_created',
          title: 'Created "Study System"',
          time: 'Yesterday',
          icon: Target,
          color: 'text-blue-600',
          bgColor: 'bg-blue-100'
        },
        {
          id: 3,
          type: 'achievement',
          title: 'Achieved 7-day streak',
          time: '3 days ago',
          icon: TrendingUp,
          color: 'text-purple-600',
          bgColor: 'bg-purple-100'
        }
      ]);
      
    } catch (error) {
      console.error('Error loading dashboard data:', error);
      toast.error('Failed to load dashboard data');
    } finally {
      setIsLoading(false);
    }
  };

  const statsData = [
    {
      title: 'Active Systems',
      value: stats.activeSystems.toString(),
      icon: Target,
      color: 'text-blue-600',
      bgColor: 'bg-blue-100'
    },
    {
      title: 'Tasks Today',
      value: stats.tasksToday.toString(),
      icon: CheckCircle,
      color: 'text-green-600',
      bgColor: 'bg-green-100'
    },
    {
      title: 'Hours Focused',
      value: stats.hoursFocused.toString(),
      icon: Clock,
      color: 'text-purple-600',
      bgColor: 'bg-purple-100'
    },
    {
      title: 'Weekly Progress',
      value: `${stats.weeklyProgress}%`,
      icon: TrendingUp,
      color: 'text-orange-600',
      bgColor: 'bg-orange-100'
    }
  ];

  const quickActions = [
    {
      title: 'Create New System',
      description: 'Set up a new productivity system',
      icon: Plus,
      href: '/systems',
      color: 'bg-blue-500'
    },
    {
      title: 'Add Task',
      description: 'Create a new task',
      icon: CheckCircle,
      href: '/tasks',
      color: 'bg-green-500'
    },
    {
      title: 'View Calendar',
      description: 'Check your schedule',
      icon: Calendar,
      href: '/tasks',
      color: 'bg-purple-500'
    },
    {
      title: 'Analytics',
      description: 'View detailed statistics',
      icon: BarChart3,
      href: '/progress',
      color: 'bg-orange-500'
    }
  ];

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
      {/* Welcome Section */}
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">
          Welcome back, {user?.full_name || 'User'}! 👋
        </h1>
        <p className="text-gray-600">
          Here's what's happening with your productivity systems today.
        </p>
      </div>

      {/* Refresh Button */}
      <div className="mb-6">
        <button
          onClick={loadDashboardData}
          className="btn-secondary flex items-center space-x-2"
        >
          <RefreshCw className="w-4 h-4" />
          <span>Refresh Data</span>
        </button>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        {statsData.map((stat, index) => {
          const Icon = stat.icon;
          return (
            <div key={index} className="card">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">{stat.title}</p>
                  <p className="text-2xl font-bold text-gray-900">{stat.value}</p>
                </div>
                <div className={`w-12 h-12 ${stat.bgColor} rounded-lg flex items-center justify-center`}>
                  <Icon className={`w-6 h-6 ${stat.color}`} />
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Quick Actions */}
      <div className="mb-8">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">Quick Actions</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          {quickActions.map((action, index) => {
            const Icon = action.icon;
            return (
              <button
                key={index}
                className="card hover:shadow-md transition-shadow duration-200 text-left"
              >
                <div className={`w-10 h-10 ${action.color} rounded-lg flex items-center justify-center mb-3`}>
                  <Icon className="w-5 h-5 text-white" />
                </div>
                <h3 className="font-semibold text-gray-900 mb-1">{action.title}</h3>
                <p className="text-sm text-gray-600">{action.description}</p>
              </button>
            );
          })}
        </div>
      </div>

      {/* Recent Activity */}
      <div className="card">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">Recent Activity</h2>
        <div className="space-y-4">
          {recentActivity.map((activity) => {
            const Icon = activity.icon;
            return (
              <div key={activity.id} className="flex items-center space-x-3 p-3 bg-gray-50 rounded-lg">
                <div className={`w-8 h-8 ${activity.bgColor} rounded-full flex items-center justify-center`}>
                  <Icon className={`w-4 h-4 ${activity.color}`} />
                </div>
                <div>
                  <p className="font-medium text-gray-900">{activity.title}</p>
                  <p className="text-sm text-gray-600">{activity.time}</p>
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
};

export default Dashboard; 