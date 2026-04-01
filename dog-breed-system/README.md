# Dog Breed Identification and Owner Specific Details Extraction System

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize Machine Learning Model**
   Run the model generation script to setup the CNN for classification:
   ```bash
   python train_model.py
   ```
   *(Note: This creates an initialized model file required by the backend. To train correctly, place dog images in the `dataset/` folder first.)*

3. **Start the Application**
   ```bash
   python app.py
   ```

4. **Access the Application**
   Open your browser and navigate to: `http://127.0.0.1:5000`

## Features Included
- **Module 1**: Dog Breed pre-trained CNN Classifier (10 classes).
- **Module 2**: Vaccine checklist with warning messages based on breed.
- **Module 3 & 4**: EasyOCR for scanning Aadhaar Name and Address cleanly, integrated with Google Maps location links.
- **Module 5**: Split screen Bootstrap 5 dashboard with responsive UI.
- **Module 6**: SQLite persistence for Owner Data and Dog extraction info.
- Fully RESTful Flask integration handling dynamic UI components.

## Technical Requirements Fulfilled
- Exactly one dog prediction (MobileNetV2 outputs argmax of 10 constraints).
- Tesseract/EasyOCR fallback pattern extraction.
- Strict structure inside `dog-breed-system/`.
