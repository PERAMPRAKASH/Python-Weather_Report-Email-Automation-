# 🌦️ Weather App – Automated Hourly Weather Email Reports

A Python-based weather automation project that fetches real-time weather information using the **OpenWeatherMap API** and automatically sends weather reports to an email address through **Gmail SMTP**.

The application is deployed using **GitHub Actions**, which executes the Python script automatically every hour. It also supports manual execution directly from the GitHub Actions tab.

---

## 📌 Project Overview

The main objective of this project is to understand how APIs work and how Python can be used to automate real-world tasks.

Instead of manually checking the weather every time, this application:

1. Connects to the OpenWeatherMap API.
2. Fetches real-time weather information for Hyderabad.
3. Extracts important weather details.
4. Creates an email containing the weather report.
5. Sends the report using Gmail SMTP.
6. Runs automatically every hour using GitHub Actions.

**The entire process is automated and does not require my computer to remain switched on.**

---

## 🚀 Features

- Fetches real-time weather information.
- Displays temperature in Celsius.
- Retrieves weather conditions, humidity, and wind speed.
- Sends automated weather reports through Gmail.
- Executes automatically every hour using GitHub Actions.
- Supports manual execution through the GitHub Actions workflow.
- Uses GitHub Secrets to securely manage sensitive credentials.
- Includes error handling for unsuccessful API requests.
- Supports local execution and cloud-based execution.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Requests | Making HTTP API requests |
| OpenWeatherMap API | Fetching real-time weather data |
| JSON | Processing API responses |
| SMTP | Sending emails |
| Gmail | Email delivery |
| GitHub | Source code hosting |
| GitHub Actions | Workflow automation and scheduling |
| GitHub Secrets | Secure credential management |
| YAML | Configuring GitHub Actions workflows |

---

## 🏗️ Project Architecture

```text
                 GitHub Actions
                       |
                       |
              Scheduled Execution
                 (Every Hour)
                       |
                       v
                 main.py
                       |
                       v
             OpenWeatherMap API
                       |
                       v
              Weather JSON Data
                       |
                       v
             Extract Weather Details
                       |
                       v
               Create Email
                       |
                       v
                Gmail SMTP
                       |
                       v
             Weather Report Email
```

---

## 📂 Project Structure

```text
Weather-App-Python-with-API/
│
├── .github/
│   └── workflows/
│       └── weather.yml
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

**Important:** Credential files are maintained locally and are excluded from Git tracking.

Local credential files:

```text
api_key.txt
gmail_password.txt
```

These files are not uploaded to the public GitHub repository.

---

## 🔑 API Integration – OpenWeatherMap

I used the OpenWeatherMap Current Weather API to retrieve real-time weather information.

**API endpoint:**

```text
https://api.openweathermap.org/data/2.5/weather
```

The application sends an HTTP GET request with the following parameters:

- `appid` – API authentication key.
- `q` – City name.
- `units` – Temperature measurement unit (metric).

Example:

```python
params = {
    "appid": API_KEY,
    "q": CITY,
    "units": "metric"
}

response = requests.get(BASE_URL, params=params, timeout=10)
response.raise_for_status()

weather_data = response.json()
```

The API returns weather information in JSON format, which is processed using Python.

---

## 📧 Email Automation – Gmail SMTP

I integrated Gmail SMTP to send weather reports automatically.

The application uses:

- SMTP server: `smtp.gmail.com`
- Port: `587`
- TLS encryption using `starttls()`
- Gmail App Password for authentication.
- Python's `smtplib` and `email.message` modules.

The email contains:

- City name
- Temperature
- Weather description
- Humidity
- Wind speed

Example email structure:

```text
Subject: Hourly Weather Report - Hyderabad

Hello Prakash,

Here is your hourly weather report.

City: Hyderabad
Temperature: XX °C
Weather: Clear sky
Humidity: XX %
Wind Speed: XX m/s

