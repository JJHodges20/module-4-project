# API Explorer Documentation

## Overview

This project explores three public REST APIs using Python and the `requests` library:

1. JSONPlaceholder
2. Open-Meteo
3. GitHub REST API

The goal was to practice making different types of HTTP requests, working with query parameters and nested resources, reading response metadata, extracting useful information from JSON responses, and handling API errors gracefully.

---

# 1. JSONPlaceholder

## Base URL

```text
https://jsonplaceholder.typicode.com
```

## Authentication

**None**

JSONPlaceholder is a free testing API and does not require an API key or authentication token.

## Endpoints Tested

| Method | Path | Description |
|---|---|---|
| GET | `/users` | Returns a collection of all users |
| GET | `/posts?userId=3` | Returns posts belonging to user 3 using a query parameter |
| GET | `/users/1/posts` | Returns the posts belonging to user 1 as a nested resource |
| POST | `/posts` | Simulates creating a new post |

---

### GET `/users`

Returns a collection of user resources.

Example response shape:

```json
[
  {
    "id": 1,
    "name": "Leanne Graham",
    "username": "Bret",
    "email": "Sincere@april.biz",
    "address": {},
    "phone": "1-770-736-8031 x56442",
    "website": "hildegard.org",
    "company": {}
  }
]
```

The project extracts each user's:

- Name
- Email

---

### GET `/posts?userId=3`

Uses the `userId` query parameter to filter the posts collection.

Example request:

```text
GET /posts?userId=3
```

Example response shape:

```json
[
  {
    "userId": 3,
    "id": 21,
    "title": "Example post title",
    "body": "Example post body"
  }
]
```

The project displays:

- Number of posts returned
- Title of the first post

---

### GET `/users/1/posts`

This is a **nested resource** representing posts associated with user 1.

Example response shape:

```json
[
  {
    "userId": 1,
    "id": 1,
    "title": "Example title",
    "body": "Example body"
  }
]
```

The project displays:

- Total number of posts belonging to user 1
- The first three post titles

---

### POST `/posts`

Simulates creating a new post.

Example request body:

```json
{
  "title": "Exploring REST APIs",
  "body": "This post was created during the Module 4 API Explorer project.",
  "userId": 1
}
```

Example response shape:

```json
{
  "title": "Exploring REST APIs",
  "body": "This post was created during the Module 4 API Explorer project.",
  "userId": 1,
  "id": 101
}
```

A successful POST returns:

```text
201 Created
```

JSONPlaceholder simulates the creation but does not permanently save the new resource.

## Rate Limits Observed

No rate-limit errors were encountered while testing JSONPlaceholder.

The responses included standard HTTP metadata such as `Content-Type`.

## Something That Surprised Me

One interesting part of JSONPlaceholder is that POST requests behave like real resource creation requests and return a new resource ID even though the new data is not permanently stored.

This makes the API useful for practicing REST operations without modifying a real production database.

---

# 2. Open-Meteo

## Base URL

```text
https://api.open-meteo.com/v1
```

## Authentication

**None**

Open-Meteo provides public weather data without requiring an API key for the endpoints used in this project.

## Endpoints Tested

| Method | Path | Description |
|---|---|---|
| GET | `/forecast` | Retrieves current weather using latitude, longitude, and selected weather variables |
| GET | `/forecast` | Retrieves a 3-day weather forecast using daily forecast parameters |

---

### GET `/forecast` — Current Weather

The first Open-Meteo request retrieves current weather conditions for Colorado Springs, Colorado.

Example request structure:

```text
GET /forecast?latitude=38.8339&longitude=-104.8214&current=temperature_2m,apparent_temperature,wind_speed_10m
```

Important query parameters used:

| Parameter | Purpose |
|---|---|
| `latitude` | Latitude of the requested location |
| `longitude` | Longitude of the requested location |
| `current` | Specifies which current weather measurements to return |
| `temperature_unit` | Requests temperature values in Fahrenheit |
| `wind_speed_unit` | Requests wind speed in miles per hour |
| `timezone` | Specifies the timezone used in returned data |

Example response shape:

```json
{
  "latitude": 38.84,
  "longitude": -104.82,
  "timezone": "America/Denver",
  "current": {
    "time": "2026-08-26T08:00",
    "temperature_2m": 65.0,
    "apparent_temperature": 64.0,
    "wind_speed_10m": 5.0
  }
}
```

The project extracts:

- Location
- Current temperature
- Apparent temperature
- Wind speed

The actual weather values vary depending on when the script is run.

---

### GET `/forecast` — 3-Day Forecast

The second Open-Meteo request retrieves daily forecast information.

Example request structure:

```text
GET /forecast?latitude=38.8339&longitude=-104.8214&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max&forecast_days=3
```

Important query parameters include:

| Parameter | Purpose |
|---|---|
| `latitude` | Latitude of the requested location |
| `longitude` | Longitude of the requested location |
| `daily` | Specifies which daily forecast values should be returned |
| `temperature_unit` | Requests Fahrenheit temperatures |
| `timezone` | Specifies the timezone |
| `forecast_days` | Limits the response to three forecast days |

Example response shape:

```json
{
  "daily": {
    "time": [
      "2026-08-26",
      "2026-08-27",
      "2026-08-28"
    ],
    "temperature_2m_max": [
      80.0,
      82.0,
      79.0
    ],
    "temperature_2m_min": [
      55.0,
      57.0,
      54.0
    ],
    "precipitation_probability_max": [
      10,
      20,
      15
    ]
  }
}
```

The project formats this data into a readable forecast showing:

- Date
- High temperature
- Low temperature
- Maximum precipitation probability

## Rate Limits Observed

