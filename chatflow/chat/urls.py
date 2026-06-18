from django.urls import path

from .views import CreateConversationView,SendMessageView ,ConversationMessagesView, ConversationListView, MarkConversationReadView


urlpatterns = [
    path(
        "conversation/create/",
        CreateConversationView.as_view(),
        name="create-conversation"
    ),
    path("message/send", SendMessageView.as_view(), name="send_message"),
    path(
    'conversation/<int:conversation_id>/messages/',
    ConversationMessagesView.as_view(),
    name='conversation_messages'
),
    path(
    'conversations/',
    ConversationListView.as_view(),
    name='conversation_list'
),
    path(
    'conversation/<int:conversation_id>/read/',
    MarkConversationReadView.as_view(),
    name='mark_conversation_read'
),
]
