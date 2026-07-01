import logging

logger = logging.getLogger(__name__)

SAMPLE_PLANTS = {
    'plant_tulsi': {
        'id': 'plant_tulsi',
        'name': 'Tulsi (Holy Basil)',
        'scientificName': 'Ocimum sanctum',
        'description': 'Sacred herb in Ayurveda, known for its healing properties',
        'imageUrl': 'https://via.placeholder.com/400?text=Tulsi',
        'medicinalProperties': ['Antibacterial', 'Anti-inflammatory', 'Antioxidant'],
        'nutritionalValue': 'Rich in Vitamin K, Vitamin C, and minerals',
        'ayurvedicUses': ['Cough relief', 'Immunity boost', 'Stress relief'],
        'homeRemedies': ['Tulsi tea for cough'],
        'emergencyUses': ['High fever management'],
        'preparationMethods': [{'name': 'Tulsi Tea', 'instructions': 'Boil leaves for 5 minutes', 'benefits': ['Anti-inflammatory']}],
        'season': 'Year-round',
        'region': 'India',
        'dosage': '3-6 leaves daily',
        'contraindications': []
    },
    'plant_neem': {
        'id': 'plant_neem',
        'name': 'Neem',
        'scientificName': 'Azadirachta indica',
        'description': 'Blood purifier and skin healer',
        'imageUrl': 'https://via.placeholder.com/400?text=Neem',
        'medicinalProperties': ['Blood purifying', 'Skin healing', 'Antifungal'],
        'nutritionalValue': 'Contains fatty acids',
        'ayurvedicUses': ['Skin diseases', 'Blood purification'],
        'homeRemedies': ['Neem paste for acne'],
        'emergencyUses': ['Skin infections'],
        'preparationMethods': [{'name': 'Neem Paste', 'instructions': 'Crush leaves', 'benefits': ['Skin healing']}],
        'season': 'Year-round',
        'region': 'India',
        'dosage': '2-3 leaves daily',
        'contraindications': []
    }
}

class PlantService:
    @staticmethod
    def get_plant_by_id(plant_id):
        return SAMPLE_PLANTS.get(plant_id)
    
    @staticmethod
    def save_plant_to_user_history(uid, plant_id):
        logger.info(f"User {uid} saved plant {plant_id}")
        return True
    
    @staticmethod
    def get_user_plant_history(uid, page=1, limit=20):
        plants = list(SAMPLE_PLANTS.values())
        total = len(plants)
        start = (page - 1) * limit
        end = start + limit
        return {'plants': plants[start:end], 'total': total, 'page': page, 'limit': limit}
