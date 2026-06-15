from rest_framework import serializers
from .models import Conversation,Message


class ConversationSerializer(serializers.ModelSerializer):


    last_message = serializers.SerializerMethodField()
    last_message_time = serializers.SerializerMethodField()
    class Meta:
        model = Conversation
        fields = ['id',
 'participants', 'created_at','last_message','last_message_time']
    def get_last_message(self, obj):
        last_message = obj.messages.order_by(
'-created_at').first()
        if last_message:
            return last_message.content
        return None
 
    def get_last_message_time(self, obj):
        last_message =obj.messages.order_by('-created_at').first()
        if last_message:
           return last_message.created_at

        return None


class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ['id', 'conversation', 'sender', 'content', 'created_at']
        read_only_fields = ['sender', 'created_at']
