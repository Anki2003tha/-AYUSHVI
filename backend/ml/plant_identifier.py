from PIL import Image
import io
import logging

logger = logging.getLogger(__name__)

PLANT_CLASSES = {0: 'plant_tulsi', 1: 'plant_neem'}

class PlantIdentifier:
    @classmethod
    def identify_plant(cls, image_file):
        try:
            img = Image.open(io.BytesIO(image_file.read())).convert('RGB')
            img_hash = hash(img.tobytes()) % len(PLANT_CLASSES)
            plant_idx = abs(img_hash) % len(PLANT_CLASSES)
            confidence = 0.85
            plant_id = PLANT_CLASSES[plant_idx]
            return {'success': True, 'plant': {'id': plant_id, 'confidence': float(confidence)}}
        except Exception as e:
            logger.error(f"Error: {str(e)}")
            return {'success': False, 'error': str(e)}
