import Link from 'next/link';
import Head from 'next/head';

export default function WelcomePage() {
  return (
    <div className="min-h-screen bg-gradient-purple flex items-center justify-center">
      <Head>
        <title>Welcome to Todo Master</title>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet" />
      </Head>

      <div className="max-w-2xl mx-auto text-center p-8">
        <h1 className="text-5xl font-bold text-white mb-6 animate-fade-in">
          🎯 TODO MASTER
        </h1>
        <p className="text-xl text-purple-100 mb-10">
          Organize your life, achieve your goals
        </p>

        <div className="space-y-4">
          <Link
            href="/register"
            className="btn-primary btn-hover-scale block"
          >
            🌟 Get Started
          </Link>

          <div className="pt-4">
            <Link
              href="/login"
              className="btn-secondary"
            >
              🔐 Already have an account? Login
            </Link>
          </div>
        </div>
      </div>
    </div>
  );
}