import type { Metadata } from 'next'
import { ClerkProvider, Show, SignInButton, SignUpButton, UserButton } from '@clerk/nextjs'
import { Geist, Geist_Mono } from 'next/font/google'
import 'react-datepicker/dist/react-datepicker.css';
import Link from 'next/link'
import './globals.css'

const geistSans = Geist({
  variable: '--font-geist-sans',
  subsets: ['latin'],
})

const geistMono = Geist_Mono({
  variable: '--font-geist-mono',
  subsets: ['latin'],
})

export const metadata: Metadata = {
  title: 'AI-SASS - AI-Powered SaaS for Business Idea Generation and Consultation Summaries',
  description: 'AI-Powered SaaS for Business Idea Generation and Consultation Summaries',
}

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode
}>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={`${geistSans.variable} ${geistMono.variable} antialiased`}>
        <ClerkProvider afterSignOutUrl={"/"}>
          <header className="flex justify-end items-center p-4 gap-4 h-16">
            <nav className="mr-auto flex gap-6 ml-4">
              <Link href="/" className="text-sm font-medium hover:text-blue-600 transition-colors">AI-SASS</Link>
              <Link href="/idea" className="text-sm font-medium hover:text-blue-600 transition-colors">Idea Generation</Link>
              <Link href="/consultation" className="text-sm font-medium hover:text-blue-600 transition-colors">Consultation</Link>
            </nav>
            <Show when="signed-out">
              <SignInButton />
              <SignUpButton>
                <span className="bg-purple-700 text-white rounded-full font-medium text-sm sm:text-base h-10 sm:h-12 px-4 sm:px-5 cursor-pointer flex items-center justify-center">
                  Sign Up
                </span>
              </SignUpButton>
            </Show>
            <Show when="signed-in">
              <UserButton />
            </Show>
          </header>
          {children}
        </ClerkProvider>
      </body>
    </html>
  )
}