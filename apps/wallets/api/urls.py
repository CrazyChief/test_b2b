from django.urls import path

from apps.wallets.api.views import (
    TransactionListCreateAPIView,
    TransactionRetrieveUpdateAPIView,
    WalletListCreateAPIView,
    WalletRetrieveUpdateAPIView,
)


urlpatterns = [
    path(
        "<uuid:wallet_id>/transactions/<uuid:pk>/",
        TransactionRetrieveUpdateAPIView.as_view(),
        name="transaction-update"
    ),
    path(
        "<uuid:wallet_id>/transactions/",
        TransactionListCreateAPIView.as_view(),
        name="transaction-list-create"
    ),
    path(
        "<uuid:pk>/",
        WalletRetrieveUpdateAPIView.as_view(),
        name="wallet-update"
    ),
    path(
        "",
        WalletListCreateAPIView.as_view(),
        name="wallet-list-create"
    ),
]