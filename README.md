# ✍️ AI Blog Generator (GenAI Block Scribe)

An automated, full-stack AI-driven blogging platform that researches, writes, creates, and publishes high-quality technical blog posts about Generative AI, Blockchain, and emerging technologies.

## 🚀 Features

- **Multi-Agent Orchestration**: Utilizes **CrewAI** to manage a team of specialized AI agents (Researcher, Writer, Editor) that collaborate to produce well-structured, fact-checked, and SEO-optimized articles.
- **Dynamic Content Generation**: Uses **Google Gemini 2.5 Flash** and **SerperDevTool** to browse the web for the latest real-time trends and developments in Web3, LLMs, and tech.
- **Automated Publishing Pipeline**: Integrated with **APScheduler** to automatically generate and publish articles at customized intervals (e.g., daily).
- **Modern Dashboard**: A fast, responsive frontend built with **React, Vite, TypeScript, and Tailwind CSS (Shadcn UI)** to read articles, view metrics, and manually trigger new post generation.
- **Robust Database**: Relational data management using **PostgreSQL** and the **Prisma ORM**, ensuring all articles, tags, and topics are securely stored and structured.
- **Markdown Rendering**: Articles are produced in perfect Markdown and beautifully rendered on the frontend using `react-markdown`.

## 🛠️ Technology Stack

**Backend**
- Python 3
- FastAPI & Uvicorn (REST API)
- CrewAI & Langchain (Agent orchestration)
- Google Gemini 2.5 Flash (LLM)
- Prisma (ORM) & PostgreSQL
- APScheduler (Task formatting)

**Frontend**
- React 18 & TypeScript
- Vite (Build Tool)
- Tailwind CSS & Shadcn UI (Component Library)
- React Query & React Router Dom
- React Markdown

## 📁 Project Structure

- `/blogwriter_CrewAi`: The Python backend server containing the FastApi endpoints, CrewAI agents logic, scheduling logic, and Prisma database models.
- `/genai-block-scribe`: The React / Vite frontend web application containing the UI, Markdown renderers, and API integrations.

## ⚙️ Setup Instructions

### Prerequisites
- Python 3.9+
- Node.js & npm/bun
- PostgreSQL database
- Gemini API Key
- Serper.dev API Key

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd blogwriter_CrewAi
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\\Scripts\\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure environment variables (create a `.env` file):
   ```env
   DATABASE_URL="postgresql://user:password@localhost:5432/dbname"
   GEMINI_API_KEY="your-gemini-key"
   SERPER_API_KEY="your-serper-key"
   ```
5. Run Prisma generation and push to db:
   ```bash
   prisma generate
   prisma db push
   ```
6. Start the FastAPI server:
   ```bash
   python main.py
   # Or using uvicorn: uvicorn main:app --reload
   ```

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd genai-block-scribe
   ```
2. Install dependencies:
   ```bash
   npm install
   # Or using bun: bun install
   ```
3. Start the Vite development server:
   ```bash
   npm run dev
   ```

## 📝 Usage

- Access the frontend dashboard at `http://localhost:5173`.
- Read newly generated articles formatted with Markdown directly in the UI.
- Use the dashboard to manually trigger a generation using the FastApi backend endpoints (e.g., specific topic or theme).
- The system will naturally pick up random topics from its topic pool and auto-generate new content periodically according to the backend's cron schedule.
