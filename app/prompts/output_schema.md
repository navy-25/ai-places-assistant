Output schema:
{{
    "keyword": "string",
    "place_type": "restaurant | cafe | hotel | tourist_attraction | mall | hospital | station | gas_station | pharmacy | convenience_store | hangout | public_facility | landmark | generic_place | unknown",
    "filters": {{
        "max_distance_km": number | null,
        "halal_only": boolean,
        "open_now": boolean,
        "open_24_hours": boolean,
        "budget": "cheap | medium | expensive | null",
        "sort_by": "rating | distance | popularity | null",
        "family_friendly": boolean
    }}
}}