import httpx


def lookup_podcast_by_apple_id(apple_id: int, country: str = "US") -> dict | None:
    url = "https://itunes.apple.com/lookup"
    params = {
        "id": apple_id,
        "country": country,
    }

    response = httpx.get(url, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()
    results = data.get("results", [])
    if not results:
        return None

    return results[0]
