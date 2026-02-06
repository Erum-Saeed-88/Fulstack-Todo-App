'use client';

import { useState } from 'react';
import AddTask from '@/components/AddTask';
import TaskList from '@/components/TaskList';

export default function DashboardPage() {
  const [activeTab, setActiveTab] = useState<'all' | 'pending' | 'in_process' | 'completed'>('all');

  const tabs = [
    { id: 'all', label: 'All Tasks' },
    { id: 'pending', label: 'Pending' },
    { id: 'in_process', label: 'In Process' },
    { id: 'completed', label: 'Completed' },
  ];

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <h1 className="text-2xl md:text-3xl font-bold text-purple-900">
          📋 Your Tasks
        </h1>
        <AddTask onTaskAdded={() => {}} />
      </div>

      {/* Tabs for filtering tasks */}
      <div className="tab-container">
        <div className="tab-group">
          {tabs.map((tab) => (
            <button
              key={tab.id}
              className={`tab-button ${activeTab === tab.id ? 'active' : ''}`}
              onClick={() => setActiveTab(tab.id as any)}
            >
              {tab.label}
            </button>
          ))}
        </div>
      </div>

      {/* Task list based on active tab */}
      <TaskList statusFilter={activeTab} />
    </div>
  );
}