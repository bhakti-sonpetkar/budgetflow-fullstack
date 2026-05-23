from django.urls import path

from .views import (
    RegisterView,
    TransactionListCreateView
)

urlpatterns = [

    path(
        'register/',
        RegisterView.as_view()
    ),

    path(
        'transactions/',
        TransactionListCreateView.as_view()
    ),
]