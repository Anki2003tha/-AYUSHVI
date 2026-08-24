"""
Constants - Application-wide constants and static data
"""

from pathlib import Path

# Plant database with detailed information
PLANT_DATABASE = {
    'Neem': {
        'scientific_name': 'Azadirachta indica',
        'family': 'Meliaceae',
        'benefits': ['Antimicrobial', 'Anti-inflammatory', 'Immune booster'],
        'care_tips': ['Water regularly', 'Place in bright sunlight', 'Use well-draining soil'],
        'uses': ['Traditional medicine', 'Pest control', 'Skincare'],
        'ayurvedic_uses': ['Neem leaf paste for skin soothing', 'Neem water gargle for oral hygiene', 'Neem oil as a mild scalp cleanser'],
        'home_remedies': ['Boil 5-7 leaves in water and use as a facial rinse for acne-prone skin', 'Mix neem powder with turmeric for a purifying face pack', 'Neem twigs traditionally used as a natural toothbrush']
    },
    'Mint': {
        'scientific_name': 'Mentha',
        'family': 'Lamiaceae',
        'benefits': ['Aids digestion', 'Cooling effect', 'Fresh aroma'],
        'care_tips': ['Keep soil moist', 'Partial shade acceptable', 'Prune regularly'],
        'uses': ['Cooking', 'Tea', 'Aromatherapy'],
        'ayurvedic_uses': ['Pudina tea for easing bloating', 'Mint steam inhalation for nasal relief'],
        'home_remedies': ['Crush fresh mint with honey for a soothing throat mix', 'Mint leaves in buttermilk to calm the stomach', 'Use mint paste with sandalwood to cool the skin']
    },
    'Tulsi': {
        'scientific_name': 'Ocimum tenuiflorum',
        'family': 'Lamiaceae',
        'benefits': ['Boosts immunity', 'Antistress', 'Antibacterial'],
        'care_tips': ['Regular watering', 'Bright sunlight', 'Well-draining soil'],
        'uses': ['Religious significance', 'Herbal tea', 'Traditional medicine'],
        'ayurvedic_uses': ['Tulsi tea to soothe cough and cold', 'Chew 2-3 leaves daily for respiratory support'],
        'home_remedies': ['Tulsi ginger tea for sore throat', 'Tulsi leaves with honey for mild cough', 'Tulsi steam inhalation for congestion relief']
    },
    'Lemon': {
        'scientific_name': 'Citrus limon',
        'family': 'Rutaceae',
        'benefits': ['Vitamin C', 'Aids digestion', 'Detoxifying'],
        'care_tips': ['6-8 hours sunlight', 'Well-draining soil', 'Regular watering'],
        'uses': ['Cooking', 'Juice', 'Cleaning'],
        'ayurvedic_uses': ['Warm lemon water in the morning for digestion', 'Lemon zest as a mild appetite stimulant'],
        'home_remedies': ['Honey-lemon water for soothing throat', 'Lemon peel steam for stuffy nose', 'Lemon juice with rock salt as a digestive sherbet']
    },
    'Rose': {
        'scientific_name': 'Rosa',
        'family': 'Rosaceae',
        'benefits': ['Aesthetic beauty', 'Fragrance', 'Mood booster'],
        'care_tips': ['Full sunlight', 'Regular pruning', 'Moist soil'],
        'uses': ['Decoration', 'Perfume', 'Skincare'],
        'ayurvedic_uses': ['Rose petal infusion for cooling the body (sheetal)', 'Gulkand (rose petal preserve) for mild acidity relief'],
        'home_remedies': ['Rose water as a gentle facial toner', 'Cool rose petal tea to reduce heat rash feeling', 'Mix rose petals with milk for a calming face pack']
    },
    'Papaya': {
        'scientific_name': 'Carica papaya',
        'family': 'Caricaceae',
        'benefits': ['Rich in enzymes', 'Supports digestion', 'Vitamin A source'],
        'care_tips': ['Plenty of sunlight', 'Deep but infrequent watering', 'Well-draining soil with compost'],
        'uses': ['Fruit consumption', 'Enzyme source', 'Skincare'],
        'ayurvedic_uses': ['Papaya pulp face mask for mild exfoliation', 'Raw papaya pieces with black salt to aid digestion'],
        'home_remedies': ['Mashed ripe papaya with honey as a gentle skin brightener', 'Papaya leaf decoction traditionally used for platelet support (consult doctor)']
    },
    'Palak(Spinach)': {
        'scientific_name': 'Spinacia oleracea',
        'family': 'Amaranthaceae',
        'benefits': ['Iron rich', 'Supports hemoglobin', 'Good for eyes'],
        'care_tips': ['Partial shade to sun', 'Consistent moisture', 'Loose fertile soil'],
        'uses': ['Cooking', 'Green smoothies', 'Iron supplementation'],
        'ayurvedic_uses': ['Lightly cooked palak with ghee for better absorption', 'Palak soup for gentle nourishment post-illness'],
        'home_remedies': ['Palak dal for iron boost', 'Palak with lemon to improve iron uptake']
    },
    'Parijatha': {
        'scientific_name': 'Nyctanthes arbor-tristis',
        'family': 'Oleaceae',
        'benefits': ['Fragrant flowers', 'Traditionally soothing joints'],
        'care_tips': ['Well-drained soil', 'Full to partial sun', 'Avoid overwatering'],
        'uses': ['Ornamental', 'Traditional decoctions'],
        'ayurvedic_uses': ['Leaves decoction traditionally used for joint comfort', 'Flowers used in mild aromatic teas'],
        'home_remedies': ['Parijatha leaf tea (light) for seasonal aches, consult practitioner', 'Use flowers in warm bath for relaxation']
    },
    'Pomoegranate': {
        'scientific_name': 'Punica granatum',
        'family': 'Lythraceae',
        'benefits': ['Antioxidant rich', 'Iron supportive', 'Heart friendly'],
        'care_tips': ['Full sun', 'Deep watering every 7-10 days', 'Prune to open canopy'],
        'uses': ['Fruit', 'Juice', 'Culinary'],
        'ayurvedic_uses': ['Dried peel powder with honey for mild digestive support', 'Pomegranate juice for anemia support'],
        'home_remedies': ['Pomegranate rind infusion for loose motions (light and short-term)', 'Seeds with black salt to aid digestion']
    },
    'Pumpkin': {
        'scientific_name': 'Cucurbita maxima',
        'family': 'Cucurbitaceae',
        'benefits': ['Beta-carotene rich', 'Gut friendly', 'Cooling'],
        'care_tips': ['Full sun', 'Even moisture', 'Nutrient-rich soil'],
        'uses': ['Cooking', 'Soups', 'Seeds as snacks'],
        'ayurvedic_uses': ['Pumpkin soup for light, sattvic meals', 'Roasted seeds for healthy fats'],
        'home_remedies': ['Pumpkin mash with a pinch of cumin for easy digestion', 'Pumpkin seed powder in smoothies for zinc']
    },
    'Raddish': {
        'scientific_name': 'Raphanus sativus',
        'family': 'Brassicaceae',
        'benefits': ['Supports liver function', 'Rich in fiber'],
        'care_tips': ['Full sun', 'Light well-drained soil', 'Regular watering to avoid bitterness'],
        'uses': ['Salads', 'Pickles', 'Juice'],
        'ayurvedic_uses': ['Mooli with ajwain to ease bloating', 'Radish juice in small quantities for detox support'],
        'home_remedies': ['Lightly sautéed radish with turmeric to reduce pungency', 'Radish leaf stir-fry for additional iron']
    }
}

# Default plant info for unknown plants
DEFAULT_PLANT_INFO = {
    'scientific_name': 'Unknown',
    'family': 'Unknown',
    'benefits': ['Provides oxygen', 'Natural beauty', 'Air purification'],
    'care_tips': ['Regular watering', 'Adequate sunlight', 'Well-draining soil'],
    'uses': ['Decoration', 'Air purification'],
    'ayurvedic_uses': ['General green presence helps lower stress perception'],
    'home_remedies': ['Keep nearby for visual calm; add fresh leaves of known herbs to warm water for gentle inhalation']
}

# Model paths
MODEL_PATHS = {
    'plant_model': 'models/plant_model.h5',
    'classes': 'models/plant_classes.json'
}

# Local Ayurvedic model integration paths (single-project architecture)
BASE_DIR = Path(__file__).resolve().parents[2]
AYURVEDIC_PROJECT_DIR = BASE_DIR / 'assets' / 'ayurvedic'
AYURVEDIC_MODEL_PATHS = {
    'model': str(AYURVEDIC_PROJECT_DIR / 'weights' / 'best.pt'),
    'metadata': str(AYURVEDIC_PROJECT_DIR / 'plant_data.json')
}
