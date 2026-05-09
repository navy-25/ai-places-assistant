from app.core.logging import get_logger
from app.services.llm import extract_search_intent
from app.services.google_maps import search_places

logger = get_logger(__name__)

async def handle_query(query: str):
    logger.debug("handle_query called with query=%s", query)
    try:
        # 1. Extract search intent using local LLM
        intent = extract_search_intent(query)
        logger.debug("Extracted intent: %s", intent)

        keyword = intent.get("keyword") if intent else None
        if not keyword:
            logger.debug("No keyword extracted, using raw query as keyword")
            keyword = query

        logger.info("Searching places for keyword=%s", keyword)

        # 2. Search Google Maps
        places = search_places(keyword)
        logger.info("Search completed: %d places found for keyword=%s", len(places), keyword)

        # 3. Return structured response
        response = {
            "query": query,
            "keyword": keyword,
            "total_results": len(places),
            "places": places
        }
        logger.debug("Response prepared for query=%s", query)
        return response

    except Exception:
        logger.exception("Error while handling query=%s", query)
        raise