import numpy as np
from tensorflow.keras.preprocessing.image import img_to_array, load_img
from PIL import Image
import io
import logging

logger = logging.getLogger(__name__)

#  la liste des classes de fruits que le modèle peut prédire
# Mapping des classes techniques vers le français
FRUIT_TRANSLATION = {
    'apple fruit': 'Pomme',
    'banana fruit': 'Banane',
    'cherry fruit': 'Cerise',
    'chickoo fruit': 'Sapotille (Chickoo)',
    'grapes fruit': 'Raisin',
    'kiwi fruit': 'Kiwi',
    'mango fruit': 'Mangue',
    'orange fruit': 'Orange',
    'strawberry fruit': 'Fraise'
}

# Liste ordonnée correspondant exactement à train_ds.class_names
CLASS_NAMES = [
    'apple fruit', 'banana fruit', 'cherry fruit', 'chickoo fruit',
    'grapes fruit', 'kiwi fruit', 'mango fruit', 'orange fruit', 'strawberry fruit'
]

class FruitClassifier:

    @staticmethod
    def prepare_image(image_file, target_size=(224, 224)):
        """ 
        Lit l'image directement depuis la mémoire (Django) ou un chemin.
        """
        try:
            # Si image_file est un objet de Django (InMemoryUploadedFile)
            if hasattr(image_file, 'file'):
                img = Image.open(image_file)
            else:
                # Si c'est un chemin vers un fichier
                img = Image.open(image_file)

            # Redimensionnement avec Pillow (équivalent à load_img)
            img = img.convert('RGB') # S'assure que l'image a 3 canaux (pas de PNG transparent)
            img = img.resize(target_size)
            
            img_array = img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0)
            img_array = img_array.astype('float32') / 255.0  
            return img_array
        except Exception as e:
            logger.error(f"Erreur lors de la transformation de l'image : {e}")
            return None

    @staticmethod
    def get_model_result(model, img_array):
        # ... (Gardez votre code get_model_result tel quel, il est très bien)
        try:
            preds = model.predict(img_array)
            index = np.argmax(preds)
            confidence = float(preds[0][index])

            # GESTION DU LION / DRAGON (Le seuil de sécurité)
            if confidence < 0.75: # Si moins de 60% de certitude
                return {
                    "class": "Inconnu",
                    "confidence": round(confidence * 100, 2),
                    "message": "Cet objet n'est pas reconnu comme un fruit connu."
                }
            
            predicted_class = CLASS_NAMES[index]
            predicted_fruit = FRUIT_TRANSLATION.get(predicted_class, predicted_class)
            
            return {
                "class": predicted_fruit,
                "confidence": round(confidence * 100, 2),
                "status": "success"
            }
        except Exception as e:
            logger.error(f"Erreur lors de la prédiction : {e}")
            return None