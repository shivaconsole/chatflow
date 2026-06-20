from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Profile

class RegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password'
        ]

        extra_kwargs = {
           'password': {
                'write_only': True
            }
        }

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        return user

class ProfileSerializer(serializers.ModelSerializer):

    bio = serializers.CharField(
        source='profile.bio',
        required=False
    )

    is_online = serializers.BooleanField(
        source='profile.is_online',
        read_only=True
    )

    last_seen = serializers.DateTimeField(
        source='profile.last_seen',
        read_only=True
    )

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'bio',
            'is_online',
            'last_seen'
        ]


    def update(self, instance, validated_data):

        profile_data = validated_data.get('profile', {})

        instance.profile.bio = profile_data.get(
        'bio',
        instance.profile.bio
    )

        instance.profile.save()

        return instance

class UserSearchSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            'id',
            'username'
        ]
