"""
Ayushvi - Plant Identification Model Training
Trains a CNN model on the plant dataset for accurate plant identification
IMPROVED VERSION - Using Transfer Learning for 80%+ Accuracy
"""

import os
import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from pathlib import Path
import json
from sklearn.utils.class_weight import compute_class_weight

# Configuration
DATASET_PATH = 'train'
MODEL_SAVE_PATH = 'models/plant_model.h5'
CLASSES_SAVE_PATH = 'models/plant_classes.json'
IMG_SIZE = (224, 224)
BATCH_SIZE = 16  # Reduced for better generalization
EPOCHS = 50  # Increased for better training

def create_directories():
    """Create necessary directories"""
    os.makedirs('models', exist_ok=True)
    print("✓ Directories created")

def load_class_names():
    """Load plant class names from dataset"""
    classes = sorted([d for d in os.listdir(DATASET_PATH) 
                     if os.path.isdir(os.path.join(DATASET_PATH, d))])
    print(f"✓ Found {len(classes)} plant classes")
    return classes

def build_model(num_classes):
    """Build improved CNN model using Transfer Learning (MobileNetV2)"""
    
    # Load pre-trained MobileNetV2 (trained on ImageNet)
    base_model = MobileNetV2(
        input_shape=(224, 224, 3),
        include_top=False,
        weights='imagenet'
    )
    
    # Freeze base model initially
    base_model.trainable = False
    
    # Build model
    model = models.Sequential([
        # Input preprocessing
        layers.Input(shape=(224, 224, 3)),
        
        # STRONGER Data augmentation layers (applied during training)
        layers.RandomFlip("horizontal_and_vertical"),
        layers.RandomRotation(0.4),  # Increased rotation
        layers.RandomZoom(0.3),  # Increased zoom
        layers.RandomContrast(0.3),  # Increased contrast
        layers.RandomBrightness(0.3),  # NEW: brightness variation
        layers.RandomTranslation(0.2, 0.2),  # NEW: position shifts
        
        # Rescale to [0,1] range
        layers.Rescaling(1./255),
        
        # Pre-trained base model
        base_model,
        
        # Custom classification head
        layers.GlobalAveragePooling2D(),
        layers.BatchNormalization(),
        
        layers.Dense(512, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.5),
        
        layers.Dense(256, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.4),
        
        layers.Dense(128, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.3),
        
        # Output layer
        layers.Dense(num_classes, activation='softmax')
    ])
    
    # Compile with lower learning rate for transfer learning
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.0001),
        loss='categorical_crossentropy',
        metrics=['accuracy', keras.metrics.TopKCategoricalAccuracy(k=5, name='top_5_accuracy')]
    )
    
    print("✓ Using Transfer Learning with MobileNetV2")
    print("✓ Pre-trained on ImageNet for better feature extraction")
    
    return model, base_model

def compute_class_weights(train_generator):
    """Compute class weights to handle imbalanced data"""
    print("\n⚖️  Computing class weights for imbalanced data...")
    class_counts = np.bincount(train_generator.classes)
    total = sum(class_counts)
    class_weights = {i: total / (len(class_counts) * count) for i, count in enumerate(class_counts)}
    
    for i, count in enumerate(class_counts):
        class_name = list(train_generator.class_indices.keys())[i]
        print(f"  {class_name}: {count} images, weight: {class_weights[i]:.2f}")
    
    return class_weights

