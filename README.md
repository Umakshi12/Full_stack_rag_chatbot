# AI PDF Chatbot

A modern AI-powered PDF chatbot built with Python, LangGraph, and FastAPI. This application allows users to upload PDF documents and have intelligent conversations about their content using advanced language models and vector retrieval.

## 🚀 Features

- **PDF Document Upload**: Upload and process PDF files for intelligent querying
- **AI-Powered Chat**: Ask questions about your documents using OpenAI's GPT models
- **Vector Search**: Advanced document retrieval using Supabase vector database
- **Real-time Streaming**: Get responses streamed in real-time via Server-Sent Events
- **Modern Web Interface**: Clean, responsive web UI built with FastAPI and Jinja2
- **LangGraph Architecture**: Stateful AI workflows using LangGraph for robust document processing

## 🏗️ Architecture

The project consists of two main components:

### Backend (LangGraph)
- **Ingestion Graph**: Processes and indexes PDF documents into vector database
- **Retrieval Graph**: Handles query processing, document retrieval, and AI responses
- **Shared Components**: Common utilities, state management, and configuration

### Frontend (FastAPI)
- **Web Interface**: HTML templates with JavaScript for file upload and chat
- **API Endpoints**: RESTful API for document ingestion and chat streaming
- **Real-time Communication**: Server-Sent Events for streaming responses

## 📋 Prerequisites

- Python 3.11+
- OpenAI API key
- Supabase account (for vector database)
- Git

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ai-pdf-chatbot-python
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   
   # Windows PowerShell
   . .\.venv\Scripts\Activate.ps1
   
   # Windows Command Prompt
   .\.venv\Scripts\activate.bat
   
   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Copy the example environment file
   cp .env.example .env
   ```

   Edit `.env` and add your API keys:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   SUPABASE_URL=your_supabase_url_here
   SUPABASE_SERVICE_ROLE_KEY=your_supabase_service_role_key_here
   
   # Optional: Configure models and settings
   DEMO_QUERY_MODEL=openai/gpt-4o-mini
   DEMO_RETRIEVER_PROVIDER=supabase
   DEMO_K=5
   ```

## 🚀 Quick Start

### Option 1: Run the Complete Application (Recommended)

1. **Start the frontend server**
   ```bash
   cd frontend
   uvicorn app.main:app --reload --port 3000
   ```

2. **Open your browser**
   Navigate to `http://localhost:3000`

3. **Upload PDFs and start chatting!**

### Option 2: Run Backend Only (LangGraph Dev Server)

1. **Start the LangGraph development server**
   ```bash
   cd backend
   langgraph dev
   ```

2. **Access the LangGraph UI**
   Navigate to `http://localhost:2024`

### Option 3: Command Line Demo

1. **Run the demo script**
   ```bash
   cd backend
   python demo.py "What is this document about?"
   ```

## 📁 Project Structure

```
ai-pdf-chatbot-python/
├── backend/                    # LangGraph backend
│   ├── src/
│   │   ├── ingestion_graph/    # PDF processing workflow
│   │   ├── retrieval_graph/    # Chat and retrieval workflow
│   │   └── shared/            # Common utilities
│   ├── tests/                 # Test suite
│   ├── demo.py               # Command line demo
│   └── langgraph.json        # LangGraph configuration
├── frontend/                  # FastAPI web interface
│   ├── app/
│   │   ├── main.py           # FastAPI application
│   │   └── templates/        # HTML templates
│   └── requirements.txt
├── requirements.txt          # Main dependencies
└── README.md                # This file
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| `OPENAI_API_KEY` | OpenAI API key for language models | Yes | - |
| `SUPABASE_URL` | Supabase project URL | Yes | - |
| `SUPABASE_SERVICE_ROLE_KEY` | Supabase service role key | Yes | - |
| `DEMO_QUERY_MODEL` | Model for query processing | No | `openai/gpt-4o-mini` |
| `DEMO_RETRIEVER_PROVIDER` | Vector database provider | No | `supabase` |
| `DEMO_K` | Number of documents to retrieve | No | `5` |

### LangGraph Configuration

The backend uses LangGraph for orchestrating AI workflows:

- **Ingestion Graph**: Processes PDFs and stores them in vector database
- **Retrieval Graph**: Handles user queries with context retrieval and AI responses

## 🧪 Testing

Run the test suite:

```bash
cd backend
pytest
```

## 📚 API Reference

### Frontend API Endpoints

- `GET /` - Main web interface
- `POST /api/ingest` - Upload and process PDF documents
- `POST /api/chat` - Stream chat responses via SSE

### Backend LangGraph Graphs

- `ingestion_graph` - Document processing workflow
- `retrieval_graph` - Query and response workflow

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [LangChain](https://langchain.com/) for the AI framework
- [LangGraph](https://langchain.com/langgraph) for workflow orchestration
- [FastAPI](https://fastapi.tiangolo.com/) for the web framework
- [Supabase](https://supabase.com/) for vector database
- [OpenAI](https://openai.com/) for language models

## 🆘 Support

If you encounter any issues or have questions:

1. Check the [Issues](../../issues) page
2. Review the documentation in the `backend/` and `frontend/` directories
3. Create a new issue with detailed information about your problem

---

**Happy chatting with your PDFs! 📄💬**
