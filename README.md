```python
content = """# Production Script Runner (POC)

A distributed task execution system built with **FastAPI**, **Taskiq**, **Redis**, and **SQLAlchemy (MSSQL)**. This system allows you to register Python scripts in a database, execute them as background tasks, and schedule them using Cron or Intervals.

## 🚀 Features

- **Dynamic Script Registration**: Store Python code in MSSQL and execute it on-demand.
- **Distributed Task Queue**: Offload heavy script execution to Taskiq workers using Redis Stream.
- **Persistent Scheduling**: Dynamic scheduling that survives server restarts via Redis.
- **Alerting System**: Integrated SMTP (Mailtrap) for task failures.
- **Async Architecture**: Fully non-blocking I/O using `FastAPI` and `SQLAlchemy` async engine.

---

```

---

## ⚙️ Configuration (.env)

Create a `.env` file in the root directory:

```env
# Database & Redis
DATABASE_URL=mssql+aioodbc://user:password@host/dbname?driver=ODBC+Driver+17+for+SQL+Server
REDIS_URL=redis://localhost:6379

# SMTP / Mailtrap
SMTP_HOST="smtp.gmail.com"
SMTP_PORT="465"
SMTP_USER=your_mail_username
SMTP_PASSWORD=your_mail_password
ALERT_RECIPIENT=admin@company.com


```

---

## 📦 Installation

1. **Clone the repository**:
```bash
git clone <repo-url>
cd taskiq-poc

```


2. **Setup Virtual Environment**:
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

```


3. **Install Dependencies**:
```bash
pip install -r requirements.txt

```



---

## 🏃 Running the System

You can run all components (API, Worker, and Scheduler) simultaneously using the provided manager script:

```bash
cd src && python run.py

```

### Manual Components

If you prefer running them in separate terminals:

* **API**: `uvicorn app:app --reload`
* **Worker**: `python -m taskiq worker tasks.workers:broker`
* **Scheduler**: `python -m taskiq scheduler tasks.broker:scheduler`

---

## 📡 API Usage

### 1. Register a Script

**POST** `/scripts/register`

```json
{
  "name": "hello_world",
  "code": "import sys; print('Hello from the DB!'); sys.exit(0)"
}

```

### 2. Run a Script Immediately

**POST** `/run/hello_world`

```json
{
  "params": {"env": "production"}
}

```

### 3. Schedule a Script (Cron)

**POST** `/schedule/hello_world`

```json
{
  "cron": "*/15 * * * *",
  "params": {}
}

```

### 4. List Active Schedules

**GET** `/schedule/list`

---

## ⚠️ Error Handling

* **SMTP**: If a script returns a non-zero exit code or the system crashes, an email alert is sent to the `ALERT_RECIPIENT`.

