# Taskbridge
cd # Flask Task API

Simple Flask API using **JWT Authentication** and **PostgreSQL** for managing tasks.

## Setup

1. Create `.env` file:

```
DB_URL=postgresql://user:password@localhost:5432/task_db
JWT_SECRET_KEY=your_secret_key
```

2. Install dependencies:

```
pip install -r requirements.txt
```

3. Run:

```
python app.py
```


## Endpoints

| Method | Endpoint                  | Description                |
| ------ | ------------------------- | -------------------------- |
| POST   | `/auth/login`             | Get JWT token              |
| POST   | `/tasks`                  | Create task (JWT required) |
| GET    | `/get_all_tasks`          | Fetch all tasks            |
| PUT    | `/update_tasks/<task_id>` | Update task                |

## Notes

* Use login creds: **hari / password123**
* Add token as `Authorization: Bearer <JWT>`
* Schema name: `task_schema`, Table: `tasks`

---

## Python SDK Client

A lightweight SDK (`taskbridge_client.py`) is included to simplify communication with the API.

### Example Usage

```python
from sdk.taskbridge_client import TaskBridgeClient

client = TaskBridgeClient(base_url="http://127.0.0.1:5000")
client.login("hari", "password123")
client.create_task("Setup API", "Build the TaskBridge backend")
print(client.get_tasks())
```

### Features

* Handles authentication internally (stores JWT token)
* Provides reusable methods for API interaction
* Uses the `requests` library for HTTP communication

Run your SDK test file after starting the backend:

```
python test_client.py
```

