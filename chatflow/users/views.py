from rest_framework.views import APIView
from rest_framework.response import Response
from django.utils import timezone
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from rest_framework.generics import ListAPIView
from .serializers import RegisterSerializer, ProfileSerializer, UserSearchSerializer


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer


class ProfileView(generics.RetrieveUpdateAPIView):

    serializer_class = ProfileSerializer

    permission_classes = [
        IsAuthenticated
    ]

    def get_object(self):
        return self.request.user

class UserSearchView(ListAPIView):

    serializer_class = UserSearchSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        query = self.request.GET.get('q','')

        return User.objects.filter(
            username__icontains=query
        )

class OnlineView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        profile = request.user.profile

        profile.is_online = True
        profile.save()

        return Response({
            "status": "online"
        })


class OfflineView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        profile = request.user.profile

        profile.is_online = False
        profile.last_seen = timezone.now()

        profile.save()

        return Response({
            "status": "offline"
        })
