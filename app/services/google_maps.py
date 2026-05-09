import os
import requests

from app.core.config import settings
from dotenv import load_dotenv
from app.core.logging import get_logger

load_dotenv()

# Logging setup
logger = get_logger(__name__)

API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

PLACES_LIMIT        = settings.PLACES_LIMIT
GOOGLE_MAPS_TIMEOUT = settings.GOOGLE_MAPS_TIMEOUT

def search_places(query: str):
    logger.info("Searching places for query=%s", query)
    url = "https://maps.googleapis.com/maps/api/place/textsearch/json"
    response = requests.get(
        url,
        params={
            "query": query,
            "key": API_KEY
        },
        timeout=GOOGLE_MAPS_TIMEOUT
    )
    data = response.json()
    
    # Debugging: log the API response at debug level
    logger.debug("Google Maps API response for query=%s: %s", query, data)
    places = []
    
    for item in data.get("results", [])[:PLACES_LIMIT]:
        geometry = item.get("geometry", {})
        location = geometry.get("location", {})

        lat = location.get("lat")
        lng = location.get("lng")
        
        place_id = item.get("place_id")
        places.append({
            "place_id": place_id,
            "name": item.get("name"),
            "types": item.get("types", []),
            "rating": item.get("rating"),
            "user_ratings_total": item.get("user_ratings_total"),
            "price_level": item.get("price_level"),
            "open_now": item.get("opening_hours", {}).get("open_now"),
            "address": item.get("formatted_address"),
            "coordinates": {"lat": lat, "lng": lng},
            "summary": {
                "is_open": item.get("opening_hours", {}).get("open_now"),
                "is_popular": item.get("user_ratings_total", 0) > 1000,
                "is_highly_rated": item.get("rating", 0) >= 4.5,
            },
            # google map link
            "google_maps_url": (
                f"https://www.google.com/maps/place/"
                f"?q=place_id:{place_id}"
            ),
            # open map link
            "map_url": (
                f"https://www.google.com/maps/search/"
                f"?api=1&query={lat},{lng}"
            ),
            # embedded map
            "embed_url": (
                f"https://www.google.com/maps/embed/v1/place"
                f"?key={API_KEY}&q={lat},{lng}"
            )
        })
        
    logger.info("Found %d places for query=%s", len(places), query)
    return places