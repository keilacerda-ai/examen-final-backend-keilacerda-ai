from rest_framework import serializers
from .models import Artist, Album
from django.core.files.base import ContentFile
import base64

class ArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artist
        fields = "__all__"


class AlbumSerializer(serializers.ModelSerializer):
    class Meta:
        model = Album
        fields = "__all__"