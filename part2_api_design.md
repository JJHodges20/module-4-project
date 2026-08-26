# Module 4 Project — Part 2: Study Tracker API Design

**Your Name:**  
**Date:**  

---

## Application Description

The Study Tracker app helps students organize and measure their study activity. Students can log study sessions, associate those sessions with courses, set weekly study goals, and view progress toward those goals.

The API is designed so each authenticated student can manage their own courses, study sessions, and goals while keeping their data private from other students.

---

# Section 1 — Resources

| Resource | Key Attributes |
|---|---|
| **Student** | id, name, email, created_at |
| **Course** | id, student_id, name, code, active |
| **Study Session** | id, student_id, course_id, duration_minutes, notes, studied_at |
| **Goal** | id, student_id, course_id, target_minutes_per_week, active |
| **Progress Summary** | student_id, course_id, week_start, minutes_studied, target_minutes, percent_complete |

---

# Section 2 — Relationships

### Student ↔ Course

**One-to-Many**

One student can track many courses, but each course record belongs to one student.

```text
Student
   |
   | 1:M
   v
Course
```

---

### Student ↔ Study Session

**One-to-Many**

One student can create many study sessions.

Each study session belongs to one student.

```text
Student
   |
   | 1:M
   v
Study Session
```

---

### Course ↔ Study Session

**One-to-Many**

A course can have many study sessions.

Each study session belongs to one course.

```text
Course
   |
   | 1:M
   v
Study Session
```

---

### Student ↔ Goal

**One-to-Many**

A student can create multiple goals, typically one weekly goal per course.

Each goal belongs to one student.

```text
Student
   |
   | 1:M
   v
Goal
```

---

### Course ↔ Goal

**One-to-Many**

A course can have multiple historical goals over time, although only one may be active for a given week or goal period.

Each goal belongs to one course.

```text
Course
   |
   | 1:M
   v
Goal
```

---

# Section 3 — Endpoints

## Students

| Method | URI | Description | Auth Required? |
|---|---|---|---|
| `POST` | `/students` | Create a new student account | No |
| `GET` | `/students/{student_id}` | Get a student's profile | Yes |
| `PATCH` | `/students/{student_id}` | Update a student's profile | Yes |
| `DELETE` | `/students/{student_id}` | Delete a student's account | Yes |

---

## Courses

| Method | URI | Description | Auth Required? |
|---|---|---|---|
| `POST` | `/courses` | Create a course | Yes |
| `GET` | `/courses` | List the authenticated student's courses | Yes |
| `GET` | `/courses/{course_id}` | Get a specific course | Yes |
| `PATCH` | `/courses/{course_id}` | Update a course | Yes |
| `DELETE` | `/courses/{course_id}` | Delete a course | Yes |

---

## Study Sessions

| Method | URI | Description | Auth Required? |
|---|---|---|---|
| `POST` | `/study_sessions` | Log a new study session | Yes |
| `GET` | `/study_sessions` | List the authenticated student's study sessions | Yes |
| `GET` | `/study_sessions/{session_id}` | Get a specific study session | Yes |
| `PATCH` | `/study_sessions/{session_id}` | Update a study session | Yes |
| `DELETE` | `/study_sessions/{session_id}` | Delete a study session | Yes |

### Filtering Endpoint

```text
GET /study_sessions?course_id=12&start_date=2026-08-01&end_date=2026-08-31
```

Filters the authenticated student's study sessions by course and/or date range.

Possible query parameters:

| Parameter | Type | Description |
|---|---|---|
| `course_id` | integer | Only return sessions for a specific course |
| `start_date` | date | Only return sessions on or after this date |
| `end_date` | date | Only return sessions on or before this date |

---

## Goals

| Method | URI | Description | Auth Required? |
|---|---|---|---|
| `POST` | `/goals` | Create a weekly study goal | Yes |
| `GET` | `/goals` | List the student's goals | Yes |
| `GET` | `/goals/{goal_id}` | Get a specific goal | Yes |
| `PATCH` | `/goals/{goal_id}` | Update a goal | Yes |
| `DELETE` | `/goals/{goal_id}` | Delete a goal | Yes |