Have a great day!

Automated Weather Application
```

**Security note:** Gmail App Passwords are used instead of normal Gmail account passwords.

---

## ⚙️ GitHub Actions – Workflow Automation

I deployed the application using GitHub Actions so that it can execute automatically without requiring my local machine to run continuously.

The workflow configuration is maintained in:

```text
.github/workflows/weather.yml
```

### Workflow configuration

The workflow performs the following operations:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs the required dependencies.
4. Reads credentials from GitHub Secrets.
5. Executes `main.py`.
6. Completes the workflow after sending the email.

### Scheduling

The workflow uses the following cron expression:

```yaml
schedule:
  - cron: "17 * * * *"
```

This schedules execution at 17 minutes past every hour in UTC, equivalent to 47 minutes past every hour in Indian Standard Time (IST).

GitHub scheduled workflows may occasionally start later than the scheduled time.

### Manual execution

I also configured:

```yaml
workflow_dispatch:
```

This allows me to manually trigger the application from:

**GitHub Repository → Actions → Hourly Weather Email Automation → Run workflow**

The workflow runs once per execution and exits. GitHub Actions handles the hourly scheduling instead of keeping a Python infinite loop running.

---

## 🔐 Security Configuration – GitHub Secrets

One important part of this project was learning how to manage sensitive information securely.

Instead of hardcoding API keys, passwords, and email addresses inside the Python source code, I configured GitHub Secrets.

The following four repository secrets are configured:

| Secret Name | Purpose |
|---|---|
| `OPENWEATHER_API_KEY` | OpenWeatherMap API authentication |
| `GMAIL_APP_PASSWORD` | Gmail SMTP authentication |
| `SENDER_EMAIL` | Sender email address |
| `RECEIVER_EMAIL` | Receiver email address |

These secrets are accessed inside the GitHub Actions workflow through environment variables.

Example:

```yaml
env:
  OPENWEATHER_API_KEY: ${{ secrets.OPENWEATHER_API_KEY }}
  GMAIL_APP_PASSWORD: ${{ secrets.GMAIL_APP_PASSWORD }}
  SENDER_EMAIL: ${{ secrets.SENDER_EMAIL }}
  RECEIVER_EMAIL: ${{ secrets.RECEIVER_EMAIL }}
```

In Python, I retrieve these values using:

```python
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")
```

I also implemented a helper function to retrieve API credentials and Gmail App Passwords from environment variables or local credential files when running the application locally.

### .gitignore configuration

To prevent accidental uploads of sensitive files, I configured `.gitignore`:

```gitignore
api_key.txt
gmail_password.txt
__pycache__/
.env
```

This ensures that the local credential files are excluded from Git tracking.

**Security practice:** Never upload API keys, passwords, Gmail App Passwords, or other sensitive credentials to a public repository.

---

## 💻 Running the Project Locally

### Prerequisites

- Python 3.12
- OpenWeatherMap API key
- Gmail account with 2-Step Verification enabled
- Gmail App Password

### Step 1: Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the project directory

```bash
cd Weather-App-Python-with-API
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure credentials

Create two local files:

**api_key.txt**

```text
YOUR_OPENWEATHERMAP_API_KEY
```

**gmail_password.txt**

```text
YOUR_GMAIL_APP_PASSWORD
```

Set the sender and receiver email addresses as environment variables.

For Windows PowerShell:

```powershell
$env:SENDER_EMAIL="your_sender@gmail.com"
$env:RECEIVER_EMAIL="your_receiver@gmail.com"
```

### Step 5: Execute the application

```bash
python main.py
```

If everything is configured correctly, the application fetches weather information and sends an email report.

---

## 📦 Dependencies

The project uses the following Python package:

**requirements.txt**

```text
requests
```

Other modules such as `os`, `smtplib`, and `email.message` are part of Python's standard library.

---

## 📚 What I Learned From This Project

