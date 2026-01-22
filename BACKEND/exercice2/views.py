from django.shortcuts import render
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializer import FruitImageSerializer
from .apps import AppConfig
from .utils import FruitClassification
import logging

# Create your views here.


logger = logging.getLogger(__name__)


class PredictionApiView(APIView):

    def reponse (self,request):
        serializer = FruitImageSerializer(data= request.data)

        if not serializer.is_valid:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
        image = serializer.validated_data['image']
        model = AppConfig.model

        image = FruitClassification.prepare_image(image)

        if not image:

            return Response({"error":"aucune image n'a ete envoyer"},status=status.HTTP_404_NOT_FOUND)
        if not model:

            return Response ({"error":"aucun modele n'est envoyer"},status=status.HTTP_404_NOT_FOUND)

        result = FruitClassification()

        result  = result.model_prediction(image,model)

        return Response (result,status=status.HTTP_200_OK)