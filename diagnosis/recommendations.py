
# recommendations.py
# Educational guidance for the Plant Disease Identification project.
# Confirm fertilizer needs with a soil test and pesticide use with local labels.

CROP_GUIDANCE = {
    "Tomato": {
        "fertilizers": [
            "Balanced NPK fertilizer — select the grade using soil-test results.",
            "Well-decomposed compost — improve soil structure and organic matter.",
            "Vermicompost — use as a supplementary organic nutrient source.",
            "Potassium or calcium nutrient fertilizer — only if a deficiency is confirmed.",
        ],
        "irrigation": [
            "Drip irrigation to deliver water near the root zone.",
            "Water at the soil base instead of wetting the leaves.",
            "Prefer morning irrigation so accidental leaf wetness dries quickly.",
            "Check soil moisture and weather before watering; avoid waterlogging.",
        ],
        "prevention": [
            "Space and support plants to improve airflow.",
            "Remove infected leaves and crop debris; clean tools.",
            "Use healthy transplants and varieties with suitable disease resistance.",
            "Rotate with non-host crops where practical and avoid overhead watering.",
        ],
    },
    "Potato": {
        "fertilizers": [
            "Balanced NPK fertilizer — choose the grade and amount from soil-test results.",
            "Well-decomposed compost — incorporate before planting where appropriate.",
            "Vermicompost — supplementary organic matter and nutrients.",
            "Potassium fertilizer — apply according to soil testing and local crop guidance.",
        ],
        "irrigation": [
            "Drip irrigation where suitable to maintain even root-zone moisture.",
            "Furrow irrigation where appropriate, avoiding waterlogged ridges.",
            "Irrigate near the soil rather than routinely wetting foliage.",
            "Monitor soil moisture and weather; avoid both drought stress and overwatering.",
        ],
        "prevention": [
            "Use certified, disease-free seed tubers.",
            "Remove volunteer potato plants and infected crop debris.",
            "Rotate away from potato and related crops where practical.",
            "Inspect plants regularly and maintain adequate spacing and airflow.",
        ],
    },
    "Pepper_bell": {
        "fertilizers": [
            "Balanced NPK fertilizer — select the grade using soil-test results.",
            "Well-decomposed compost — improve soil structure and organic matter.",
            "Vermicompost — use as a supplementary organic nutrient source.",
            "Calcium or potassium nutrient fertilizer — only when crop needs or testing indicate it.",
        ],
        "irrigation": [
            "Drip irrigation near the root zone.",
            "Water at the soil base to reduce leaf wetness.",
            "Prefer morning watering when possible.",
            "Monitor soil moisture and avoid prolonged waterlogging or severe drying.",
        ],
        "prevention": [
            "Use healthy transplants and suitable resistant varieties.",
            "Space plants to improve airflow.",
            "Clean tools and remove infected plant debris.",
            "Rotate crops and avoid splashing soil or water onto foliage.",
        ],
    },
}

