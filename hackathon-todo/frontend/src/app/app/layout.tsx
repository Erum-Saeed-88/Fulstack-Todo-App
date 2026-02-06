'use client';

import Sidebar from '@/components/Sidebar';
import AuthWrapper from '@/components/AuthWrapper';

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <AuthWrapper>
      <div className="flex min-h-screen bg-gradient-purple-light">
        {/* Sidebar - Hidden on mobile, shown on medium screens and above */}
        <div className="hidden md:block w-64 bg-white-transparent
                      border-r border-purple-100 h-screen">
          <Sidebar />
        </div>

        {/* Mobile sidebar - Will be implemented as a drawer in a real app */}
        <div className="md:hidden fixed top-4 left-4 z-50">
          {/* Mobile menu button would go here */}
        </div>

        {/* Main content area */}
        <main className="flex-1 p-4 md:p-6 w-full">
          {children}
        </main>
      </div>
    </AuthWrapper>
  );
}