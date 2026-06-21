from django.shortcuts import render

# Create your views here.
from django.contrib.auth.models import User

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Conversation,Message
from .serializers import ConversationSerializer, MessageSerializer


class CreateConversationView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        participant_id = request.data.get("participant_id")

        try:
            participant = User.objects.get(id=participant_id)

        except User.DoesNotExist:
            return Response(
                {"error": "User not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        conversation = Conversation.objects.create()

        conversation.participants.add(
            request.user,
            participant
        )

        serializer = ConversationSerializer(conversation, context = {"request":request})

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

class SendMessageView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = MessageSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(sender=request.user)

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
)




class ConversationMessagesView(APIView):
    permission_class = [IsAuthenticated]


    def get(self, request, conversation_id):

        conversation = Conversation.objects.get(
        id=conversation_id
    )

        if request.user not in conversation.participants.all():

            return Response(
            {"error": "Access denied"},
            status=status.HTTP_403_FORBIDDEN
        )

        messages = Message.objects.filter(
        conversation_id=conversation_id
    ).order_by('created_at')

        serializer = MessageSerializer(
        messages,
        many=True
    )

        return Response(serializer.data)



class ConversationListView(APIView):

    permission_classes = [IsAuthenticated]
    def get(self, request):

        conversations = Conversation.objects.filter(
            participants=request.user
        ).order_by('-created_at')

        serializer = ConversationSerializer(
            conversations,
            many=True, context= {"request": request}
        )

        return Response(serializer.data)


class MarkConversationReadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, conversation_id):

        Message.objects.filter(
            conversation_id=conversation_id,
            is_read=False
        ).exclude(
            sender=request.user
        ).update(
            is_read=True
        )

        return Response({
            "message": "Conversation marked as read"
        })


