'use client';

import { useAuth } from '@/context/AuthContext';
import Link from 'next/link';
import { usePathname } from 'next/navigation';

const navItems = [
  { name: 'Dashboard', icon: '📊', href: '/app' },
  { name: 'Calendar', icon: '📅', href: '/app/calendar' },
  { name: 'Tasks', icon: '✅', href: '/app/tasks' },
  { name: 'Settings', icon: '⚙️', href: '/app/settings' },
];

export default function Sidebar() {
  const { user, logout } = useAuth();
  const pathname = usePathname();

  return (
    <div className="h-full flex flex-col p-4">
      {/* User profile section */}
      <div className="mb-6 p-4 bg-gradient-purple rounded-2xl text-white">
        <div className="flex items-center space-x-3">
          <div className="w-12 h-12 bg-white-transparent rounded-full flex items-center
                        justify-center text-xl">
            {user?.name?.[0]?.toUpperCase() || '👤'}
          </div>
          <div>
            <p className="font-semibold truncate">{user?.name || 'User'}</p>
            <p className="text-xs text-purple-100 truncate">
              {user?.email || 'user@example.com'}
            </p>
          </div>
        </div>
      </div>

      {/* Navigation items */}
      <nav className="flex-1">
        <ul className="space-y-1">
          {navItems.map((item) => (
            <li key={item.name}>
              <Link
                href={item.href}
                className={`flex items-center space-x-3 p-3 rounded-xl transition-all
                          ${pathname === item.href
                            ? 'bg-purple-100 text-purple-700'
                            : 'hover:bg-purple-50 text-gray-700'}`}
              >
                <span className="text-xl">{item.icon}</span>
                <span className="font-medium">{item.name}</span>
              </Link>
            </li>
          ))}
        </ul>
      </nav>

      {/* Logout button */}
      <div className="mt-auto pt-4 border-t border-purple-200">
        <button
          onClick={logout}
          className="w-full flex items-center space-x-3 p-3 rounded-xl
                   hover:bg-red-50 text-red-600 transition-colors"
        >
          <span className="text-xl">🚪</span>
          <span className="font-medium">Logout</span>
        </button>
      </div>
    </div>
  );
}