No rate-limit errors were encountered while using Open-Meteo.

No API key or authentication token was required for the requests used in this project.

## Something That Surprised Me

One interesting part of Open-Meteo is how much control the client has through query parameters.

Instead of using separate endpoints for every type of weather information, the same `/forecast` endpoint can return very different data depending on parameters such as:

```text
current=
daily=
temperature_unit=
wind_speed_unit=
timezone=
forecast_days=
```

This demonstrated that query parameters can control not only filtering, but also which fields and types of data are returned by an API.

---

# 3. GitHub REST API

## Base URL

```text
https://api.github.com
```

## Authentication

**Optional for the public endpoints used in this project.**

GitHub allows unauthenticated requests for many public resources.

Authentication can also be provided with an access token using:

```text
Authorization: Bearer <token>
```

Authentication is required for private or user-specific resources and also increases the available request rate limit.

## Endpoints Tested

| Method | Path | Description |
|---|---|---|
| GET | `/users/octocat` | Retrieves a specific public GitHub user |
| GET | `/users/octocat/repos` | Retrieves public repositories belonging to the user |
| GET | `/users/DefinitelyNotARealGitHubUser123456789` | Tests handling of a nonexistent GitHub user |

---

### GET `/users/octocat`

Retrieves a specific public GitHub user.

Example response shape:

```json
{
  "login": "octocat",
  "id": 1,
  "name": "The Octocat",
  "public_repos": 8,
  "followers": 10000
}
```

The actual values returned by GitHub may change over time.

The project extracts:

- Username
- Name
- Number of public repositories
- Number of followers
- Remaining API rate limit

---

### GET `/users/octocat/repos`

Returns a collection of repositories belonging to the specified user.

The project includes query parameters:

```text
sort=updated
per_page=5
```

These parameters control the ordering and number of repositories returned.

Example response shape:

```json
[
  {
    "id": 123,
    "name": "Example-Repository",
    "full_name": "octocat/Example-Repository",
    "language": "Python",
    "html_url": "https://github.com/octocat/Example-Repository"
  }
]
```

The project displays:

- Repository name
- Primary programming language

---

### GET Nonexistent User

The project intentionally requests:

```text
GET /users/DefinitelyNotARealGitHubUser123456789
```

A nonexistent public GitHub user should return:

```text
404 Not Found
```

The program detects this response and prints a helpful message instead of crashing.

This demonstrates how an API client should handle unsuccessful HTTP responses before trying to process them as normal resource data.

## Rate Limits Observed

GitHub provides rate-limit information in its HTTP response headers.

Important headers include:

```text
X-RateLimit-Limit
X-RateLimit-Remaining
X-RateLimit-Used
X-RateLimit-Reset
```

The project reads:

```text
X-RateLimit-Remaining
```

and displays the number of requests still available.

For public unauthenticated requests, GitHub applies a lower rate limit than it does for authenticated requests.

## Something That Surprised Me

One thing that stood out about the GitHub REST API is that useful API information is not always inside the JSON response body.

For example, rate-limit information is returned through HTTP headers.

This reinforced why inspecting both the response body and response headers is important when working with APIs.

---

# Error Handling

The project uses a reusable request helper to handle connection-related failures:

```python
try:
    response = requests.request(
        method,
        url,
        timeout=10,
        **kwargs
    )
except requests.RequestException as error:
    print(f"Request failed: {error}")
```

This prevents connection errors, SSL problems, or timeouts from unexpectedly terminating the entire program.

The script also checks whether a request was successful before processing its JSON response:

```python
if response is not None and response.ok:
    data = response.json()
```

The GitHub exploration deliberately requests a nonexistent user to demonstrate handling a:

```text
404 Not Found
```

response without crashing.

---

# REST Concepts Demonstrated

This project demonstrates several REST and HTTP concepts covered in Module 4:

- **Collection resources** — `GET /users`
- **Specific resources** — `GET /users/octocat`
- **Query parameters** — `GET /posts?userId=3`
- **Nested resources** — `GET /users/1/posts`
- **Resource creation** — `POST /posts`
- **Parameter-driven API requests** — Open-Meteo `/forecast`
- **HTTP status codes** — including `200`, `201`, and `404`
- **Response headers** — including `Content-Type` and GitHub rate-limit headers
- **JSON response bodies**
- **Public vs. authenticated APIs**
- **Client-side response processing**
- **HTTP error handling**
- **Connection error handling**
- **Request timeouts**

---

# Comparison of the Three APIs

| API | Main Pattern Demonstrated |
|---|---|
| JSONPlaceholder | Traditional REST resources, nested resources, query parameters, and POST requests |
| Open-Meteo | Query-parameter-driven requests for customized data |
| GitHub REST API | Public resources, collections, query parameters, rate-limit headers, and error handling |

Each API follows HTTP and REST principles but organizes its resources differently.

JSONPlaceholder uses traditional resource paths such as `/users` and `/posts`. Open-Meteo relies heavily on query parameters to determine exactly what data should be returned. GitHub provides traditional resource endpoints while also exposing important metadata such as rate limits through response headers.

---

# Conclusion

Exploring these three APIs demonstrated that REST APIs can follow the same basic HTTP conventions while still having very different designs.

JSONPlaceholder provided practice with traditional resources, nested resources, filtering, and simulated resource creation.

Open-Meteo demonstrated how a single endpoint can be customized through query parameters to return different types of weather data.

GitHub demonstrated working with a real production API, including public resources, query parameters, HTTP response headers, rate limits, and deliberate error handling.

Overall, this project provided practice not only making API calls, but also interpreting responses, extracting useful data, handling errors, and adapting to different API designs.