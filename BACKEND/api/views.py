from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import logging
from django.apps import apps
from .utils import FruitClassifier
from .serializers import FruitImageSerializer


logger = logging.getLogger(__name__)

class FruitPredictionView(APIView):
    """ faire la prédiction sur une image de fruit téléchargée """
    
    def post(self, request):
        # 1. Validation automatique par le Serializer
        serializer = FruitImageSerializer(data=request.data)
        
        if not serializer.is_valid():
            # Renvoie automatiquement les erreurs de format ou d'absence de fichier
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        # 2. Récupération des données validées
        image_file = serializer.validated_data['image']
        
        api_config = apps.get_app_config('api')
    
    # On accède à l'attribut 'model' que vous avez défini dans votre classe ApiConfig
        model = api_config.cnn_model
        
        if model is None:
            return Response({"error": "Modèle non chargé"}, status=status.HTTP_503_SERVICE_UNAVAILABLE)

        try:
            # 3. Traitement et Prédiction
            image = FruitClassifier.prepare_image(image_file)
            
            if image is None:
                return Response({"error": "Échec du prétraitement"}, status=422)

            result = FruitClassifier.get_model_result(model, image)
            
            return Response(result, status=status.HTTP_200_OK)

        except Exception as e:
            logger.error(f"Erreur inattendue : {e}")
            return Response({"error": "Erreur interne"}, status=500)