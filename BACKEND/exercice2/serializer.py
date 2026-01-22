from rest_framework import serializers
import os

class FruitImageSerializer(serializers.Serializer):
    """
    Serializer pour gérer le téléchargement d'images de fruits.
    """
    image = serializers.ImageField(required=True)

    def validate_image(self, value):
        """
        Vérifie si l'extension du fichier est autorisée.
        """
        ext = os.path.splitext(value.name)[1].lower()
        valid_extensions = ['.jpg', '.jpeg', '.png']
        if ext not in valid_extensions:
            raise serializers.ValidationError("Format d'image non supporté. Utilisez JPG ou PNG.")
        return value