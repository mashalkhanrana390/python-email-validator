# 📧 Python Email Validator Dashboard

**Developed by Mashal Khan**

A Python-based Email Validator Dashboard built with **Streamlit**. This project helps users check whether an email address has a valid format through a simple and user-friendly dashboard.

## 🚀 Features

- **Email Validation** – Check email address format.
- **Dashboard Interface** – Clean and easy-to-use interface.
- **Single Email Check** – Validate one email address at a time.
- **Validation History** – View previously checked emails during the current session.
- **Statistics** – View total, valid, and invalid email counts.
- **CSV Download** – Download validation history as a CSV file.
- **Python-Based** – Built using Python and Streamlit.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Regular Expressions (Regex)

## 📂 Project Structure

```text
Email-Validator/
│
├── main.py              # Main Streamlit dashboard
├── validator.py         # Email validation logic
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation
```

## 💻 Installation Guide

### 1. Install Python

Download and install Python from:

https://www.python.org/downloads/

Check your Python installation:

```bash
python --version
```

### 2. Download the Project

Clone the GitHub repository:

```bash
git clone https://github.com/mashalkhanrana390/python-email-validator.git
```

### 3. Open the Project Folder

```bash
cd python-email-validator
```

### 4. Open in VS Code

```bash
code .
```

### 5. Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Dashboard

```bash
python -m streamlit run main.py
```

The dashboard will open in your browser.

If it does not open automatically, visit:

```text
http://localhost:8501
```

## 📧 How to Use

1. Run the project using Streamlit.
2. Open the Email Validator Dashboard.
3. Enter an email address in the input field.
4. Click the validation button.
5. View the validation result.
6. Check your validation history and statistics.
7. Download the history as a CSV file if needed.

## 🔍 Example

| Email Address | Result |
|---|---|
| mashal@gmail.com | Valid format |
| user@yahoo.com | Valid format |
| mashal123 | Invalid format |
| user@ | Invalid format |

## ⚙️ Email Validation Logic

The project uses **Regular Expressions (Regex)** in Python to check the basic structure of an email address.

It checks the email format, but it does not verify whether:
- The email account actually exists.
- The domain accepts emails.
- The email address can receive messages.

## 📊 Project Purpose

The purpose of this project is to practice Python programming, regular expressions, and building interactive dashboards with Streamlit.

It is a beginner-friendly project for learning how Python can be used to build practical applications.

## 🔮 Future Improvements

- Bulk email validation.
- Upload email lists using CSV or Excel.
- Duplicate email detection.
- Export validation reports.
- Advanced email domain checks.
- Improved dashboard features.

## 👨‍💻 Developer

**Mashal Khan**

- AI Student
- Python Programmer
- Future AI Engineer

**GitHub:**  
https://github.com/mashalkhanrana390

**Repository:**  
https://github.com/mashalkhanrana390/python-email-validator

## 📜 License

This project is open-source and available for educational and learning purposes.

---

⭐ **If you like this project, give the repository a star on GitHub!**

**Developed with Python by Mashal Khan.**
