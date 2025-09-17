from rest_framework import serializers
from .models import (
    User, SocialAccount, Folder, Tag, VoiceNote,
    TransformationPreset, TransformedNote
)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'avatar_url']


class SocialAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialAccount
        fields = '__all__'
        read_only_fields = ('user',)


class FolderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Folder
        fields = '__all__'
        read_only_fields = ('user',)


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = '__all__'
        read_only_fields = ('user',)


class VoiceNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = VoiceNote
        fields = '__all__'
        read_only_fields = ('user',)


class TransformationPresetSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransformationPreset
        fields = '__all__'
        read_only_fields = ('user',)


class TransformedNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransformedNote
        fields = '__all__'
