from rest_framework import viewsets, permissions
from .models import (
    User, SocialAccount, Folder, Tag, VoiceNote,
    TransformationPreset, TransformedNote
)
from .serializers import (
    UserSerializer, SocialAccountSerializer, FolderSerializer, TagSerializer,
    VoiceNoteSerializer, TransformationPresetSerializer, TransformedNoteSerializer
)


class UserOwnedViewSet(viewsets.ModelViewSet):
    """A base viewset for models owned by the current authenticated user."""
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """This view should return a list of all objects
        for the currently authenticated user.
        """
        return self.queryset.filter(user=self.request.user)

    def perform_create(self, serializer):
        """Assign the current user to the object on creation."""
        serializer.save(user=self.request.user)


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint that allows users to be viewed."""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAdminUser]  # Only admins can see all users


class SocialAccountViewSet(UserOwnedViewSet):
    queryset = SocialAccount.objects.all()
    serializer_class = SocialAccountSerializer


class FolderViewSet(UserOwnedViewSet):
    queryset = Folder.objects.all()
    serializer_class = FolderSerializer


class TagViewSet(UserOwnedViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer


class VoiceNoteViewSet(UserOwnedViewSet):
    queryset = VoiceNote.objects.all()
    serializer_class = VoiceNoteSerializer


class TransformationPresetViewSet(UserOwnedViewSet):
    queryset = TransformationPreset.objects.all()
    serializer_class = TransformationPresetSerializer


class TransformedNoteViewSet(viewsets.ModelViewSet):
    """This viewset handles transformed notes, scoped to the current user."""
    serializer_class = TransformedNoteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """Transformed notes are filtered based on the owner of the parent voice note."""
        return TransformedNote.objects.filter(voice_note__user=self.request.user)
