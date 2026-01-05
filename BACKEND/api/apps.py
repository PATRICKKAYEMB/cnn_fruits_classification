from django.apps import AppConfig
from tensorflow.keras.models import load_model
import os
import logging


logger = logging.getLogger(__name__)


class ApiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = "api"

    model = None
    def ready(self):
        """ charger le modèle CNN au démarrage de l'application """

        if os.environ.get('RUN_MAIN') == 'true':

            try:
                BASE_DIR = os.path.dirname(os.path.abspath(__file__))
                model_path = (os.path.join(BASE_DIR,"model","fruit_classification_model.h5"))
                self.model = load_model(model_path)
                logger.info(f"Modèle CNN chargé avec succès depuis {model_path}")
            except Exception as e:
                logger.error(f"Erreur critique lors du chargement du modèle : {e}")


