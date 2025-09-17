from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create a router and register our viewsets with it.
router = DefaultRouter()
router.register(r'users', views.UserViewSet, basename='user')
router.register(r'social-accounts', views.SocialAccountViewSet, basename='socialaccount')
router.register(r'folders', views.FolderViewSet, basename='folder')
router.register(r'tags', views.TagViewSet, basename='tag')
router.register(r'voice-notes', views.VoiceNoteViewSet, basename='voicenote')
router.register(r'presets', views.TransformationPresetViewSet, basename='preset')
router.register(r'transformed-notes', views.TransformedNoteViewSet, basename='transformednote')

# The API URLs are now determined automatically by the router.
urlpatterns = [
    path('', include(router.urls)),
]
