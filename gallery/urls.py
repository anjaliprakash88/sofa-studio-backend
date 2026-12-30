from django.urls import path

from .views import (
    GalleryListView,
    AdminGalleryListCreateView,
    AdminGalleryDetailView,
)


urlpatterns = [
    # Public gallery
    path(
        '',
        GalleryListView.as_view(),
        name='gallery-list'
    ),

    # Admin gallery add & list
    path(
        'admin/',
        AdminGalleryListCreateView.as_view(),
        name='admin-gallery-list-create'
    ),

    # Admin gallery detail, update & delete
    path(
        'admin/<int:pk>/',
        AdminGalleryDetailView.as_view(),
        name='admin-gallery-detail'
    ),
]