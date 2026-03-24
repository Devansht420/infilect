# Largest Rectangle in Matrix API

## Overview
This project exposes a FastAPI service to compute the largest rectangle formed by identical numbers in a 2D matrix. It also logs all requests, responses, and turnaround times in a database for analysis.

---

## Tech Stack
- FastAPI
- Python
- SQLAlchemy (ORM)
- MySQL
- Uvicorn
- Deployment -
  - AWS EC2
  - RDS for SQL

---

## Local Setup

### 1. Clone the repository
```bash
git clone <repo-url>
cd infilect
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create `.env` file
```
DATABASE_URL=mysql+pymysql://<user>:<password>@localhost:3306/rectangle_db
```

### 5. Run the server
```bash
uvicorn main:app --reload
```

### 6. Access API docs
```
http://127.0.0.1:8000/docs
```

---

## Endpoints

### POST `/largest-rectangle`
- Input: JSON matrix
- Output: largest rectangle (number and area)

Example:
```json
{
  "matrix": [[1,1,1],[1,1,1]]
}
```

---

### GET `/logs`
- Returns all stored request/response logs with turnaround time

---

## Workflow (High Level)

1. Client sends matrix via POST request
2. Service processes matrix using histogram + stack approach
3. Computes largest rectangle for each unique number
4. Stores request, response, and execution time in database
5. Returns result to client

---

## AWS Deployment

| Method | Endpoint |
|--------|----------|
| POST | http://51.20.6.148:8001/largest-rectangle |
| GET | http://51.20.6.148:8001/logs |
