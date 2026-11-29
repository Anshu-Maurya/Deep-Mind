# DeepMind – AI Document Assistant

DeepMind is an AI-powered document question-answering application built using Retrieval-Augmented Generation (RAG).

It allows users to ask questions related to the **Indian Constitution** **and receive relevant, context-based answers using semantic search and AI.**

The project combines a React frontend with a Django REST Framework backend, ChromaDB vector storage, and AI-powered answer generation.

## Features

- Ask questions about the Indian Constitution.
- Ask questions about Indian Traffic Rules.
- Semantic search using vector embeddings.
- Document retrieval using ChromaDB.
- Context-based AI answer generation.
- React-based interactive user interface.
- Django REST Framework API integration.
- Persistent vector storage for document embeddings.

## Technology Stack

| Technology            | Purpose              |
| --------------------- | -------------------- |
| Python                | Backend programming  |
| Django                | Backend framework    |
| Django REST Framework | API development      |
| React.js              | Frontend development |
| JavaScript            | Frontend logic       |
| ChromaDB              | Vector database      |
| Sentence Transformers | Text embeddings      |
| Gemini API            | AI answer generation |

## Project Folder Structure

```text
DeepMind/
│
├── backend/
│   ├── documents/
│   │   ├── .gitkeep
│   │   ├── constitution.pdf.pdf  (Download separately)
│   │   └── traffic_rules.pdf     (Download separately)
│   │
│   ├── rag/
│   │   ├── urls.py
│   │   ├── views.py
│   │   └── vector_store.py
│   │
│   ├── manage.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── ...
│
├── .gitignore
└── README.md

## RAG Architecture

The RAG (Retrieval-Augmented Generation) pipeline is divided into different modules to keep the code organized and maintainable.

| File | Responsibility |
|---|---|
| `loader.py` | Loads PDF documents and extracts text. |
| `embedding_generator.py` | Converts text into numerical vector embeddings. |
| `vector_store.py` | Stores and manages embeddings using ChromaDB. |
| `retriever.py` | Searches for relevant document content based on user questions. |
| `views.py` | Handles API requests and connects the retrieval pipeline with AI answer generation. |
| `urls.py` | Defines API endpoints for the application. |

### RAG Workflow

1. **Document Loading:** Extracts text from PDF documents.
2. **Embedding Generation:** Converts extracted text into vector embeddings.
3. **Vector Storage:** Stores embeddings in ChromaDB.
4. **Information Retrieval:** Finds relevant content based on the user's question.
5. **AI Response:** Uses retrieved context to generate an answer.


```

Note: The structure above is illustrative. Some generated files and local environment folders are not included in GitHub.

## Requirements

Before installing the project, make sure you have:

- Python 3.11 or a compatible version supported by the project dependencies.
- Node.js and npm.
- Git.
- Gemini API key.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Anshu-Maurya/Deep-Mind.git
```

Move into the project directory:

```bash
cd Deep-Mind
```

### 2. Backend Setup

Open the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 3. Download Required PDF Documents

The original PDF documents are not included in this GitHub repository because of GitHub's file size restrictions.

Download the required documents separately.

- Indian Constitution PDF: [Add your download link]
- Indian Traffic Rules PDF: [Add your download link]

After downloading, place both PDF files inside:

```text
backend/documents/
```

Make sure the filenames match the filenames expected by the document-processing code.

### 4. Configure Environment Variables

Create a `.env` file inside the backend directory.

Add the required configuration:

```env
DEBUG=True
SECRET_KEY=your_django_secret_key
GEMINI_API_KEY=your_gemini_api_key
DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DATABASE_NAME
```

Replace the example values with your own credentials.
`DATABASE_URL` is used when configured; without it, the backend uses a local SQLite database.
Set `DATABASE_URL` in your hosting provider's environment settings when deploying with PostgreSQL.

**Important:** Never upload your `.env` file or API keys to GitHub.

### 5. Prepare the Vector Database

After placing the PDF documents in the documents folder:

- Run the existing PDF text extraction process.
- Generate embeddings using Sentence Transformers.
- Store the embeddings in ChromaDB.
- Verify that the documents are available for semantic retrieval.

Run the document-processing script provided in the project, if indexing is not performed automatically.

### 6. Run the Backend

From the backend directory:

```bash
python manage.py migrate
```

Start the Django development server:

```bash
python manage.py runserver
```

Backend default address:

```text
http://127.0.0.1:8000/
```

### 7. Frontend Setup

Open another terminal and move into the frontend directory:

```bash
cd frontend
```

Install frontend dependencies:

```bash
npm install
```

Start the React development server:

```bash
npm run dev
```

Open the local frontend URL displayed in your terminal.

## How It Works

1. Users enter a question through the React interface.
2. The frontend sends the question to the Django REST API.
3. Sentence Transformers generate an embedding for the question.
4. ChromaDB searches for relevant document content.
5. Retrieved information is provided as context to the Gemini API.
6. The AI generates an answer based on the retrieved information.
7. The answer is returned to the frontend and displayed to the user.

## Important Notes

- PDF documents must be downloaded separately.
- The documents must be placed in `backend/documents/`.
- Document embeddings must be generated before asking questions if the vector database is empty.
- A valid Gemini API key is required for AI answer generation.
- Keep API credentials private.

## Future Improvements

- Improve semantic retrieval accuracy.
- Add document evaluation and retrieval testing.
- Support additional document categories.
- Improve answer quality and source references.
- Optimize document processing and response time.



<img width="519" height="472" alt="Screenshot 2026-11-29 094759" src="https://github.com/user-attachments/assets/3e676abb-0aae-49d7-9aef-eec566d144a7" />
Initail User Interface
<img width="514" height="454" alt="Screenshot 2026-11-29 094657" src="https://github.com/user-attachments/assets/f9763372-63b6-4a61-b751-6363f63c89b6" />
Asking Question
<img width="345" height="379" alt="Screenshot 2026-11-29 094731" src="https://github.com/user-attachments/assets/01176678-4c59-4f9a-9ce8-1e8596f9e76f" />
Answer

## Download Required Documents

The PDF documents are not included in this repository because of their large file sizes. Download them from the following official government sources.

### Indian Constitution

**Download PDF:**

1. [Indian Constitution – Legislative Department, Government of India](https://www.legislative.gov.in/static/uploads/2025/07/c9fe9c9b6840524844316f74bb1c556c.pdf)

2. [Indian Constitution – National Archives of India](https://nationalarchives.nic.in/sites/default/files/2025-06/THE%20CONSTITUTION%20OF%20INDIA.pdf)

### Where to Place the Documents

After downloading, place the PDF files inside:

```text
backend/
└── documents/
    ├── constitution.pdf
    └── traffic_rules.pdf
```

**Important:** Rename the downloaded files according to the filenames expected by the backend code.

After placing the documents, run the document loader and embedding generation process to store the document embeddings in ChromaDB.



## Author

**Anshu Maurya**

GitHub: [https://github.com/Anshu-Maurya](https://github.com/Anshu-Maurya)
