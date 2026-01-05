import numpy as np
from tensorflow.keras.preprocessing.image import img_to_array, load_img
import logging

logger = logging.getLogger(__name__)

#  la liste des classes de fruits que le modèle peut prédire
FRUIT_CLASSES = [
    'apple fruit', 'banana fruit', 'cherry fruit', 'chickoo fruit',
    'grapes fruit', 'kiwi fruit', 'mango fruit', 'orange fruit', 'strawberry fruit'
]

class FruitClassifier:

    @staticmethod
    def prepare_image(img_path, target_size=(224, 224)):
        """ 
        S'occupe UNIQUEMENT de transformer l'image en chiffres.
        """
        try:
            
            img = load_img(img_path, target_size=target_size)
            img_array = img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0)
            img_array /= 255.0  
            return img_array
        except Exception as e:
            logger.error(f"Erreur lors de la transformation de l'image : {e}")
            return None

    @staticmethod
    def get_model_result(model, img_array):
        """
        S'occupe de faire la prédiction et d'interpréter le résultat.
        """
        try:
            preds = model.predict(img_array)
            index = np.argmax(preds)
            
            predicted_class = FRUIT_CLASSES[index]
            confidence = round(float(preds[0][index]) * 100, 2)
            
            return {
                "class": predicted_class,
                "confidence": confidence,
                "all_preds": preds.tolist() 
            }
        except Exception as e:
            logger.error(f"Erreur lors de la prédiction : {e}")
            return None