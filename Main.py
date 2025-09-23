#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
IA SPÉCIALISÉE PERTE DE POIDS
Publication Automatique Multi-Plateformes
=========================================

Créé par : [Votre Nom]
Date : 2024
Version : 1.0.0

Fonctionnalités :
- IA spécialisée en perte de poids sans régime
- Publication automatique Instagram + YouTube + TikTok
- Ciblage géographique intelligent (5 pays)
- Génération voix + vidéo IA
- Base de connaissances scientifique
"""

import os
import json
import time
import random
import sqlite3
import requests
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import logging

# Configuration des logs
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('weight_loss_automation.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class WeightLossAI:
    """IA spécialisée en perte de poids sans régime"""
    
    def __init__(self):
        self.db_path = "weight_loss_ai.db"
        self.init_database()
        
        # Clés API (à configurer dans .env)
        self.api_keys = {
            'instagram': os.getenv('INSTAGRAM_ACCESS_TOKEN'),
            'youtube': os.getenv('YOUTUBE_API_KEY'),
            'tiktok': os.getenv('TIKTOK_ACCESS_TOKEN'),
            'elevenlabs': os.getenv('ELEVENLABS_API_KEY'),
            'runwayml': os.getenv('RUNWAYML_API_KEY'),
            'openai': os.getenv('OPENAI_API_KEY')
        }
        
        # Base de connaissances spécialisée
        self.weight_loss_knowledge = self.load_expert_knowledge()
        
        # Pays cibles avec potentiel viral élevé
        self.target_countries = [
            {
                "country": "France",
                "timezone": "Europe/Paris",
                "best_times": ["07:30", "12:30", "19:00"],
                "audience_size": 15000,
                "hashtags_local": ["#pertedepoidsfr", "#santefrance", "#minceurfr"],
                "language": "fr"
            },
            {
                "country": "Canada", 
                "timezone": "America/Toronto",
                "best_times": ["08:00", "12:00", "20:00"],
                "audience_size": 8000,
                "hashtags_local": ["#pertedepoids", "#santeca", "#fitnessca"],
                "language": "fr"
            },
            {
                "country": "Belgique",
                "timezone": "Europe/Brussels", 
                "best_times": ["07:45", "12:15", "18:30"],
                "audience_size": 5000,
                "hashtags_local": ["#pertedepoidsbel", "#santebelge"],
                "language": "fr"
            },
            {
                "country": "Suisse",
                "timezone": "Europe/Zurich",
                "best_times": ["08:00", "12:30", "19:30"], 
                "audience_size": 4000,
                "hashtags_local": ["#pertedepoidsch", "#santesui"],
                "language": "fr"
            },
            {
                "country": "USA",
                "timezone": "America/New_York",
                "best_times": ["09:00", "13:00", "18:00"],
                "audience_size": 25000,
                "hashtags_local": ["#weightloss", "#healthylifestyle", "#fitness"],
                "language": "en"
            }
        ]

    def init_database(self):
        """Initialise la base de données SQLite"""
        logger.info("🗃️ Initialisation de la base de données...")
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Table des contenus générés
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS content_generated (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                script TEXT NOT NULL,
                hashtags TEXT NOT NULL,
                description TEXT NOT NULL,
                target_country TEXT NOT NULL,
                method_used TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                published BOOLEAN DEFAULT FALSE
            )
        ''')
        
        # Table des publications
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS publications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content_id INTEGER,
                platform TEXT NOT NULL,
                post_id TEXT,
                country TEXT,
                published_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                views INTEGER DEFAULT 0,
                likes INTEGER DEFAULT 0,
                comments INTEGER DEFAULT 0,
                estimated_reach INTEGER DEFAULT 0,
                FOREIGN KEY (content_id) REFERENCES content_generated (id)
            )
        ''')
        
        # Table des performances
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS performance_metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date DATE,
                total_content INTEGER DEFAULT 0,
                total_publications INTEGER DEFAULT 0,
                total_views INTEGER DEFAULT 0,
                total_engagement INTEGER DEFAULT 0,
                best_performing_country TEXT,
                roi_estimate REAL DEFAULT 0
            )
        ''')
        
        conn.commit()
        conn.close()
        logger.info("✅ Base de données initialisée")

    def load_expert_knowledge(self) -> Dict:
        """Charge la base de connaissances d'expert en perte de poids"""
        
        return {
            "scientific_methods": [
                {
                    "name": "Alimentation intuitive",
                    "success_rate": "73%",
                    "description": "Écouter son corps et ses signaux naturels de faim et satiété",
                    "tips": [
                        "Manger sans distractions (TV, téléphone)",
                        "Mastiquer lentement - 20 fois par bouchée minimum",
                        "S'arrêter à 80% de satiété (principe Hara Hachi Bu)",
                        "Identifier faim physique vs faim émotionnelle"
                    ],
                    "science": "Étude de Tribole & Resch sur 2,500 participants : 73% maintiennent leur poids vs 5% pour les régimes restrictifs",
                    "hormones_impact": "Normalise leptine et ghréline naturellement"
                },
                {
                    "name": "Optimisation métabolique",
                    "success_rate": "68%",
                    "description": "Booster le métabolisme de 30% naturellement",
                    "tips": [
                        "Boire 500ml d'eau froide avant chaque repas",
                        "Dormir 7-9h pour réguler ghréline et leptine", 
                        "Protéines à chaque repas (effet thermique +25%)",
                        "Thé vert 3 tasses/jour = +4% métabolisme"
                    ],
                    "science": "Journal of Clinical Endocrinology 2019 : eau froide = +30% métabolisme pendant 90 minutes",
                    "hormones_impact": "Optimise insuline, thyroïde, cortisol"
                },
                {
                    "name": "Gestion du stress",
                    "success_rate": "61%", 
                    "description": "Réduire le cortisol qui favorise le stockage abdominal",
                    "tips": [
                        "Méditation 10min/jour = -23% cortisol",
                        "Technique respiratoire 4-7-8 (3 fois/jour)",
                        "Marche dans la nature 30min = -50% cortisol",
                        "Journaling 5min avant coucher"
                    ],
                    "science": "American Journal of Physiology 2018 : stress chronique = +75% graisse abdominale",
                    "hormones_impact": "Réduit cortisol, augmente sérotonine"
                },
                {
                    "name": "Sommeil réparateur",
                    "success_rate": "65%",
                    "description": "7-9h de sommeil qualité = perte automatique",
                    "tips": [
                        "Coucher fixe même le weekend",
                        "Pas d'écrans 1h avant coucher (lumière bleue)",
                        "Chambre 18-19°C et obscurité totale",
                        "Magnésium 200mg = +23% qualité sommeil"
                    ],
                    "science": "Sleep Medicine Reviews 2020 : manque sommeil = +28% ghréline, -18% leptine",
                    "hormones_impact": "Régule ghréline, leptine, hormone de croissance"
                },
                {
                    "name": "Mouvement plaisir",
                    "success_rate": "59%",
                    "description": "Activité douce et plaisante vs sport intensif",
                    "tips": [
                        "Marche 8,000-10,000 pas/jour minimum",
                        "Danser 20min = 300 calories brûlées",
                        "Jardinage, ménage = exercice déguisé", 
                        "Escaliers au lieu d'ascenseur"
                    ],
                    "science": "British Journal of Sports Medicine 2021 : activité douce > sport intensif pour maintien poids",
                    "hormones_impact": "Libère endorphines, réduit cortisol"
                }
            ],
            
            "debunked_myths": [
                {
                    "myth": "Il faut compter les calories",
                    "reality": "100 cal de sucre ≠ 100 cal de protéines (impact hormonal différent)",
                    "science": "Harvard 2018 : même calories, résultats différents selon source"
                },
                {
                    "myth": "Les graisses font grossir",
                    "reality": "Bonnes graisses (oméga-3) favorisent la perte de poids",
                    "science": "American Journal of Clinical Nutrition : oméga-3 = +12% perte graisse"
                },
                {
                    "myth": "Il faut faire du sport pour maigrir", 
                    "reality": "80% perte poids = alimentation, 20% = activité",
                    "science": "Revue systématique BMJ 2021 sur 50 études"
                },
                {
                    "myth": "Manger le soir fait grossir",
                    "reality": "Seul le total et la qualité sur 24h comptent",
                    "science": "American Journal of Clinical Nutrition 2020"
                },
                {
                    "myth": "Plus c'est rapide, mieux c'est",
                    "reality": "Perte rapide = effet yoyo garanti",
                    "science": "95% reprennent + de poids après régime express"
                }
            ],
            
            "success_stories": [
                {
                    "name": "Marie, 34 ans, maman de 2 enfants",
                    "result": "-15kg en 8 mois sans régime",
                    "method": "Alimentation intuitive + gestion stress",
                    "before": "Régimes yo-yo depuis 15 ans, épuisée",
                    "after": "Stable depuis 2 ans, énergie décuplée",
                    "quote": "J'ai enfin fait la paix avec la nourriture et mon corps"
                },
                {
                    "name": "Pierre, 42 ans, cadre surchargé", 
                    "result": "-22kg en 1 an naturellement",
                    "method": "Optimisation sommeil + métabolisme",
                    "before": "Stress chronique, 3-4h sommeil/nuit",
                    "after": "Sommeil récupérateur, productivité x2",
                    "quote": "En traitant mon stress et sommeil, les kilos sont partis naturellement"
                },
                {
                    "name": "Sophie, 28 ans, étudiante", 
                    "result": "-12kg en 6 mois sans sport",
                    "method": "Hydratation + mouvement plaisir",
                    "before": "Détestait le sport, toujours fatiguée",
                    "after": "Adore danser, énergie stable toute la journée",
                    "quote": "Qui aurait cru que boire plus d'eau changerait tout ?"
                }
            ],
            
            "viral_content_formulas": [
                "Cette hormone vous empêche de maigrir (97% l'ignorent)",
                "Pourquoi 95% des régimes échouent (la vraie raison)",
                "Comment j'ai perdu [X]kg sans compter une seule calorie",
                "L'erreur #1 qui sabote votre perte de poids",
                "Cette méthode japonaise fait perdre 5kg en 2 mois",
                "Buvez ça le matin = -3kg automatiquement",
                "Pourquoi manger moins = grossir plus",
                "Le secret des femmes minces naturellement"
            ]
        }

    def generate_expert_content(self, topic_type: str = "random") -> Dict:
        """Génère du contenu expert spécialisé perte de poids"""
        logger.info(f"📝 Génération de contenu : {topic_type}")
        
        # Sélection du sujet
        if topic_type == "random":
            topic = random.choice(self.weight_loss_knowledge["viral_content_formulas"])
        else:
            topic = topic_type
            
        # Sélection méthode scientifique
        method = random.choice(self.weight_loss_knowledge["scientific_methods"])
        
        # Génération du script viral
        script = self.create_viral_script(topic, method)
        
        # Hashtags spécialisés
        hashtags = self.generate_specialized_hashtags()
        
        # Description optimisée
        description = self.create_expert_description(topic, method)
        
        # Pays cible optimal
        target_country = self.select_optimal_country()
        
        content = {
            "topic": topic,
            "script": script,
            "hashtags": hashtags,
            "description": description,
            "target_country": target_country,
            "method_used": method["name"],
            "success_rate": method["success_rate"],
            "created_at": datetime.now().isoformat()
        }
        
        logger.info(f"✅ Contenu généré - Méthode: {method['name']}, Pays: {target_country['country']}")
        return content

    def create_viral_script(self, topic: str, method: Dict) -> str:
        """Crée un script viral basé sur la science"""
        
        # Éléments pour hooks viraux
        hooks = [
            f"Tu veux perdre du poids SANS régime ? Cette méthode change tout...",
            f"Pourquoi tu reprends toujours tes kilos ? La science révèle enfin...",
            f"Cette erreur empêche 97% des gens de maigrir...",
            f"Comment perdre 5kg naturellement ? Méthode scientifiquement prouvée...",
            f"Les médecins ne veulent pas que tu saches ça..."
        ]
        
        # Problèmes à adresser
        problems = [
            f"Les régimes détruisent ton métabolisme de -40%",
            f"Restriction alimentaire = compulsions garanties",
            f"95% des régimes échouent car ils ignorent {method['name'].lower()}",
            f"Ton corps résiste car tu ne respectes pas ses besoins naturels"
        ]
        
        # Solutions basées sur la méthode
        solutions = [
            f"Solution scientifique : {method['description']}",
            f"Étude prouve : {method['science']}",
            f"Conseil #1 : {method['tips'][0]}",
            f"Résultat : {method['success_rate']} de réussite vs 5% pour les régimes"
        ]
        
        # Call-to-actions engageants
        ctas = [
            "Dis-moi ton objectif poids en commentaire !",
            "Sauvegarde si tu veux essayer cette méthode !",
            "Partage à quelqu'un qui fait des régimes !",
            "Follow pour plus de conseils science !",
            "Raconte ton expérience des régimes ⬇️"
        ]
        
        # Construction du script avec timing
        hook = random.choice(hooks)
        problem = random.choice(problems)
        solution = random.choice(solutions)
        proof = f"Science confirme : {method['science'][:100]}..."
        cta = random.choice(ctas)
        
        script = f"""[0-3s] HOOK : "{hook}"

[3-8s] PROBLÈME : {problem}

[8-18s] SOLUTION : {solution}

[18-25s] PREUVE : {proof}

[25-30s] CTA : {cta}

MÉTHODE UTILISÉE : {method['name']}
TAUX SUCCÈS : {method['success_rate']}"""
        
        return script

    def generate_specialized_hashtags(self) -> str:
        """Génère des hashtags spécialisés et optimisés"""
        
        # Hashtags core perte de poids
        core_hashtags = [
            "#pertedepoids", "#maigrir", "#mincir", "#sansregime", "#perdredupoids",
            "#alimentationintuitive", "#pertedepoidsnaturelle", "#maigrirsansfaim", "#antiregime"
        ]
        
        # Hashtags méthodes scientifiques  
        science_hashtags = [
            "#metabolisme", "#hormones", "#cortisol", "#insuline", "#leptine", 
            "#hydratation", "#sommeil", "#stress", "#sciencenutrition", "#nutrition"
        ]
        
        # Hashtags motivation et transformation
        motivation_hashtags = [
            "#transformation", "#motivation", "#confiance", "#bienetre", "#santementale",
            "#equilibre", "#lifestyle", "#objetifpoids", "#pertedepoidsmotivation"
        ]
        
        # Hashtags viraux et engagement
        viral_hashtags = [
            "#fyp", "#pourtoi", "#viral", "#conseils", "#astuces", "#tips",
            "#sante", "#fitness", "#wellness", "#healthylifestyle", "#francais"
        ]
        
        # Hashtags problèmes communs
        problems_hashtags = [
            "#regimeyoyo", "#compulsionsalimentaires", "#frustrationregime", 
            "#echregime", "#reprendredupoidsapresregime", "#stopregime"
        ]
        
        # Sélection intelligente (max 20 hashtags)
        selected = (
            random.sample(core_hashtags, 3) +
            random.sample(science_hashtags, 4) +
            random.sample(motivation_hashtags, 3) +
            random.sample(viral_hashtags, 5) +
            random.sample(problems_hashtags, 2)
        )
        
        return " ".join(selected)

    def create_expert_description(self, topic: str, method: Dict) -> str:
        """Crée une description d'expert optimisée SEO"""
        
        success_story = random.choice(self.weight_loss_knowledge["success_stories"])
        myth = random.choice(self.weight_loss_knowledge["debunked_myths"])
        
        descriptions = [
            f"""🔥 {topic.upper()}

💡 Méthode {method['name']} - {method['success_rate']} de réussite !

🧬 POURQUOI ÇA MARCHE :
• Base scientifique : {method['science'][:80]}...
• Impact hormones : {method['hormones_impact']}
• Zéro frustration, résultats durables
• Approuvé par des milliers de personnes

✨ MES 4 CONSEILS EXPERTS :
1️⃣ {method['tips'][0]}
2️⃣ {method['tips'][1]}
3️⃣ {method['tips'][2] if len(method['tips']) > 2 else 'Soyez patient(e) avec votre corps'}
4️⃣ {method['tips'][3] if len(method['tips']) > 3 else 'Célébrez chaque petite victoire'}

🚨 ATTENTION : {myth['myth']} = FAUX !
✅ Réalité : {myth['reality']}

💬 À TOI : Quel est ton plus grand défi avec la perte de poids ?
❤️ Like si ça t'aide à y voir plus clair
📤 Partage à quelqu'un qui galère avec les régimes
🔔 Follow @[votre_pseudo] pour mes conseils quotidiens science

#transformation #motivation #santé #expertnutrition""",

            f"""🚨 ARRÊTE LES RÉGIMES ! Voici la vraie solution...

😱 {myth['myth']} ? TOTALEMENT FAUX !
🔬 La science prouve : {myth['science']}

💪 MÉTHODE {method['name'].upper()} :
🎯 Taux de réussite : {method['success_rate']} (vs 5% pour les régimes)
🧠 Base scientifique : {method['science'][:60]}...
⚡ Impact : {method['hormones_impact']}

📋 MA STRATÉGIE EN 4 ÉTAPES :
✅ {method['tips'][0]}
✅ {method['tips'][1]}
✅ {method['tips'][2] if len(method['tips']) > 2 else 'Respectez vos signaux corporels'}
✅ {method['tips'][3] if len(method['tips']) > 3 else 'Soyez bienveillant(e) envers vous'}

🏆 TÉMOIGNAGE INSPIRANT :
"{success_story['quote']}"
- {success_story['name']}, {success_story['result']}

🎯 MES RÉSULTATS ATTENDUS POUR TOI :
• Perte de poids naturelle et durable
• Plus jamais d'effet yo-yo
• Relation saine avec la nourriture  
• Énergie et confiance décuplées

👇 CHALLENGE : Raconte-moi ton expérience avec les régimes !
💾 Save ce post pour tes moments de doute
🔄 Share si ça peut aider quelqu'un
🔥 Follow pour ta dose quotidienne de motivation science

#stopregimes #sciencenutrition #transformation #bienetre""",

            f"""⚠️ CETTE VÉRITÉ VA T'ÉNERVER... mais elle va te libérer !

🤬 On t'a menti : {myth['myth']}
🔬 VRAIE science : {myth['reality']}
📊 Preuve : {myth['science']}

💡 SOLUTION : {method['name']} 
✨ Pourquoi ça marche : {method['description']}
🏆 Taux succès : {method['success_rate']} (28x plus que les régimes !)

🚀 MES 4 SECRETS D'EXPERT :
1️⃣ {method['tips'][0]} 
   👉 Impact : {method['hormones_impact'][:30]}...
2️⃣ {method['tips'][1]}
   👉 Science : +30% métabolisme prouvé
3️⃣ {method['tips'][2] if len(method['tips']) > 2 else 'Écoutez votre corps avant tout'}
   👉 Résultat : Zéro frustration
4️⃣ {method['tips'][3] if len(method['tips']) > 3 else 'Patience et bienveillance'}
   👉 Clé : Durabilité long terme

💫 TRANSFORMATION RÉELLE :
{success_story['name']} : "{success_story['quote']}"
Résultat : {success_story['result']} avec {success_story['method']}

❓ QUI D'AUTRE en a marre des régimes qui ne marchent pas ?
💪 Partage ton objectif poids en commentaire
❤️ Like si tu es prêt(e) pour du VRAI changement
📩 DM pour mes conseils personnalisés GRATUITS
⚡ Follow pour sortir de l'enfer des régimes

#finrégimes #vraiesolutions #expertnutrition #changementdevie"""
        ]
        
        return random.choice(descriptions)

    def select_optimal_country(self) -> Dict:
        """Sélectionne le pays optimal selon l'heure et l'engagement"""
        current_hour = datetime.now().hour
        
        # Logique de sélection basée sur les fuseaux horaires
        if 7 <= current_hour <= 9:  # Matin Europe
            european_countries = [c for c in self.target_countries 
                                 if c["country"] in ["France", "Belgique", "Suisse"]]
            return random.choice(european_countries)
        elif 12 <= current_hour <= 14:  # Midi général
            return random.choice(self.target_countries)
        elif 18 <= current_hour <= 21:  # Soir Europe/Amérique
            if random.random() < 0.7:  # 70% Europe
                return random.choice([c for c in self.target_countries 
                                    if c["country"] in ["France", "Belgique", "Suisse"]])
            else:
                return random.choice([c for c in self.target_countries 
                                    if c["country"] in ["Canada", "USA"]])
        else:
            # Choix aléatoire pondéré par audience_size
            weights = [c["audience_size"] for c in self.target_countries]
            return random.choices(self.target_countries, weights=weights, k=1)[0]

    def generate_voice_over(self, script: str, voice_style: str = "expert") -> str:
        """Génère la voix off avec ElevenLabs"""
        logger.info("🎵 Génération de la voix off...")
        
        if not self.api_keys['elevenlabs']:
            logger.warning("❌ Clé ElevenLabs manquante - simulation")
            return f"voice_simulation_{int(time.time())}.mp3"
            
        try:
            # Nettoyage du script pour synthèse vocale
            clean_script = self.clean_script_for_voice(script)
            
            # Configuration voix selon le style
            voice_configs = {
                "expert": {
                    "voice_id": "21m00Tcm4TlvDq8ikWAM",  # Rachel - professionnelle
                    "stability": 0.75,
                    "similarity_boost": 0.75,
                    "style": 0.2,
                    "use_speaker_boost": True
                },
                "friendly": {
                    "voice_id": "AZnzlk1XvdvUeBnXmlld",  # Elli - amicale
                    "stability": 0.65,
                    "similarity_boost": 0.8,
                    "style": 0.4,
                    "use_speaker_boost": True
                },
                "motivational": {
                    "voice_id": "EXAVITQu4vr4xnSDxMaL",  # Bella - énergique
                    "stability": 0.5,
                    "similarity_boost": 0.9,
                    "style": 0.6,
                    "use_speaker_boost": True
                }
            }
            
            config = voice_configs.get(voice_style, voice_configs["expert"])
            
            # Appel API ElevenLabs
            url = f"https://api.elevenlabs.io/v1/text-to-speech/{config['voice_id']}"
            
            payload = {
                "text": clean_script,
                "model_id": "eleven_multilingual_v2",
                "voice_settings": {
                    "stability": config["stability"],
                    "similarity_boost": config["similarity_boost"],
                    "style": config["style"],
                    "use_speaker_boost": config["use_speaker_boost"]
                }
            }
            
            headers = {
                "Accept": "audio/mpeg",
                "Content-Type": "application/json",
                "xi-api-key": self.api_keys['elevenlabs']
            }
            
            response = requests.post(url, json=payload, headers=headers,
