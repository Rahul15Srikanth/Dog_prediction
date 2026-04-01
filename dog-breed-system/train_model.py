import os
import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D
from tensorflow.keras.models import Model
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# 10 exactly predefined breeds
BREEDS = [
    "Labrador Retriever", "German Shepherd", "Golden Retriever", 
    "French Bulldog", "Bulldog", "Poodle", "Beagle", 
    "Rottweiler", "German Shorthaired Pointer", "Dachshund"
]

def build_model(num_classes=10):
    base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dense(128, activation='relu')(x)
    predictions = Dense(num_classes, activation='softmax')(x)
    
    model = Model(inputs=base_model.input, outputs=predictions)
    
    for layer in base_model.layers:
        layer.trainable = False
        
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    return model

def train_or_save_dummy():
    dataset_dir = os.path.join(os.path.dirname(__file__), 'dataset')
    model_path = os.path.join(os.path.dirname(__file__), 'models', 'dog_classifier.h5')
    
    # Check if dataset has subdirectories and images
    has_data = False
    if os.path.exists(dataset_dir):
        subdirs = [os.path.join(dataset_dir, d) for d in os.listdir(dataset_dir) if os.path.isdir(os.path.join(dataset_dir, d))]
        if len(subdirs) >= 10:
            has_data = True
            
    model = build_model(10)
    
    if has_data:
        print("Dataset found. Starting training...")
        train_datagen = ImageDataGenerator(rescale=1./255, validation_split=0.2)
        train_generator = train_datagen.flow_from_directory(
            dataset_dir,
            target_size=(224, 224),
            batch_size=32,
            class_mode='categorical',
            subset='training'
        )
        val_generator = train_datagen.flow_from_directory(
            dataset_dir,
            target_size=(224, 224),
            batch_size=32,
            class_mode='categorical',
            subset='validation'
        )
        model.fit(train_generator, validation_data=val_generator, epochs=5)
        model.save(model_path)
        print(f"Model trained and saved to {model_path}")
    else:
        print("No valid dataset found with 10 classes.")
        print(f"Creating an untrained MobileNetV2 model architecture for 10 classes at {model_path} for system pipeline testing.")
        model.save(model_path)

if __name__ == "__main__":
    train_or_save_dummy()
