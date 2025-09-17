from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Extends the default Django user. We can add profile fields here later.
    """
    avatar_url = models.URLField(max_length=2048, null=True, blank=True)

    def __str__(self):
        return self.username


# For future social login (Google, GitHub, etc.)
class SocialAccount(models.Model):
    """
    Links a User to a social media account for authentication.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="social_accounts")
    provider = models.CharField(max_length=50)  # e.g., 'google', 'github'
    provider_user_id = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('provider', 'provider_user_id')

    def __str__(self):
        return f'{self.user.username} - {self.provider}'


class Folder(models.Model):
    """
    A folder to organize voice notes.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="folders")
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'name')

    def __str__(self):
        return self.name


class Tag(models.Model):
    """
    A tag for labeling and searching voice notes.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="tags")
    name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'name')

    def __str__(self):
        return self.name


class VoiceNote(models.Model):
    """
    Represents an uploaded voice note and its initial transcript.
    """
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('transcribing', 'Transcribing'),
        ('completed', 'Completed'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="voice_notes")
    folder = models.ForeignKey(Folder, on_delete=models.SET_NULL, null=True, blank=True, related_name="voice_notes")
    tags = models.ManyToManyField(Tag, blank=True, related_name="voice_notes")
    audio_file_url = models.URLField(max_length=2048)
    original_transcript = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'Voice Note {self.id} by {self.user.username}'


class TransformationPreset(models.Model):
    """
    A user-saved preset for LLM transformation settings.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="presets")
    preset_name = models.CharField(max_length=100)
    tone = models.CharField(max_length=50, blank=True, null=True)
    length_modifier = models.CharField(max_length=50, blank=True, null=True)
    rewrite_level = models.IntegerField(default=3)
    protected_words = models.JSONField(default=list, blank=True)
    is_default = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'preset_name')

    def __str__(self):
        return self.preset_name


class TransformedNote(models.Model):
    """
    The output of an LLM transformation for a given voice note.
    """
    voice_note = models.ForeignKey(VoiceNote, on_delete=models.CASCADE, related_name="transformed_notes")
    transformed_content = models.TextField()
    tone = models.CharField(max_length=50, blank=True, null=True)
    length_modifier = models.CharField(max_length=50, blank=True, null=True)
    rewrite_level = models.IntegerField(default=3)
    protected_words = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Transformation for Note {self.voice_note.id}'