---

## Progress

| Method | URI | Description | Auth Required? |
|---|---|---|---|
| `GET` | `/students/{student_id}/progress` | Get overall study progress for a student | Yes |
| `GET` | `/courses/{course_id}/progress` | Get progress for a specific course | Yes |

---

# Section 4 — Request/Response Schemas

## POST `/study_sessions` — Create a New Study Session

### Request Body

```json
{
  "course_id": 12,
  "duration_minutes": 90,
  "notes": "Reviewed SQL joins and practiced query exercises.",
  "studied_at": "2026-08-26T19:00:00Z"
}
```

### Field Types

| Field | Type | Required? |
|---|---|---|
| `course_id` | integer | Yes |
| `duration_minutes` | integer | Yes |
| `notes` | string | No |
| `studied_at` | datetime | Yes |

### Success Response — `201 Created`

```json
{
  "id": 301,
  "student_id": 45,
  "course_id": 12,
  "duration_minutes": 90,
  "notes": "Reviewed SQL joins and practiced query exercises.",
  "studied_at": "2026-08-26T19:00:00Z",
  "created_at": "2026-08-26T20:31:00Z"
}
```

---

## POST `/goals` — Create a Weekly Goal

### Request Body

```json
{
  "course_id": 12,
  "target_minutes_per_week": 420,
  "active": true
}
```

### Field Types

| Field | Type | Required? |
|---|---|---|
| `course_id` | integer | Yes |
| `target_minutes_per_week` | integer | Yes |
| `active` | boolean | No |

### Success Response — `201 Created`

```json
{
  "id": 88,
  "student_id": 45,
  "course_id": 12,
  "target_minutes_per_week": 420,
  "active": true,
  "created_at": "2026-08-26T20:35:00Z"
}
```

---

## GET `/study_sessions/{session_id}`

### Response — `200 OK`

```json
{
  "id": 301,
  "student_id": 45,
  "course_id": 12,
  "duration_minutes": 90,
  "notes": "Reviewed SQL joins and practiced query exercises.",
  "studied_at": "2026-08-26T19:00:00Z",
  "created_at": "2026-08-26T20:31:00Z"
}
```

### Response Field Types

| Field | Type |
|---|---|
| `id` | integer |
| `student_id` | integer |
| `course_id` | integer |
| `duration_minutes` | integer |
| `notes` | string or null |
| `studied_at` | datetime |
| `created_at` | datetime |

---

## GET `/students/{student_id}/progress`

### Response — `200 OK`

```json
{
  "student_id": 45,
  "week_start": "2026-08-24",
  "total_minutes_studied": 540,
  "total_target_minutes": 720,
  "percent_complete": 75.0,
  "courses": [
    {
      "course_id": 12,
      "course_name": "Database Systems",
      "minutes_studied": 300,
      "target_minutes": 420,
      "percent_complete": 71.4
    },
    {
      "course_id": 14,
      "course_name": "Python Programming",
      "minutes_studied": 240,
      "target_minutes": 300,
      "percent_complete": 80.0
    }
  ]
}
```

### Response Field Types

| Field | Type |
|---|---|
| `student_id` | integer |
| `week_start` | date |
| `total_minutes_studied` | integer |
| `total_target_minutes` | integer |
| `percent_complete` | float |
| `courses` | array |
| `course_id` | integer |
| `course_name` | string |
| `minutes_studied` | integer |
| `target_minutes` | integer |
| `percent_complete` | float |

---

# Section 5 — Authentication

## Authentication Method

The API would use **JWT authentication**.

After a student logs in successfully, the server would issue a JSON Web Token.

The client would include the token in future requests using:

```text
Authorization: Bearer <jwt_token>
```

JWT authentication is appropriate because the Study Tracker is a user-based application where students need persistent authenticated sessions while accessing their private data.

---

## Public vs. Protected Endpoints

