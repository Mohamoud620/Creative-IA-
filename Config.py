"""
Configuration IA Perte de Poids
==============================
Paramètres et constantes du système
"""

# Spécialisation perte de poids sans régime
WEIGHT_LOSS_SPECIALIZATION = {
    "expertise_domains": [
        "Alimentation intuitive",
        "Métabolisme naturel", 
        "Gestion hormones (cortisol, insuline, leptine)",
        "Psychologie alimentaire positive",
        "Activité physique adaptée",
        "Optimisation sommeil et récupération",
        "Gestion du stress et émotions"
    ],
    
    "target_audience": {
        "primary": "Femmes 25-45 ans fatiguées des régimes",
        "secondary": "Personnes cherchant solutions durables",
        "pain_points": [
            "Effet yoyo des régimes",
            "Compulsions alimentaires", 
            "Manque d'énergie",
            "Relation compliquée avec la nourriture",
            "Stress lié au poids"
        ]
    },
    
    "content_pillars": [
        "Éducation scientifique (études peer-reviewed)",
        "Démystification des régimes et mythes",
        "Témoignages authentiques et inspirants",
        "Conseils pratiques applicables",
        "Motivation bienveillante et positive"
    ]
}

# Pays cibles avec potentiel engagement élevé
TARGET_COUNTRIES_CONFIG = {
    "france": {
        "market_size": "Grande",
        "competition": "Modérée",
        "monetization_potential": "Élevé",
        "best_hashtags": ["#pertedepoidsfr", "#santefrance", "#nutritionsante"]
    },
    "canada": {
        "market_size": "Moyenne",
        "competition": "Faible", 
        "monetization_potential": "Élevé",
        "best_hashtags": ["#pertedepoids", "#santeca", "#nutritionca"]
    },
    "usa": {
        "market_size": "Très grande",
        "competition": "Élevée",
        "monetization_potential": "Très élevé", 
        "best_hashtags": ["#weightloss", "#healthylifestyle", "#nutrition"]
    }
}

# Configuration APIs et coûts
API_COSTS_MONTHLY = {
    "elevenlabs": {"cost": 5, "description": "Voix IA réaliste"},
    "runwayml": {"cost": 12, "description": "Génération vidéo IA"},
    "instagram": {"cost": 0, "description": "Publication Instagram"},
    "youtube": {"cost": 0, "description": "Publication YouTube"},
    "tiktok": {"cost": 0, "description": "Publication TikTok"},
    "total": {"cost": 17, "description": "Total mensuel"}
}

# ROI estimé
ROI_ESTIMATES = {
    "daily_reach": {"min": 15000, "max": 50000},
    "monthly_revenue": {"min": 500, "max": 2000},
    "break_even_days": {"min": 3, "max": 7},
    "roi_percentage": {"min": 3000, "max": 12000}
}
