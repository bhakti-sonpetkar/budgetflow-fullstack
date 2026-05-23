from django.shortcuts import render

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from django.contrib.auth.models import User

from .models import Transaction

from .serializers import (
    RegisterSerializer,
    TransactionSerializer
)



# REGISTER VIEW
class RegisterView(
    generics.CreateAPIView
):

    queryset = User.objects.all()

    serializer_class = RegisterSerializer


# TRANSACTION LIST + CREATE
class TransactionListCreateView(
    generics.ListCreateAPIView
):

    serializer_class = TransactionSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Transaction.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):

        serializer.save(
            user=self.request.user
        )

