# AI Resume File Assistant

An AI-powered Resume File Assistant built using **Python and Google Gemini**. The application uses LLM Function Calling to interact with resume documents, allowing users to read, search, list, and generate summaries of resumes using natural-language instructions.

Instead of manually opening multiple resume files, users can simply ask the assistant questions such as:


- List all resumes available in the resumes folder.
- Find all resumes mentioning Python experience.
- Read a candidate's resume and explain their skills.
- Find candidates having both Java and Spring Boot skills.
- Generate a summary of a resume and save it as a text file.

---

## 1. Project Overview

The AI Resume File Assistant demonstrates how Large Language Models (LLMs) can interact with external Python functions to perform real-world file operations.

The application integrates Google Gemini with custom Python file-system tools. Based on the user's request, Gemini automatically selects and invokes the appropriate tools.

The application supports three resume formats:

- PDF (`.pdf`)
- Microsoft Word (`.docx`)
- Text (`.txt`)

## 2. Learning Objectives

This project demonstrates the following concepts:

- Understanding LLM Function Calling and tool usage.
- Implementing structured Python tool interfaces.
- Performing file input/output operations programmatically.
- Extracting text from PDF, DOCX, and TXT documents.
- Searching and validating document content.
- Integrating Google Gemini with Python applications.
- Processing natural-language requests using an LLM.

## 3. Features

### File System Operations

| Feature | Description |
|---|---|
| Read Resume | Extracts text content and metadata from PDF, DOCX, and TXT files. |
| List Resumes | Lists available resume files with their metadata. |
| Filter Files | Filters files based on extensions such as PDF, TXT, and DOCX. |
| Write Files | Creates text files and automatically creates directories when required. |
| Search Resumes | Searches for keywords and returns matching content with surrounding context. |

### AI-Powered Features

- Natural-language interaction with Google Gemini.
- Automatic Python function calling.
- Search across multiple resume documents.
- Identify candidates based on required skills.
- Extract candidate skills and professional experience.
- Generate structured resume summaries.
- Save generated summaries into the output directory.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API | LLM integration |
| Google Gen AI SDK | Gemini function calling |
| PyPDF | PDF text extraction |
| Python-docx | DOCX text extraction |
| Python-dotenv | Environment variable management |
| IntelliJ IDEA | Development environment |

## 5. Project Architecture

The application follows a simple tool-based architecture.

```text
                  USER
                    |
                    v
           Natural Language Query
                    |
                    v
              GEMINI LLM
                    |
                    v
           FUNCTION CALLING
                    |
        +-----------+-----------+
        |           |           |
        v           v           v
    read_file   list_files  search_in_file
        |           |           |
        |           |           |
        +-----------+-----------+
                    |
                    v
                write_file
                    |
                    v
              FILE SYSTEM
                    |
          +---------+---------+
          |                   |
          v                   v
       resumes/             output/
          |                   |
     PDF/DOCX/TXT       Summary TXT files
```

### How It Works

1. The user enters a natural-language request.
2. Gemini understands the request and determines which tools are required.
3. Gemini invokes the appropriate Python functions.
4. Python executes the requested file operations.
5. Tool results are returned to Gemini.
6. Gemini processes the results and generates a user-friendly response.

## 6. Project Structure

```text
AIResumeFileAssistant/
│
├── resumes/
│   ├── alex_wilson.pdf
│   ├── david_miller.pdf
│   ├── john_doe.txt
│   ├── priya_sharma.docx
│   ├── rahul_kumar.docx
│   └── sarah_smith.txt
│
├── output/
│   └── john_doe_summary.txt
│
├── fs_tools.py
├── llm_file_assistant.py
├── test_fs_tools.py
├── test_openai.py
│
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

**Note:** The `output/` directory is created automatically when the application starts. Generated summary files are stored in this directory.

## 7. Installation and Setup

Follow these steps to run the project locally.

### Prerequisites

Make sure you have installed:

- Python 3.10 or above.
- IntelliJ IDEA or another Python-compatible IDE.
- A Google Gemini API key.
- Git (optional, for cloning the repository).

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd AIResumeFileAssistant
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment.

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
.venv\Scripts\activate.bat
```

### Step 3: Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### Step 4: Configure Gemini API Key

The application uses Google Gemini for LLM integration.

Get your API key from:

https://aistudio.google.com/apikey

