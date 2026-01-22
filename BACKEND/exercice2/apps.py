from django.apps import AppConfig
import os
import logging
from tensorflow.keras.model import load_model


logger = logging.getLogger(__name__)


class Exercice2Config(AppConfig):
    name = "exercice2"
    model= None

    def ready(self):
        """ lancer le modele cnn au demarage de l'application """

        try:

            BASE_DIR = os.path.dirname(os.path.abspath(__file__))

            model_path = os.path.join(BASE_DIR,"dl_model","SmoleDatasetMulticlasse.h5")
            self.model = load_model(model_path)

            logger.info(f"le modele est chager avec succes")
        except Exception as e:
            logger.error(f"erreur lors du chargement du model {e}")