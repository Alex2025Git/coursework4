from django.urls import path

from mailing_service.views import (AttemptListView, ClientCreateView,
                                   ClientDeleteView, ClientListView,
                                   ClientUpdateView, MailingCreateView,
                                   MailingDeleteView, MailingDetailView,
                                   MailingListView, MailingUpdateView,
                                   MessageCreateView, MessageDeleteView,
                                   MessageListView, MessageUpdateView,
                                   StatisticsView, index, mailing_send)

app_name = "mailing_service"

urlpatterns = [
    # Mailing URLs
    path("", index, name="index"),
    # path("", index),
    path("mailing/", MailingListView.as_view(), name="mailing_list"),
    path("<int:pk>/", MailingDetailView.as_view(), name="mailing_detail"),
    path("create/", MailingCreateView.as_view(), name="mailing_create"),
    path("<int:pk>/update/", MailingUpdateView.as_view(), name="mailing_update"),
    path("<int:pk>/delete/", MailingDeleteView.as_view(), name="mailing_delete"),
    path("<int:pk>/send/", mailing_send, name="mailing_send"),
    # Client URLs
    path("clients/", ClientListView.as_view(), name="client_list"),
    path("clients/create/", ClientCreateView.as_view(), name="client_create"),
    path("clients/<int:pk>/update/", ClientUpdateView.as_view(), name="client_update"),
    path("clients/<int:pk>/delete/", ClientDeleteView.as_view(), name="client_delete"),
    # Message URLs
    path("messages/", MessageListView.as_view(), name="message_list"),
    path("messages/create/", MessageCreateView.as_view(), name="message_create"),
    path(
        "messages/<int:pk>/update/", MessageUpdateView.as_view(), name="message_update"
    ),
    path(
        "messages/<int:pk>/delete/", MessageDeleteView.as_view(), name="message_delete"
    ),
    # Attempt URLs
    path("attempts/", AttemptListView.as_view(), name="attempt_list"),
    # Statistics
    path("statistics/", StatisticsView.as_view(), name="statistics"),
]
