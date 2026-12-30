
<div align="center">

# README GENERATOR

### Generate Professional GitHub Documentation with AI

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=18&pause=1200&color=00D9FF&center=true&vCenter=true&width=650&lines=Documentation+Made+Simple.;Powered+by+Generative+AI.;Create+Professional+README+Files." alt="Typing animation"/>

<p>
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
<img src="https://img.shields.io/badge/Groq-AI-000000?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Llama_3.3-LLM-00D9FF?style=for-the-badge"/>
</p>

**Turn your project details into structured GitHub documentation using AI.**

</div>

---

## Overview

README Generator is an AI-powered web application that helps developers create professional GitHub README files from their project information.

Built with Python and Streamlit, the application uses the Groq API and Llama 3.3 70B Versatile model to generate formatted Markdown documentation.

Users provide project details such as the project name, description, features, installation instructions, usage information, technology stack and license selection.

The application processes these inputs and generates a README that can be viewed and downloaded.

## Features

- **AI-Powered Generation:** Generate README content using a large language model.
- **Project Information Input:** Enter project name and description.
- **Feature Documentation:** Provide individual project features.
- **Installation Instructions:** Include installation information.
- **Usage Documentation:** Describe how the project is used.
- **Technology Stack:** Specify technologies used.
- **License Selection:** Choose from available license options.
- **Markdown Output:** Display generated documentation in Markdown format.
- **Download README:** Download the generated file as `README.md`.
- **Dark User Interface:** Simple and clean Streamlit interface.

## How It Works

```text
      PROJECT DETAILS
             |
             v
       USER INPUT
             |
             v
       STREAMLIT UI
             |
             v
        GROQ API
             |
             v
     LLAMA 3.3 70B
             |
             v
     MARKDOWN OUTPUT
             |
             v
       DOWNLOAD
        README.md
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive web interface |
| Groq API | AI inference |
| Llama 3.3 70B Versatile | README generation |
| python-dotenv | Environment variable management |

## Application Interface

The application provides input fields for:

1. Project name
2. Project description
3. Features
4. Installation steps
5. Usage instructions
6. Technology stack
7. License selection

After entering the details, users can generate and download their README.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/VishnuA-ai/Readme-Generator.git
```

### 2. Navigate to the directory

```bash
cd Readme-Generator
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Groq API Key

Create a `.env` file in the project directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com/

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Project Structure

```text
Readme-Generator/
│
├── app.py
├── requirements.txt
├── README.md
└── .env
```

## Security

- Keep API credentials in environment variables.
- Never upload your `.env` file to GitHub.
- Do not expose API keys in screenshots or source code.
- Review AI-generated documentation before publishing it.

## Future Improvements

- GitHub repository integration.
- Automatic project structure detection.
- Multiple README templates.
- README preview editor.
- Automatic technology stack detection.
- Additional documentation formats.
- Customizable README themes.

## Author

**Vishnu A**

B.Tech Artificial Intelligence & Data Science

GitHub: https://github.com/VishnuA-ai

---

<div align="center">

### BUILDING WITH AI. DOCUMENTING WITH INTELLIGENCE.

*Making developer documentation simpler and smarter.*

</div>
