import os
import logging
from tensorflow.keras.preprocessing.image import load_img,img_to_array
import numpy as np



logger = logging.getLogger(__name__)


FRUITS_CLASSES =[
    "banane","coco","annana","big"
]

class FruitClassification:

    @staticmethod
    def prepare_image(image):

        """ transformer l'image pour la classification"""
        try:

            img = load_img(image)
            img_array = img_to_array(img)
            img_dims = np.expand_dims(img_array,axis=0)
            img_dims /=255.0
            return img_dims
        except Exception as e:

            logger.error(f"echec lors de la transformation de l'image pour la classification {e}")

    @staticmethod
    def model_prediction(image,model):
        """ faire la prediction du modele"""
        try:
            
           result = model.predict(image)
           index = np.argmax(result)
           label = FRUITS_CLASSES[index]
           confidence= round(float([result][index] *100),2)

           return {
               'label':label,
               "confidence":confidence,
           }

        except Exception as e:
            logger.error(f"echec lors de la prediction du modele {e}")

