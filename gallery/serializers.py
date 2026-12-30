from rest_framework import serializers
from .models import Gallery


# Public gallery serializer
class GallerySerializer(serializers.ModelSerializer):

    class Meta:
        model = Gallery
        fields = [
            'id',
            'title',
            'image',
        ]
        read_only_fields = fields


# Admin gallery serializer
class AdminGallerySerializer(serializers.ModelSerializer):

    class Meta:
        model = Gallery
        fields = [
            'id',
            'title',
            'image',
            'is_active',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]