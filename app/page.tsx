import { Show, SignInButton, PricingTable } from '@clerk/nextjs'
import Link from 'next/link';

export default function Home() {
    return (
    <main className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 dark:from-gray-900 dark:to-gray-800">
      <div className="container mx-auto px-4 py-12">
        {/* Hero Section */}
        <div className="text-center py-16">
          <h2 className="text-6xl font-bold bg-gradient-to-r from-blue-600 to-indigo-600 bg-clip-text text-transparent mb-6">
            AI-Powered Business Solutions
          </h2>
          <p className="text-xl text-gray-600 dark:text-gray-400 mb-8 max-w-2xl mx-auto">
            Harness the power of AI to discover innovative business opportunities and streamline your professional consultations.
          </p>
          
          {/* Product Cards */}
          <div className="grid md:grid-cols-2 gap-8 max-w-5xl mx-auto mb-20 mt-12">
            {/* Idea Generation Card */}
            <div className="bg-white dark:bg-gray-800 p-8 rounded-2xl shadow-xl border border-blue-100 dark:border-gray-700 flex flex-col items-center text-center transform transition-all hover:scale-[1.02]">
              <div className="w-16 h-16 bg-blue-100 dark:bg-blue-900 rounded-full flex items-center justify-center mb-6">
                <svg className="w-8 h-8 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9.663 17h4.674a1 1 0 00.922-.627l.484-1.21a4 4 0 00-.95-4.418L13 9.754V6a3 3 0 00-6 0v3.754l-.813.791a4 4 0 00-.95 4.418l.484 1.21a1 1 0 00.922.627zM10 21h4m-2-2v2" />
                </svg>
              </div>
              <h3 className="text-2xl font-bold mb-4 dark:text-white">Business Idea Generator</h3>
              <p className="text-gray-600 dark:text-gray-400 mb-8">
                Discover high-potential business concepts tailored for the modern AI economy.
              </p>
              <Link href="/idea" className="mt-auto w-full py-3 px-6 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-xl transition-colors">
                Explore Ideas
              </Link>
            </div>

            {/* Consultation Card */}
            <div className="bg-white dark:bg-gray-800 p-8 rounded-2xl shadow-xl border border-indigo-100 dark:border-gray-700 flex flex-col items-center text-center transform transition-all hover:scale-[1.02]">
              <div className="w-16 h-16 bg-indigo-100 dark:bg-indigo-900 rounded-full flex items-center justify-center mb-6">
                <svg className="w-8 h-8 text-indigo-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                </svg>
              </div>
              <h3 className="text-2xl font-bold mb-4 dark:text-white">Consultation Summaries</h3>
              <p className="text-gray-600 dark:text-gray-400 mb-8">
                Instantly transform detailed meeting notes into professional, actionable summaries for your clients.
              </p>
              <Link href="/consultation" className="mt-auto w-full py-3 px-6 bg-indigo-600 hover:bg-indigo-700 text-white font-semibold rounded-xl transition-colors">
                Try Consultation Tool
              </Link>
            </div>
          </div>

          {/* Pricing Preview */}
          <div className="max-w-4xl mx-auto mb-16">
            <h3 className="text-3xl font-bold mb-8 dark:text-white">Choose Your Plan</h3>
            <PricingTable />
          </div>

          <Show when="signed-out">
            <SignInButton mode="modal">
              <button className="bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 text-white font-bold py-4 px-8 rounded-xl text-lg transition-all transform hover:scale-105">
                Get Started Today
              </button>
            </SignInButton>
          </Show>
          <Show when="signed-in">
            <div className="flex gap-4 justify-center">
              <Link href="/idea" className="bg-blue-600 hover:bg-blue-700 text-white font-bold py-4 px-8 rounded-xl text-lg transition-all">
                Go to Dashboard
              </Link>
            </div>
          </Show>
        </div>
      </div>
    </main>
    );
}