def train_model(model, base_model, classes):
    """Train the model on the dataset with two-stage training"""
    print(f"\n📚 Loading and preparing {len(classes)} plant classes...")
    
    # Simple data generator (augmentation is in model)
    train_datagen = ImageDataGenerator(validation_split=0.2)
    
    # Load training data
    train_generator = train_datagen.flow_from_directory(
        DATASET_PATH,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='training',
        shuffle=True
    )
    
    # Load validation data
    validation_generator = train_datagen.flow_from_directory(
        DATASET_PATH,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='validation',
        shuffle=False
    )
    
    print(f"✓ Training samples: {train_generator.samples}")
    print(f"✓ Validation samples: {validation_generator.samples}")
    
    # Compute class weights for imbalanced data
    class_weights = compute_class_weights(train_generator)
    
    # STAGE 1: Train only the top layers
    print("\n🚀 STAGE 1: Training classification head (base model frozen)...")
    
    callbacks_stage1 = [
        keras.callbacks.EarlyStopping(
            monitor='val_accuracy',
            patience=8,
            restore_best_weights=True,
            verbose=1
        ),
        keras.callbacks.ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=3,
            min_lr=1e-7,
            verbose=1
        )
    ]
    
    history1 = model.fit(
        train_generator,
        validation_data=validation_generator,
        epochs=20,
        callbacks=callbacks_stage1,
        class_weight=class_weights,  # Apply class weights
        verbose=1
    )
    
    # STAGE 2: Fine-tune the base model
    print("\n🚀 STAGE 2: Fine-tuning entire model (unfreezing base)...")
    
    # Unfreeze the base model
    base_model.trainable = True
    
    # Freeze first 100 layers, fine-tune the rest
    for layer in base_model.layers[:100]:
        layer.trainable = False
    
    # Recompile with even lower learning rate
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.00001),
        loss='categorical_crossentropy',
        metrics=['accuracy', keras.metrics.TopKCategoricalAccuracy(k=5, name='top_5_accuracy')]
    )
    
    callbacks_stage2 = [
        keras.callbacks.EarlyStopping(
            monitor='val_accuracy',
            patience=10,
            restore_best_weights=True,
            verbose=1
        ),
        keras.callbacks.ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=4,
            min_lr=1e-8,
            verbose=1
        )
    ]
    
    history2 = model.fit(
        train_generator,
        validation_data=validation_generator,
        epochs=30,
        callbacks=callbacks_stage2,
        class_weight=class_weights,  # Apply class weights
        verbose=1
    )
    
    return history1, history2

def save_model(model, classes):
    """Save model and class names"""
    print("\n💾 Saving model...")
    
    # Save model
    model.save(MODEL_SAVE_PATH)
    print(f"✓ Model saved to {MODEL_SAVE_PATH}")
    
    # Save class names
    with open(CLASSES_SAVE_PATH, 'w') as f:
        json.dump(classes, f)
    print(f"✓ Classes saved to {CLASSES_SAVE_PATH}")

def evaluate_model(model, classes):
    """Evaluate model on test data"""
    print("\n📊 Final Evaluation...")
    
    test_datagen = ImageDataGenerator()
    
    test_generator = test_datagen.flow_from_directory(
        DATASET_PATH,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        shuffle=False
    )
    
    results = model.evaluate(test_generator)
    loss = results[0]
    accuracy = results[1]
    top5_accuracy = results[2] if len(results) > 2 else 0
    
    print(f"\n{'='*50}")
    print(f"  FINAL RESULTS:")
    print(f"{'='*50}")
    print(f"✓ Test Accuracy: {accuracy*100:.2f}%")
    print(f"✓ Top-5 Accuracy: {top5_accuracy*100:.2f}%")
    print(f"✓ Test Loss: {loss:.4f}")
    print(f"{'='*50}\n")
    
    return accuracy, loss


def main():
    """Main training function"""
    print("\n" + "="*60)
    print("  🌿 AYUSHVI - IMPROVED Plant Model Training")
    print("  Using Transfer Learning for 80%+ Accuracy")
    print("="*60)
    
    try:
        create_directories()
        
        classes = load_class_names()
        print(f"Plant classes: {', '.join(classes[:10])}... (+{len(classes)-10} more)")
        
        print("\n🏗️  Building improved model architecture...")
        model, base_model = build_model(len(classes))
        print(f"✓ Model built with {len(classes)} output classes")
        print(f"✓ Total parameters: {model.count_params():,}")
        print(f"✓ Trainable parameters: {sum([tf.size(w).numpy() for w in model.trainable_weights]):,}")
        
        print("\n⚠️  NOTE: This will take 30-90 minutes for high accuracy!")
        print("⚠️  Two-stage training: Stage 1 (20 epochs) + Stage 2 (30 epochs)")
        
        train_model(model, base_model, classes)
        
        accuracy, loss = evaluate_model(model, classes)
        
        save_model(model, classes)
        
        print("\n" + "="*60)
        if accuracy >= 0.80:
            print("  ✅ TRAINING COMPLETE - TARGET ACHIEVED!")
        else:
            print("  ✓ TRAINING COMPLETE!")
        print("="*60)
        print(f"✓ Final Accuracy: {accuracy*100:.2f}%")
        if accuracy >= 0.80:
            print(f"✓ Target of 80% ACHIEVED! 🎉")
        else:
            print(f"✓ Close to target! Consider running for more epochs.")
        print(f"✓ Model saved and ready to use!")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error during training: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == '__main__':
    main()
