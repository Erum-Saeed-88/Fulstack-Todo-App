'use client';

import { Task } from '@/types/task';
import { taskAPI } from '@/lib/api';
import { useState } from 'react';

interface TaskCardProps {
  task: Task;
  onUpdate: () => void;
}

export default function TaskCard({ task, onUpdate }: TaskCardProps) {
  const [isEditing, setIsEditing] = useState(false);
  const [editData, setEditData] = useState({
    title: task.title,
    description: task.description || '',
    priority: task.priority as 'high' | 'medium' | 'low',
    due_date: task.due_date || ''
  });

  const handleToggleComplete = async () => {
    try {
      await taskAPI.toggleComplete(task.id);
      onUpdate();
    } catch (error) {
      console.error('Error toggling task completion:', error);
    }
  };

  const handleDelete = async () => {
    if (window.confirm('Are you sure you want to delete this task?')) {
      try {
        await taskAPI.delete(task.id);
        onUpdate();
      } catch (error) {
        console.error('Error deleting task:', error);
      }
    }
  };

  const handleSaveEdit = async () => {
    try {
      await taskAPI.update(task.id, editData);
      setIsEditing(false);
      onUpdate();
    } catch (error) {
      console.error('Error updating task:', error);
    }
  };

  // Status colors are now handled via CSS classes in the JSX

  const getPriorityColor = (priority: string) => {
    switch (priority) {
      case 'high':
        return 'bg-red-100 text-red-800';
      case 'medium':
        return 'bg-yellow-100 text-yellow-800';
      case 'low':
        return 'bg-green-100 text-green-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  return (
    <div className={`task-item ${task.status}`}>
      {isEditing ? (
        <div className="space-y-3">
          <input
            type="text"
            value={editData.title}
            onChange={(e) => setEditData({...editData, title: e.target.value})}
            className="w-full p-2 border rounded"
          />
          <textarea
            value={editData.description}
            onChange={(e) => setEditData({...editData, description: e.target.value})}
            className="w-full p-2 border rounded"
            rows={2}
          />
          <select
            value={editData.priority}
            onChange={(e) => setEditData({...editData, priority: e.target.value as 'high' | 'medium' | 'low'})}
            className="p-2 border rounded"
          >
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
          </select>
          <input
            type="date"
            value={editData.due_date}
            onChange={(e) => setEditData({...editData, due_date: e.target.value})}
            className="p-2 border rounded"
          />
          <div className="flex space-x-2">
            <button
              onClick={handleSaveEdit}
              className="px-3 py-1 bg-gradient-purple text-white rounded hover:opacity-90"
            >
              Save
            </button>
            <button
              onClick={() => setIsEditing(false)}
              className="px-3 py-1 bg-gray-500 text-white rounded hover:bg-gray-600"
            >
              Cancel
            </button>
          </div>
        </div>
      ) : (
        <>
          <div className="flex justify-between items-start">
            <div>
              <h3 className="font-semibold text-lg">{task.title}</h3>
              {task.description && (
                <p className="text-gray-600 mt-1">{task.description}</p>
              )}
            </div>
            <div className="flex space-x-2">
              <span className={`px-2 py-1 rounded-full text-xs font-medium ${getPriorityColor(task.priority)}`}>
                {task.priority}
              </span>
            </div>
          </div>

          <div className="flex justify-between items-center mt-3">
            <div className="text-sm text-gray-500">
              {task.due_date && `Due: ${new Date(task.due_date).toLocaleDateString()}`}
            </div>

            <div className="flex space-x-2">
              <button
                onClick={handleToggleComplete}
                className={`p-2 rounded-full ${
                  task.status === 'completed'
                    ? 'bg-green-100 text-green-600'
                    : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                }`}
                title={task.status === 'completed' ? 'Mark as incomplete' : 'Mark as complete'}
              >
                {task.status === 'completed' ? '✓' : '○'}
              </button>

              <button
                onClick={() => setIsEditing(true)}
                className="p-2 rounded-full bg-blue-100 text-blue-600 hover:bg-blue-200"
                title="Edit task"
              >
                ✏️
              </button>

              <button
                onClick={handleDelete}
                className="p-2 rounded-full bg-red-100 text-red-600 hover:bg-red-200"
                title="Delete task"
              >
                🗑️
              </button>
            </div>
          </div>
        </>
      )}
    </div>
  );
}