import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
import os

# Exactly 10 predefined breeds
BREEDS = [
    "Labrador Retriever", "German Shepherd", "Golden Retriever", 
    "French Bulldog", "Bulldog", "Poodle", "Beagle", 
    "Rottweiler", "German Shorthaired Pointer", "Dachshund"
]

def predict_breed(image_path, model_path):
    if not os.path.exists(model_path):
        return "Model not found. Run train_model.py first."
    
    try:
        model = tf.keras.models.load_model(model_path)
    except Exception as e:
        return f"Error loading model: {str(e)}"
    
    img = image.load_img(image_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0  # Normalize if MobileNetV2 rescale was 1./255
    
    predictions = model.predict(img_array)
    class_index = np.argmax(predictions[0])
    
    # Return exactly ONE breed prediction from the 10 classes
    return BREEDS[class_index]
