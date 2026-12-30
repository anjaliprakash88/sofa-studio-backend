from rest_framework.generics import (
    ListAPIView,
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
)
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.parsers import MultiPartParser, FormParser

from .models import Gallery
from .serializers import (
    GallerySerializer,
    AdminGallerySerializer,
)


# Public gallery list
class GalleryListView(ListAPIView):
    serializer_class = GallerySerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Gallery.objects.filter(
            is_active=True
        ).order_by('-created_at')


# Admin gallery add & list
class AdminGalleryListCreateView(ListCreateAPIView):
    queryset = Gallery.objects.all().order_by('-created_at')
    serializer_class = AdminGallerySerializer
    permission_classes = [IsAdminUser]
    parser_classes = [MultiPartParser, FormParser]


# Admin gallery detail, update & delete
class AdminGalleryDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Gallery.objects.all()
    serializer_class = AdminGallerySerializer
    permission_classes = [IsAdminUser]
    parser_classes = [MultiPartParser, FormParser]
    lookup_field = 'pk'