This project helped me understand several practical concepts beyond writing basic Python programs.

### 1. Python Concepts

- Working with external Python libraries.
- Installing packages using pip.
- Using environment variables with `os.getenv()`.
- Reading local files using file handling.
- Creating reusable functions.
- Exception handling and validation.
- Working with JSON data.
- Sending emails using Python.

### 2. API Concepts

- Understanding what an API is and how it works.
- Understanding HTTP GET requests.
- Working with API endpoints.
- Passing query parameters.
- Understanding API authentication using API keys.
- Handling HTTP responses and status codes.
- Processing JSON responses.
- Understanding common API errors such as 401 and 404.

### 3. Email Automation

- Understanding SMTP.
- Connecting to an SMTP server.
- Using TLS encryption.
- Authenticating with Gmail App Passwords.
- Creating email messages dynamically.
- Sending emails programmatically.

### 4. GitHub and GitHub Actions

- Creating and managing GitHub repositories.
- Uploading project files to GitHub.
- Understanding public and private repositories.
- Configuring GitHub Actions workflows.
- Understanding YAML configuration files.
- Scheduling automated tasks using cron expressions.
- Triggering workflows manually using `workflow_dispatch`.
- Managing environment variables and repository secrets.

### 5. Security Best Practices

- Avoiding hardcoded credentials.
- Using GitHub Secrets.
- Using `.gitignore` to exclude sensitive files.
- Separating application code from configuration.
- Understanding the importance of checking Git history before publishing a repository.

### 6. Automation Concepts

- Understanding scheduled execution.
- Running Python scripts in a cloud environment.
- Automating tasks without keeping a local computer running.
- Understanding the difference between continuous execution and scheduled execution.

---

## 🔍 Problems Faced and How I Solved Them

During development, I encountered and resolved several issues:

| Problem | Solution |
|---|---|
| Requests module was missing | Installed using `python -m pip install requests` |
| Incorrect API endpoint caused 404 | Corrected the OpenWeatherMap API endpoint |
| API authentication returned 401 | Checked and corrected the API key |
| Script executed without doing anything | Added the `if __name__ == "__main__": main()` entry point |
| Application kept running in an infinite loop | Changed it to execute once and exit |
| Credentials needed to be protected | Implemented environment variables and GitHub Secrets |
| Email configuration was hardcoded | Moved sender and receiver email addresses into GitHub Secrets |
| Needed automatic execution without a local machine | Configured hourly GitHub Actions scheduling |

---

## ✅ Project Status

<details>
<summary>Completed tasks</summary>

- [x] Integrated OpenWeatherMap API.
- [x] Retrieved real-time weather information.
- [x] Processed JSON API responses.
- [x] Integrated Gmail SMTP.
- [x] Sent weather reports through email.
- [x] Tested local execution successfully.
- [x] Created GitHub repository.
- [x] Configured requirements.txt.
- [x] Configured .gitignore.
- [x] Created GitHub Actions workflow.
- [x] Configured hourly scheduling.
- [x] Enabled manual workflow execution.
- [x] Configured all four GitHub repository secrets.
- [x] Successfully tested cloud execution.
- [x] Verified receipt of automated weather report emails.
- [x] Published the repository as public.

</details>

---

## 🎯 Future Improvements

Some enhancements I would like to explore:

- Support multiple cities.
- Send weather alerts for extreme weather conditions.
- Add weather forecasts for upcoming days.
- Generate HTML-formatted email reports.
- Store historical weather data in a database.
- Create a dashboard to visualize weather trends.
- Add structured logging and improved error notifications.
- Explore more advanced automation and workflow orchestration tools.

---

## 👨‍💻 Author

**Prakash Peram**

B.Tech – Computer Science and Engineering (AI & ML)

Interested in Python Development, Data Engineering, APIs, Automation, and AI Engineering.

---

⭐ If you find this project useful, feel free to explore the repository and share your feedback!