DISEASE_GUIDANCE = {
    "Pepper_bell_healthy": {
        "infected": False,
        "title": "Bell pepper is predicted healthy",
        "fertilizer_note": "Maintain balanced nutrition; do not add fertilizer without considering soil and crop needs.",
        "management": [
            "No disease pesticide is recommended from a healthy prediction alone.",
            "Inspect leaves and fruit regularly for new symptoms.",
            "Use clean tools and healthy planting material.",
            "If symptoms appear, confirm the disease before selecting a treatment.",
        ],
    },
    "Potato_healthy": {
        "infected": False,
        "title": "Potato is predicted healthy",
        "fertilizer_note": "Support normal growth with soil-test-based nutrition; extra fertilizer does not prevent every disease.",
        "management": [
            "Do not apply fungicide solely because the model was used.",
            "Use certified seed tubers and inspect plants regularly.",
            "Remove volunteer potato plants and manage crop debris.",
            "Seek a diagnosis if new spots, lesions, or unusual wilting appear.",
        ],
    },
    "Tomato_healthy": {
        "infected": False,
        "title": "Tomato is predicted healthy",
        "fertilizer_note": "Use balanced, soil-test-based nutrition and avoid excessive nitrogen.",
        "management": [
            "No routine pesticide is needed solely because of this prediction.",
            "Inspect leaves, stems, and fruit regularly.",
            "Keep tools clean and remove diseased debris if it appears.",
            "Use suitable resistant varieties and rotate crops where practical.",
        ],
    },
    "Potato_Early_blight": {
        "infected": True,
        "title": "Potato early blight management",
        "fertilizer_note": "Avoid nutrient imbalance; use soil-test results to guide nitrogen, phosphorus, and potassium.",
        "management": [
            "Remove severely affected leaves or debris where practical and dispose of them appropriately.",
            "Keep foliage dry with drip or soil-level watering.",
            "Ask a local agricultural adviser about a registered early-blight fungicide for potato.",
            "If a fungicide is used, follow the exact crop label, harvest interval, and resistance-management directions.",
        ],
    },
    "Potato_Late_blight": {
        "infected": True,
        "title": "Potato late blight management",
        "fertilizer_note": "Maintain balanced nutrition; fertilizer does not cure late blight.",
        "management": [
            "Seek prompt confirmation because late blight can spread rapidly in favorable weather.",
            "Remove and safely dispose of infected material according to local guidance.",
            "Avoid overhead irrigation and reduce prolonged leaf wetness.",
            "Ask an agricultural adviser to select a locally registered late-blight product for potato; follow its label.",
        ],
    },
    "Tomato_Target_Spot": {
        "infected": True,
        "title": "Tomato target spot management",
        "fertilizer_note": "Use balanced nutrition based on soil tests; avoid excess fertilizer.",
        "management": [
            "Confirm target spot because other leaf diseases can look similar.",
            "Remove affected debris and improve plant spacing and airflow.",
            "Use soil-level irrigation and avoid handling wet plants.",
            "Ask a local adviser about a registered product specifically labelled for target spot on tomato.",
        ],
    },
    "Tomato_Bacterial_spot": {
        "infected": True,
        "title": "Tomato bacterial spot management",
        "fertilizer_note": "Maintain balanced nutrition; fertilizer will not cure a bacterial infection.",
        "management": [
            "Use clean seed and disease-free transplants for future planting.",
            "Avoid overhead irrigation and work in plants when foliage is wet.",
            "Clean tools and remove affected debris carefully.",
            "Ask a local adviser whether a registered bactericide is suitable; copper products may provide only partial control and must be label-approved.",
        ],
    },
    "Tomato_Early_blight": {
        "infected": True,
        "title": "Tomato early blight management",
        "fertilizer_note": "Maintain balanced nutrition and avoid excess nitrogen; correct confirmed nutrient deficiencies.",
        "management": [
            "Remove affected lower leaves and plant debris where practical.",
            "Use drip or soil-level watering to reduce leaf wetness and soil splash.",
            "Improve airflow through suitable spacing and plant support.",
            "Ask a local adviser about a registered early-blight fungicide for tomato and follow the label.",
        ],
    },
    "Tomato_Late_blight": {
        "infected": True,
        "title": "Tomato late blight management",
        "fertilizer_note": "Keep nutrition balanced; fertilizer is not a treatment for late blight.",
        "management": [
            "Seek prompt confirmation because late blight may progress rapidly.",
            "Remove and dispose of infected plant material according to local guidance.",
            "Keep foliage dry and improve airflow around plants.",
            "Ask a local adviser for a registered late-blight treatment for tomato; follow label and harvest restrictions.",
        ],
    },
    "Tomato_Leaf_Mold": {
        "infected": True,
        "title": "Tomato leaf mold management",
        "fertilizer_note": "Use soil-test-based nutrition; fertilizer will not eliminate leaf mold.",
        "management": [
            "Reduce humidity and improve ventilation, especially in protected growing areas.",
            "Avoid overhead irrigation and prolonged leaf wetness.",
            "Remove heavily affected leaves and manage crop debris.",
            "If disease persists, ask an adviser about resistant varieties and a locally registered treatment for tomato leaf mold.",
        ],
    },
    "Tomato_Septoria_leaf_spot": {
        "infected": True,
        "title": "Tomato Septoria leaf spot management",
        "fertilizer_note": "Maintain balanced nutrition and correct confirmed deficiencies rather than applying extra fertilizer.",
        "management": [
            "Remove affected lower leaves and fallen plant debris.",
            "Use drip irrigation or water at the soil base to reduce splash.",
            "Improve spacing and avoid handling plants while wet.",
            "Ask a local adviser about a registered Septoria leaf spot product for tomato if needed.",
        ],
    },
}



def get_recommendation(predicted_class):
    """Return recommendations matching the model's class label."""
    if not predicted_class:
        return None

    # Normalize separators: Potato___Late_blight -> Potato_Late_blight
    normalized_class = "_".join(
        part for part in predicted_class.strip().split("_") if part
    )

    disease = DISEASE_GUIDANCE.get(normalized_class)

    if not disease:
        return None

    if normalized_class.startswith("Pepper_bell_"):
        crop = "Pepper_bell"
    elif normalized_class.startswith("Potato_"):
        crop = "Potato"
    elif normalized_class.startswith("Tomato_"):
        crop = "Tomato"
    else:
        return None

    crop_data = CROP_GUIDANCE[crop]

    return {
        **disease,
        "crop": crop.replace("_", " "),
        "fertilizers": crop_data["fertilizers"],
        "fertilizer_note": disease["fertilizer_note"],
        "irrigation": crop_data["irrigation"],
        "prevention": crop_data["prevention"],
        "management": disease["management"],
    }
