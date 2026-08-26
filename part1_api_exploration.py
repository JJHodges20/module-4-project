"""
Module 4 Project — Part 1: API Exploration

Explore 3 public APIs:
- JSONPlaceholder
- Open-Meteo
- REST Countries

Requirements demonstrated:
- Collection GET
- Specific-resource GET
- Query parameters
- Nested resource
- POST request
- Response headers
- Error handling
"""

import requests


BASE_URLS = {
    "jsonplaceholder": "https://jsonplaceholder.typicode.com",
    "open_meteo": "https://api.open-meteo.com/v1",
    "github": "https://api.github.com",
}


# ============================================================
# Reusable request helper
# ============================================================

def make_request(method, url, **kwargs):
    """
    Make an HTTP request and print basic REST response information.

    Returns the Response object, or None if a connection error occurs.
    """

    try:
        response = requests.request(
            method,
            url,
            timeout=10,
            **kwargs,
        )

        print(f"\n{method.upper()} {response.request.url}")
        print(
            f"Status: {response.status_code} "
            f"{response.reason}"
        )

        print(
            "Content-Type:",
            response.headers.get(
                "Content-Type",
                "Not specified",
            ),
        )

        return response

    except requests.RequestException as error:
        print(f"\n{method.upper()} {url}")
        print(f"Request failed: {error}")
        return None


# ============================================================
# API 1: JSONPlaceholder
# Documentation: https://jsonplaceholder.typicode.com/guide/
# ============================================================

def explore_jsonplaceholder():
    print("\n" + "=" * 65)
    print("API 1: JSONPlaceholder")
    print("=" * 65)

    base_url = BASE_URLS["jsonplaceholder"]

    # --------------------------------------------------------
    # 1. GET collection: all users
    # A collection endpoint returns multiple resources.
    # --------------------------------------------------------

    response = make_request(
        "GET",
        f"{base_url}/users",
    )

    if response is not None and response.ok:
        users = response.json()

        print(f"Users returned: {len(users)}")

        for user in users:
            print(
                f"  {user['name']:<25} "
                f"{user['email']}"
            )

    # --------------------------------------------------------
    # 2. GET with query parameters
    # userId=3 filters the posts collection server-side.
    # --------------------------------------------------------

    response = make_request(
        "GET",
        f"{base_url}/posts",
        params={"userId": 3},
    )

    if response is not None and response.ok:
        posts = response.json()

        print(f"Posts returned: {len(posts)}")

        if posts:
            print(f"First title: {posts[0]['title']}")

    # --------------------------------------------------------
    # 3. Nested resource
    # This represents posts belonging specifically to user 1.
    # --------------------------------------------------------

    response = make_request(
        "GET",
        f"{base_url}/users/1/posts",
    )

    if response is not None and response.ok:
        user_posts = response.json()

        print(
            f"Posts belonging to user 1: "
            f"{len(user_posts)}"
        )

        for post in user_posts[:3]:
            print(f"  - {post['title']}")

    # --------------------------------------------------------
    # 4. POST new resource
    # Status 201 means a new resource was successfully created.
    # JSONPlaceholder simulates the creation.
    # --------------------------------------------------------

    new_post = {
        "title": "Exploring REST APIs",
        "body": (
            "This post was created during "
            "the Module 4 API Explorer project."
        ),
        "userId": 1,
    }

    response = make_request(
        "POST",
        f"{base_url}/posts",
        json=new_post,
    )

    if response is not None and response.ok:
        created_post = response.json()

        print(
            f"Created simulated post ID: "
            f"{created_post['id']}"
        )
        print(f"Title: {created_post['title']}")


# ============================================================
# API 2: Open-Meteo
# Documentation: https://open-meteo.com/en/docs
# ============================================================

