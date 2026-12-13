
# diagnosis/management.py

PESTICIDE_GUIDANCE = {
    "Tomato_Early_blight": {
        "title": "Tomato Early Blight Management",
        "recommendation": (
            "Reduce disease spread through sanitation and "
            "use a locally approved fungicide only when appropriate."
        ),
        "points": [
            "Remove infected leaves and crop debris safely.",
            "Avoid overhead irrigation that keeps leaves wet.",
            "Improve plant spacing and airflow.",
            "Confirm the disease before selecting a fungicide.",
            "Follow the local product label and harvest waiting period.",
        ],
    },
    "Tomato_Late_blight": {
        "title": "Tomato Late Blight Management",
        "recommendation": (
            "Late blight can spread rapidly in cool, humid weather. "
            "Seek prompt local agricultural advice."
        ),
        "points": [
            "Remove badly infected plant material where appropriate.",
            "Avoid prolonged leaf wetness and waterlogged soil.",
            "Monitor nearby plants for new symptoms.",
            "Use only a fungicide registered for tomato late blight "
            "in your location and follow its label.",
        ],
    },
    "Tomato_Bacterial_spot": {
        "title": "Tomato Bacterial Spot Management",
        "recommendation": (
            "Focus on sanitation, clean planting material, and "
            "reducing the spread of contaminated water."
        ),
        "points": [
            "Avoid handling plants while foliage is wet.",
            "Remove heavily affected plant debris.",
            "Avoid overhead watering where practical.",
            "Do not assume fungicides will cure a bacterial disease.",
            "Use any permitted plant-protection product only "
            "according to its label and local guidance.",
        ],
    },
    "Potato_Early_blight": {
        "title": "Potato Early Blight Management",
        "recommendation": (
            "Use crop sanitation and preventive practices, "
            "and verify the diagnosis before choosing a product."
        ),
        "points": [
            "Remove infected crop debris.",
            "Maintain appropriate plant spacing.",
            "Avoid unnecessary leaf wetness.",
            "Choose only locally registered products for potato "
            "early blight when treatment is needed.",
        ],
    },
    "Potato_Late_blight": {
        "title": "Potato Late Blight Management",
        "recommendation": (
            "Act promptly because late blight may spread rapidly "
            "under cool, humid conditions."
        ),
        "points": [
            "Inspect plants frequently during wet weather.",
            "Remove infected material according to local guidance.",
            "Avoid irrigation practices that prolong leaf wetness.",
            "Use only products registered for potato late blight "
            "and follow label instructions.",
        ],
    },
}

IRRIGATION_GUIDANCE = {
    "tomato": {
        "title": "Tomato Irrigation Management",
        "recommendation": (
            "Keep soil moisture reasonably consistent while "
            "avoiding waterlogging and prolonged leaf wetness."
        ),
        "points": [
            "Check soil moisture before irrigating.",
            "Prefer drip or soil-level irrigation where practical.",
            "Water near the roots rather than wetting foliage.",
            "Adjust irrigation for weather, soil type, and growth stage.",
            "Ensure good drainage after heavy rain.",
        ],
    },
    "potato": {
        "title": "Potato Irrigation Management",
        "recommendation": (
            "Maintain suitable soil moisture during tuber development "
            "and avoid both water stress and waterlogging."
        ),
        "points": [
            "Check soil moisture and crop growth stage regularly.",
            "Avoid severe wet-dry fluctuations during tuber growth.",
            "Ensure excess water can drain away.",
            "Reduce irrigation when rainfall has supplied enough moisture.",
            "Avoid prolonged foliage wetness where possible.",
        ],
    },
    "pepper": {
        "title": "Pepper Irrigation Management",
        "recommendation": (
            "Provide moisture according to soil conditions and "
            "plant needs, without saturating the root zone."
        ),
        "points": [
            "Check soil moisture near the root zone.",
            "Use drip irrigation where practical.",
            "Adjust watering for temperature, rainfall, and soil type.",
            "Avoid waterlogging and poor drainage.",
            "Keep irrigation water from splashing between infected plants.",
        ],
    },
}
