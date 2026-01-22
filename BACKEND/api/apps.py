from django.apps import AppConfig
from django.conf import settings
from tensorflow.keras.models import load_model
import os
import logging

logger = logging.getLogger(__name__)

class ApiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = "api"

    cnn_model = None
    _model_loaded = False

    def ready(self):
        # Évite le double chargement dans Django
        if self._model_loaded:
            return

        try:
            model_path = os.path.join(
                settings.BASE_DIR,
                "api",
                "model",
                "SmoleDatasetMulticlasseFinal2.keras"
            )

            if not os.path.exists(model_path):
                raise FileNotFoundError(f"Modèle introuvable : {model_path}")

            # SOLUTION ICI : compile=False
            # Cela permet de charger les poids et la structure sans que Keras 
            # ne vérifie les connexions d'entraînement (Data Augmentation)
            self.cnn_model = load_model(model_path, compile=False)
            
            # On re-compile manuellement avec les paramètres de base
            self.cnn_model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])

            self._model_loaded = True
            logger.info(f"✅ Modèle CNN chargé avec succès (Fix appliqué)")

        except Exception as e:
            logger.error(f"❌ Erreur critique lors du chargement du modèle : {e}")