def explore_open_meteo():
    print("\n" + "=" * 65)
    print("API 2: Open-Meteo")
    print("=" * 65)

    base_url = BASE_URLS["open_meteo"]

    # --------------------------------------------------------
    # 5. GET current weather using query parameters.
    # Open-Meteo uses latitude and longitude to identify
    # the location whose weather data should be returned.
    #
    # Coordinates below are for Colorado Springs, Colorado.
    # --------------------------------------------------------

    current_params = {
        "latitude": 38.8339,
        "longitude": -104.8214,
        "current": (
            "temperature_2m,"
            "apparent_temperature,"
            "wind_speed_10m"
        ),
        "temperature_unit": "fahrenheit",
        "wind_speed_unit": "mph",
        "timezone": "America/Denver",
    }

    response = make_request(
        "GET",
        f"{base_url}/forecast",
        params=current_params,
    )

    if response is not None and response.ok:
        weather = response.json()
        current = weather["current"]

        print("Location: Colorado Springs, CO")
        print(
            f"Temperature: "
            f"{current['temperature_2m']} °F"
        )
        print(
            f"Feels like: "
            f"{current['apparent_temperature']} °F"
        )
        print(
            f"Wind speed: "
            f"{current['wind_speed_10m']} mph"
        )

    # --------------------------------------------------------
    # 6. GET a daily forecast.
    # Query parameters let the client specify exactly which
    # weather fields should be included in the response.
    # --------------------------------------------------------

    forecast_params = {
        "latitude": 38.8339,
        "longitude": -104.8214,
        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "precipitation_probability_max"
        ),
        "temperature_unit": "fahrenheit",
        "timezone": "America/Denver",
        "forecast_days": 3,
    }

    response = make_request(
        "GET",
        f"{base_url}/forecast",
        params=forecast_params,
    )

    if response is not None and response.ok:
        forecast = response.json()
        daily = forecast["daily"]

        print("3-Day Forecast:")

        for i in range(len(daily["time"])):
            print(
                f"  {daily['time'][i]} | "
                f"High: {daily['temperature_2m_max'][i]} °F | "
                f"Low: {daily['temperature_2m_min'][i]} °F | "
                f"Precipitation: "
                f"{daily['precipitation_probability_max'][i]}%"
            )


# ============================================================
# API 3: GitHub REST API
# Documentation: https://docs.github.com/en/rest
# ============================================================

def explore_github():
    print("\n" + "=" * 65)
    print("API 3: GitHub REST API")
    print("=" * 65)

    base_url = BASE_URLS["github"]

    # GitHub recommends requesting its standard JSON media type.
    headers = {
        "Accept": "application/vnd.github+json",
    }

    # --------------------------------------------------------
    # 7. GET a specific GitHub user
    # This is a specific-resource request.
    # --------------------------------------------------------

    response = make_request(
        "GET",
        f"{base_url}/users/octocat",
        headers=headers,
    )

    if response is not None and response.ok:
        user = response.json()

        print(f"Username: {user['login']}")
        print(f"Name: {user.get('name', 'Not specified')}")
        print(
            f"Public repositories: "
            f"{user['public_repos']}"
        )
        print(f"Followers: {user['followers']}")

        print(
            "Rate limit remaining:",
            response.headers.get(
                "X-RateLimit-Remaining",
                "Not specified",
            ),
        )

    # --------------------------------------------------------
    # 8. GET a collection of repositories
    # /users/octocat/repos represents repositories belonging
    # to the specified GitHub user.
    # --------------------------------------------------------

    response = make_request(
        "GET",
        f"{base_url}/users/octocat/repos",
        headers=headers,
        params={
            "sort": "updated",
            "per_page": 5,
        },
    )

    if response is not None and response.ok:
        repos = response.json()

        print(
            f"Repositories returned: {len(repos)}"
        )

        for repo in repos:
            language = repo.get("language")

            if language is None:
                language = "Not specified"

            print(
                f"  - {repo['name']} "
                f"({language})"
            )

    # --------------------------------------------------------
    # 9. Intentional 404 error
    # REST clients should handle unsuccessful responses
    # without allowing the entire application to crash.
    # --------------------------------------------------------

    print("\nIntentional error test:")

    response = make_request(
        "GET",
        (
            f"{base_url}/users/"
            "DefinitelyNotARealGitHubUser123456789"
        ),
        headers=headers,
    )

    if response is not None:
        if response.status_code == 404:
            print(
                "GitHub user not found. "
                "The 404 response was handled successfully."
            )

        elif response.ok:
            print(
                "Unexpectedly found a user."
            )

        else:
            print(
                "GitHub returned an error, "
                "but the program continued running."
            )

if __name__ == "__main__":
    explore_jsonplaceholder()
    explore_open_meteo()
    explore_github()

    print("\n" + "=" * 65)
    print("Exploration complete!")
    print("=" * 65)