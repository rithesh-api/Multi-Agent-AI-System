# Multi-Agent AI System

AI/ML Project – Multi-Agent AI System using Python.

## 1. Project Description

The Multi-Agent AI System is a Python-based application that uses multiple specialized AI agents to work together, process tasks, analyze information, and generate responses.

## 2. Software Requirements

- Python 3
- Git
- Visual Studio Code
- Internet connection

## 3. Libraries and Dependencies

The project uses the following Python libraries:

- Streamlit
- Python-dotenv
- Requests
- Pandas
- SQLAlchemy

## 4. Environment Setup

1. Install Python and Git.
2. Install Visual Studio Code.
3. Clone the GitHub repository.
4. Open the project folder in VS Code.
5. Create and activate a virtual environment.

Create virtual environment:

```bash
python -m venv venv
```

Activate on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## 6. Environment Variables

Create a `.env` file in the project root directory.

Required API configuration will be added when the AI service provider is selected.

Do not upload API keys, passwords, or other sensitive information to GitHub.

## 7. Run the Project

Main entry-point file: `app.py`

Run the application using:

```bash
streamlit run app.py
```

The application will be available in your web browser once the application code is implemented.

## 8. Project Structure

```text
Multi-Agent-AI-System/
│
├── agents/
├── config/
├── database/
├── tests/
├── utils/
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 9. Project Status

Currently under development.

