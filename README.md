# AI-Powered SaaS Platform

## Overview
This project is an AI-powered SaaS (Software as a Service) platform designed to provide innovative business solutions. The platform offers tools such as a Business Idea Generator and Consultation Summaries, leveraging the power of AI to streamline professional workflows and inspire new opportunities.

## Features

### 1. Business Idea Generator
- Generate high-potential business concepts tailored for the modern AI economy.
- Ideas are formatted with headings, sub-headings, and bullet points for clarity.

### 2. Consultation Summaries
- Transform detailed meeting notes into professional, actionable summaries.
- Save time and improve client communication with AI-generated summaries.

### 3. Pricing Plans
- Flexible pricing plans to suit different user needs.
- Integrated with Clerk for user authentication and subscription management.

## Tech Stack
- **Frontend**: Next.js, Tailwind CSS
- **Backend**: FastAPI
- **Authentication**: Clerk
- **AI Integration**: OpenAI API
- **Environment Management**: Python dotenv

## Installation

### Prerequisites
- Node.js and npm installed
- Python 3.11 installed
- OpenAI API key
- Clerk API credentials

### Steps
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-folder>
   ```

2. Install dependencies:
   ```bash
   npm install
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   - Create a `.env` file in the root directory.
   - Add the following variables:
     ```env
     CLERK_JWKS_URL=<your-clerk-jwks-url>
     OPENAI_API_KEY=<your-openai-api-key>
     ```

4. Run the development server:
   ```bash
   npm run dev
   ```

5. Access the application at `http://localhost:3000`.

## Usage
- Navigate to the homepage to explore the Business Idea Generator and Consultation Summaries.
- Sign in or sign up to access premium features.
- Choose a pricing plan that suits your needs.

## Folder Structure
```
.
├── api/
│   ├── index.py          # FastAPI app entry point
│   ├── idea.py           # Business Idea Generator logic
│   ├── shared.py         # Shared utility functions
├── app/
│   ├── page.tsx          # Next.js homepage
│   ├── products/         # Product-specific pages
├── public/               # Static assets
├── .env                  # Environment variables
├── package.json          # Node.js dependencies
├── requirements.txt      # Python dependencies
```

## Contributing
Contributions are welcome! Please fork the repository and submit a pull request.

## License
This project is licensed under the MIT License. See the `LICENSE` file for details.

## Acknowledgments
- [OpenAI](https://openai.com/) for the AI API
- [Clerk](https://clerk.dev/) for authentication and subscription management
- [FastAPI](https://fastapi.tiangolo.com/) for the backend framework
- [Next.js](https://nextjs.org/) for the frontend framework