| Endpoint | Auth Required | Notes |
|---|---|---|
| `POST /students` | No | Allows creation of a student account |
| `GET /students/{id}` | Yes | Student may access only their own profile |
| `PATCH /students/{id}` | Yes | Only the account owner may update the profile |
| `DELETE /students/{id}` | Yes | Only the account owner may delete the account |
| `GET /courses` | Yes | Returns only the authenticated student's courses |
| `POST /courses` | Yes | Creates a course for the authenticated student |
| `GET /study_sessions` | Yes | Returns only the authenticated student's sessions |
| `POST /study_sessions` | Yes | Creates a study session for the authenticated student |
| `PATCH /study_sessions/{id}` | Yes | Only the creator may modify the session |
| `DELETE /study_sessions/{id}` | Yes | Only the creator may delete the session |
| `GET /goals` | Yes | Returns only the authenticated student's goals |
| `POST /goals` | Yes | Creates a goal for the authenticated student |
| `GET /students/{id}/progress` | Yes | Student may view only their own progress |

---

## Authorization Rules

Authentication proves **who the student is**.

Authorization determines **which data that student is allowed to access**.

For example:

```text
Student 45
```

may access:

```text
GET /students/45/progress
```

but should not be allowed to access:

```text
GET /students/92/progress
```

unless the application later introduces an administrator or instructor role.

The same rule applies to courses, study sessions, and goals.

A student can only:

- View their own courses
- Create sessions for their own courses
- Update their own sessions
- Delete their own sessions
- View their own goals
- Modify their own goals
- View their own progress

---

## Why JWT?

JWT was selected because:

- It works well with REST APIs
- It allows the server to identify the authenticated user on each request
- It can be sent using the standard `Authorization` header
- It is commonly used by web and mobile applications
- It avoids sending a username and password with every request

Passwords would never be stored directly in the JWT.

---

# Section 6 — Error Responses for `POST /study_sessions`

`POST /study_sessions` is one of the most important endpoints because logging study activity is a core purpose of the application.

| Status Code | When It Occurs |
|---|---|
| `201 Created` | Study session was successfully created |
| `400 Bad Request` | Request body is malformed or cannot be parsed |
| `401 Unauthorized` | Missing, expired, or invalid JWT |
| `403 Forbidden` | Student attempts to log a session for a course belonging to another student |
| `404 Not Found` | The specified `course_id` does not exist |
| `409 Conflict` | The request conflicts with an existing record or duplicate-session rule |
| `422 Unprocessable Entity` | Data types or values are invalid, such as negative duration |
| `429 Too Many Requests` | Client exceeds the API's configured request limit |
| `500 Internal Server Error` | Unexpected server-side error occurs |

---

## Example Validation Error

### `422 Unprocessable Entity`

Request:

```json
{
  "course_id": 12,
  "duration_minutes": -30,
  "studied_at": "2026-08-26T19:00:00Z"
}
```

Response:

```json
{
  "error": "validation_error",
  "message": "Study session could not be created.",
  "details": {
    "duration_minutes": "Duration must be greater than 0."
  }
}
```

---

## Example Authentication Error

### `401 Unauthorized`

```json
{
  "error": "unauthorized",
  "message": "A valid authentication token is required."
}
```

---

## Example Authorization Error

### `403 Forbidden`

```json
{
  "error": "forbidden",
  "message": "You cannot log study sessions for another student's course."
}
```

---

# Example Study Tracker Workflow

A typical student workflow might look like:

```text
Create Account
      |
      v
POST /students
      |
      v
Login / Receive JWT
      |
      v
Create Course
      |
      v
POST /courses
      |
      v
Set Weekly Goal
      |
      v
POST /goals
      |
      v
Log Study Session
      |
      v
POST /study_sessions
      |
      v
View Progress
      |
      v
GET /students/{student_id}/progress
```

---

# Design Summary

The Study Tracker API is centered around four primary resources:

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

The API follows common REST conventions:

- Resources use plural nouns
- `GET` retrieves resources
- `POST` creates resources
- `PATCH` modifies resources
- `DELETE` removes resources
- Path parameters identify individual resources
- Query parameters filter collections
- HTTP status codes communicate the result of each request
- JWT authentication protects student data

The design also ensures that authenticated students can access and modify only their own information.