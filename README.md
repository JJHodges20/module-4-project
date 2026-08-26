# Module 4 Project — REST API Exploration & Design

This project demonstrates the core REST API concepts covered throughout Module 4. It combines hands-on interaction with real public APIs and the design of a REST API for a Study Tracker application.

The project focuses on HTTP methods, endpoints, query parameters, response data, status codes, headers, authentication, error handling, resource relationships, and API design.

## Part 1 — API Explorer

The API Explorer uses Python and the `requests` library to interact with three public APIs:

- **JSONPlaceholder** — Practice with traditional REST resources, nested resources, query parameters, and POST requests.
- **Open-Meteo** — Retrieve current weather and forecast data using query parameters.
- **GitHub REST API** — Retrieve public GitHub resources, inspect rate-limit information, and handle unsuccessful requests.

The script demonstrates:

- GET requests for collections and individual resources
- Query parameters
- Nested resources
- POST requests
- HTTP status codes and reasons
- Response headers
- JSON response processing
- Connection and HTTP error handling
- Cleanly formatted API results

Detailed observations about each API are included in `api_documentation.md`.

## Part 2 — Study Tracker API Design

The second part of the project designs a REST API for a **Study Tracker** application.

The proposed application allows students to:

- Create and manage courses
- Log individual study sessions
- Set weekly study goals
- Track study progress
- Filter study sessions by course or date

The design includes four primary resources:

```text
Student
   |
   +---- Course
   |       |
   |       +---- Study Session
   |       |
   |       +---- Goal
   |
   +---- Progress
```

The API design contains:

- 3+ related resources
- One-to-many relationships
- 12+ REST endpoints
- Complete CRUD operations
- Filtering with query parameters
- Request and response schemas
- Data types
- JWT authentication planning
- Authorization rules
- HTTP error responses

The complete design is documented in `api_design.md`.

## Project Files

```text
Module-4-Project/
│
├── part1_api_exploration.py
├── api_documentation.md
├── api_design.md
├── requirements.txt
└── README.md
```

## Setup

Create and activate a virtual environment, then install the project dependencies:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run the API Explorer

```powershell
python part1_api_exploration.py
```

The script will make requests to the three APIs and display formatted information about each request and response.

## Technologies & Concepts

- Python
- `requests`
- REST APIs
- JSON
- HTTP methods
- HTTP status codes
- Request and response headers
- Query parameters
- Nested resources
- CRUD operations
- Error handling
- JWT authentication concepts
- REST API resource and endpoint design

## Purpose

The purpose of this project is to demonstrate both sides of working with REST APIs: **consuming existing APIs as a client and designing a new API from the ground up**.

By combining real API requests with the Study Tracker design exercise, the project provides practical experience understanding how REST resources, endpoints, HTTP methods, authentication, responses, and errors work together.