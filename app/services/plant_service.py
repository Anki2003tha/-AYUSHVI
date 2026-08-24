"""
Plant Service - Handles plant identification and model management
Hybrid mode:
1) Ayurvedic YOLOv8 detector from sibling project (preferred)
2) TensorFlow classifier from mini_project (fallback)
"""
import os
import json
import importlib
import numpy as np
from PIL import Image

from app.utils.helpers import get_plant_info, format_confidence
from app.utils.constants import MODEL_PATHS, AYURVEDIC_MODEL_PATHS

try:
    tf = importlib.import_module('tensorflow')
except Exception:
    tf = None

try:
    from ultralytics import YOLO
except Exception:
    YOLO = None


class PlantService:
    """Service for plant identification operations"""

    _instance = None
    _model = None  # Can be ultralytics.YOLO or tf.keras model
    _classes = None
    _model_loaded = False
    _backend = None
    _ayurvedic_meta = []

    def __new__(cls):
        """Singleton pattern - ensures only one instance"""
        if cls._instance is None:
            cls._instance = super(PlantService, cls).__new__(cls)
        return cls._instance

    @classmethod
    def initialize(cls):
        """Initialize and load the best available model"""
        instance = cls()
        instance._load_model()
        return instance

    def _load_model(self):
        """Load model(s), preferring Ayurvedic YOLOv8 if available."""
        if self._load_ayurvedic_model():
            return True

        return self._load_tensorflow_model()

    def _load_tensorflow_model(self):
        """Load the trained TensorFlow plant identification model."""
        try:
            if tf is None:
                print("⚠ TensorFlow not available; skipping TensorFlow backend.")
                return False

            model_path = MODEL_PATHS['plant_model']
            classes_path = MODEL_PATHS['classes']

            if os.path.exists(model_path) and os.path.exists(classes_path):
                self._model = tf.keras.models.load_model(model_path)
                with open(classes_path, 'r') as f:
                    self._classes = json.load(f)
                self._model_loaded = True
                self._backend = 'tensorflow'
                print("✓ Plant identification model loaded successfully (TensorFlow backend)")
                return True

            print("⚠ Plant model not found. Run train_model.py to train the model.")
            return False
        except Exception as e:
            print(f"Error loading TensorFlow model: {e}")
            return False

    def _load_ayurvedic_model(self):
        """Load Ayurvedic YOLOv8 model from sibling project if present."""
        try:
            if YOLO is None:
                return False

            model_path = AYURVEDIC_MODEL_PATHS['model']
            metadata_path = AYURVEDIC_MODEL_PATHS['metadata']

            if not (os.path.exists(model_path) and os.path.exists(metadata_path)):
                return False

            self._model = YOLO(model_path)
            with open(metadata_path, 'r', encoding='utf-8') as f:
                self._ayurvedic_meta = json.load(f)

            names = self._model.names
            if isinstance(names, dict):
                self._classes = [names[k] for k in sorted(names.keys())]
            else:
                self._classes = list(names)

            self._model_loaded = True
            self._backend = 'ayurvedic_yolov8'
            print("✓ Ayurvedic YOLOv8 model loaded successfully (combined project mode)")
            return True
        except Exception as e:
            print(f"Warning: could not load Ayurvedic YOLOv8 model: {e}")
            return False

    def is_model_loaded(self):
        """Check if model is loaded"""
        return self._model_loaded

    def predict_plant(self, image_array, top_k=3):
        """
        Predict plant from image array.

        Returns:
            Tuple of (best_name, best_confidence, candidates_list)
        """
        if not self._model_loaded or self._model is None:
            return None, 0, []

        if self._backend == 'ayurvedic_yolov8':
            return self._predict_ayurvedic_yolo(image_array, top_k=top_k)

        return self._predict_tensorflow(image_array, top_k=top_k)

    def _predict_tensorflow(self, image_array, top_k=3):
        """Predict using the original TensorFlow classifier backend."""
        try:
            if tf is None:
                return None, 0, []
            if not self._classes:
                return None, 0, []

            img = tf.image.resize(image_array, (224, 224))
            img = np.expand_dims(img, axis=0)
            img = img / 255.0

            predictions = np.asarray(self._model.predict(img, verbose=0)[0], dtype=float)  # type: ignore[attr-defined]
            sorted_idx = np.argsort(predictions)[::-1]

            candidates = []
            for idx in sorted_idx[:top_k]:
                candidates.append({
                    'name': self._classes[idx],
                    'confidence': float(predictions[idx])
                })

            best_idx = sorted_idx[0]
            best_name = self._classes[best_idx]
            best_conf = float(predictions[best_idx])
            return best_name, best_conf, candidates

        except Exception as e:
            print(f"Error in TensorFlow prediction: {e}")
            return None, 0, []

    def _predict_ayurvedic_yolo(self, image_array, top_k=3):
        """Predict using custom Ayurvedic YOLOv8 detection backend."""
        try:
            if not self._classes:
                return None, 0, []

            # Multi-pass detection: stricter to more permissive
            candidate_results = []
            passes = [
                {'conf': 0.25, 'imgsz': 640, 'augment': False},
                {'conf': 0.15, 'imgsz': 960, 'augment': False},
                {'conf': 0.05, 'imgsz': 1280, 'augment': True},
            ]

            for p in passes:
                results = self._model.predict(  # type: ignore[attr-defined]
                    source=image_array,
                    conf=p['conf'],
                    imgsz=p['imgsz'],
                    augment=p['augment'],
                    verbose=False
                )
                if results and results[0].boxes is not None and len(results[0].boxes) > 0:
                    candidate_results = results
                    break

            # Emergency fallback: get weak detections rather than returning none
            if not candidate_results:
                weak = self._model.predict(  # type: ignore[attr-defined]
                    source=image_array,
                    conf=0.001,
                    imgsz=1280,
                    augment=True,
                    max_det=300,
                    verbose=False
                )
                if weak and weak[0].boxes is not None and len(weak[0].boxes) > 0:
                    candidate_results = weak
                else:
                    return None, 0, []

            boxes = candidate_results[0].boxes
            if boxes is None:
                return None, 0, []

            # Aggregate max confidence per class
            class_conf = {}
            for box in boxes:
                cls_id = int(box.cls[0])
                conf = float(box.conf[0])
                name = self._classes[cls_id] if cls_id < len(self._classes) else str(cls_id)
                class_conf[name] = max(class_conf.get(name, 0.0), conf)

            ranked = sorted(class_conf.items(), key=lambda x: x[1], reverse=True)
            candidates = [
                {'name': name, 'confidence': conf}
                for name, conf in ranked[:top_k]
            ]

            best_name, best_conf = ranked[0]
            return best_name, best_conf, candidates

        except Exception as e:
            print(f"Error in Ayurvedic YOLO prediction: {e}")
            return None, 0, []

    def _get_ayurvedic_info(self, plant_name):
        """Get plant info from Ayurvedic metadata JSON."""
        for item in self._ayurvedic_meta:
            if item.get('name') == plant_name:
                use_text = item.get('use', '')
                info_text = item.get('info', '')
                return {
                    'scientific_name': item.get('scifi', 'Unknown'),
                    'family': 'Unknown',
                    'benefits': [use_text] if use_text else [],
                    'care_tips': ['Keep in suitable sunlight and water as needed'],
                    'uses': [use_text] if use_text else [],
                    'ayurvedic_uses': [use_text] if use_text else [],
                    'home_remedies': [info_text] if info_text else [],
                    'hindi_name': item.get('hindi', ''),
                    'common_names': item.get('common', ''),
                    'original_name': item.get('original', ''),
                    'info': info_text,
                    'reference_link': item.get('link', '')
                }
        return get_plant_info(plant_name)

    def identify_plant_from_file(self, file_stream, top_k=3):
        """
        Identify plant from file stream.

        Returns:
            Dictionary with plant identification results.
        """
        if not self._model_loaded:
            return {
                'success': False,
                'error': 'Plant identification model not loaded. Please train the model first.'
            }

        try:
            img = Image.open(file_stream).convert('RGB')
            img_array = np.array(img)

            plant_name, confidence, candidates = self.predict_plant(img_array, top_k=top_k)
            if plant_name is None:
                return {
                    'success': False,
                    'error': 'Could not confidently identify this plant. Try a clearer single-leaf image with plain background and good lighting.'
                }

            if self._backend == 'ayurvedic_yolov8':
                plant_info_map = {c['name']: self._get_ayurvedic_info(c['name']) for c in candidates}
                plant_info = plant_info_map.get(plant_name, self._get_ayurvedic_info(plant_name))
                note = 'Identified using combined Ayurvedic YOLOv8 model.'
            else:
                plant_info_map = {c['name']: get_plant_info(c['name']) for c in candidates}
                plant_info = plant_info_map.get(plant_name, get_plant_info(plant_name))
                note = ''

            confidence_pct = round(confidence * 100, 2)
            confidence_level = format_confidence(confidence_pct)

            return {
                'success': True,
                'plant_name': plant_name,
                'confidence': confidence_pct,
                'confidence_level': confidence_level,
                'info': plant_info,
                'candidates': [
                    {
                        'name': c['name'],
                        'confidence': round(c['confidence'] * 100, 2)
                    }
                    for c in candidates
                ],
                'candidate_info': plant_info_map,
                'note': note
            }

        except Exception as e:
            print(f"Error identifying plant: {e}")
            return {'success': False, 'error': str(e)}


def initialize_plant_model():
    """Initialize the plant service (called on app startup)"""
    return PlantService.initialize()


def get_plant_service():
    """Get the plant service instance"""
    return PlantService()