Create a `.env` file in the project root directory.

Add the following configuration:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace `your_gemini_api_key` with your actual Gemini API key.

**Important:** Never upload your `.env` file or API key to GitHub.

### Step 5: Add Resume Files

Place your PDF, DOCX, and TXT resume files inside the `resumes/` directory.

Sample resume files are included in the project for testing purposes.

### Step 6: Run the Application

Execute:

```bash
python llm_file_assistant.py
```

The application will start and display the AI Resume File Assistant interface.

## 8. Available Python Tools

The project implements four core file-system tools in `fs_tools.py`.

### 1. read_file(filepath: str) → dict

Reads resume documents and extracts their text content.

**Supported formats:**
- PDF
- DOCX
- TXT

Returns:
- Success or failure status.
- Extracted text content.
- File metadata.
- Error information when applicable.

### 2. list_files(directory: str, extension: str = None) → list

Lists files available in the specified directory.

Returns:
- Filename.
- File path.
- File extension.
- File size.
- Last modified date.

Supports filtering by file extension.

### 3. write_file(filepath: str, content: str) → dict

Writes generated content into a file.

Features:
- Creates directories if they do not exist.
- Writes text content.
- Returns file creation status and metadata.

### 4. search_in_file(filepath: str, keyword: str) → dict

Searches for keywords within resume documents.

Features:
- Case-insensitive searching.
- Identifies multiple occurrences.
- Returns matching positions.
- Provides surrounding text for context.

## 9. Example Usage

After starting the application, enter natural-language queries.

### Example 1: List All Resumes

**User:**

```text
List all resumes available in the resumes folder.
```

**Assistant:**

Lists all available resume files with their formats, sizes, and modification dates.

### Example 2: Search by Skills

**User:**

```text
Find all resumes mentioning Python experience.
```

**Assistant:**

Searches the available resume documents and identifies candidates whose resumes mention Python.

### Example 3: Read a Resume

**User:**

```text
Read Priya Sharma's resume and explain her skills and experience.
```

**Assistant:**

Extracts the resume content and provides a structured explanation of her profile, skills, experience, and education where available.

### Example 4: Search Multiple Skills

**User:**

```text
Find all resumes that have both Java and Spring Boot skills.
Show the candidate names and their experience.
```

**Assistant:**

Searches all available resumes and identifies candidates matching both requested skills.

### Example 5: Generate a Resume Summary

**User:**

```text
Generate a summary for john_doe.txt and save it.
```

**Assistant:**

1. Reads John Doe's resume.
2. Extracts profile, skills, experience, and education.
3. Generates a structured summary.
4. Saves the summary to:

```text
output/john_doe_summary.txt
```

## 10. Testing

The project includes `test_fs_tools.py` to test the core file-system operations independently of the LLM.

Run:

```bash
python test_fs_tools.py
```

The tests cover:

- Writing a sample resume.
- Reading resume content.
- Listing available files.
- Filtering files by extension.
- Searching keywords.
- Reading PDF, DOCX, and TXT files.

The LLM integration can be tested by running:

```bash
python llm_file_assistant.py
```

Example test scenarios:

| Test Scenario | Expected Result |
|---|---|
| List all resumes | Displays available resume files |
| Read a PDF resume | Extracts PDF text |
| Read a DOCX resume | Extracts Word document text |
| Search Python | Finds matching resumes |
| Search Java and Spring Boot | Identifies candidates with both skills |
| Generate summary | Creates a summary text file |

## 11. Error Handling and Security

The application includes error handling for file operations and LLM requests.

Important considerations:

- Validates file paths to restrict access to permitted directories.
- Handles missing files.
- Handles unsupported file formats.
- Reports file-reading and writing errors.
- Uses environment variables to store API credentials.
- Keeps the Gemini API key outside the source code.

## 12. Future Enhancements

Potential improvements include:

- Adding a web-based user interface.
- Supporting additional document formats.
- Extracting structured candidate information into JSON.
- Ranking candidates based on job descriptions.
- Implementing advanced semantic resume search.
- Supporting multiple LLM providers.
- Generating downloadable candidate comparison reports.

## 13. Author

**Project:** AI Resume File Assistant

**Category:** Python | Generative AI | LLM Function Calling | File System Automation

---

## 14. License

This project is developed for educational and practice purposes.
