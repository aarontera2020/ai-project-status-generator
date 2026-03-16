# AI Project Status Generator

## Live Demo
https://ai-project-status-generator.streamlit.app/

## Application Preview

![App Screenshot](screenshot.png)

A simple AI-powered tool that converts raw project updates into an executive-ready status report.

This application uses the OpenAI API to analyze project updates and generate:

- Executive Summary
- Risks
- Next Steps

The app is built with Python and Streamlit and deployed online.

---

## Example

### Input

Engineering completed API integration.  
QA testing delayed by two days due to environment issues.  
Marketing requested earlier launch timeline.  
Budget concerns raised for additional contractors.

### Output

**Executive Summary**

Engineering completed API integration, but QA delays and marketing timeline pressure introduce potential schedule risk.

**Risks**

- QA testing delay  
- Timeline pressure from marketing  
- Contractor budget concerns  

**Next Steps**

- Resolve QA environment issues  
- Align launch expectations with marketing  
- Review contractor budget impact  

---

## Tech Stack

- Python
- OpenAI API
- Streamlit
- Git
- GitHub
- Streamlit Community Cloud

---

## How to Run Locally

1. Clone the repository

```
git clone <your-repo-url>
```

2. Install dependencies

```
pip install -r requirements.txt
```

3. Create a `.env` file and add your OpenAI API key

```
OPENAI_API_KEY=your_api_key_here
```

4. Run the application

```
streamlit run status_app.py
```

---

## Live Demo

Link to the deployed Streamlit application.

---

## Author

Aaron Clough