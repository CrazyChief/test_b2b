from django.utils.decorators import method_decorator
from drf_yasg.utils import swagger_auto_schema
from rest_framework import generics
from rest_framework.filters import SearchFilter
from rest_framework.mixins import UpdateModelMixin
from rest_framework.permissions import AllowAny
from rest_framework_json_api import django_filters, filters

from apps.wallets.api.serializers import TransactionSerializer, WalletSerializer
from apps.wallets.api.swagger import error_json_api_schema, transaction_manual_parameters, wallet_manual_parameters
from apps.wallets.models import Transaction, Wallet


@method_decorator(
    name="post",
    decorator=swagger_auto_schema(
        operation_summary="Create a new wallet",
        operation_description="This endpoint allows you to create a new wallet.",
    ),
)
@method_decorator(
    name="get",
    decorator=swagger_auto_schema(
        operation_summary="List all wallets",
        operation_description="This endpoint allows you to retrieve a list of all wallets.",
        manual_parameters=wallet_manual_parameters,
        responses={**error_json_api_schema},
    ),
)
class WalletListCreateAPIView(generics.ListCreateAPIView):
    """
    API endpoint for creation and listing wallets.
    """

    queryset = Wallet.objects.all()
    serializer_class = WalletSerializer
    permission_classes = [AllowAny]
    filter_backends = (
        filters.QueryParameterValidationFilter,
        filters.OrderingFilter,
        django_filters.DjangoFilterBackend,
        SearchFilter,
    )
    filterset_fields = {
        "balance": ("exact", "lt", "gt", "gte", "lte", "in"),
        "created": ("exact", "lt", "gt", "gte", "lte", "in"),
        "label": ("icontains", "iexact", "contains"),
        "modified": ("exact", "lt", "gt", "gte", "lte", "in"),
    }
    search_fields = (
        "label",
        "balance",
    )


@method_decorator(
    name="get",
    decorator=swagger_auto_schema(
        operation_summary="Retrieve an existing wallet",
        operation_description="This endpoint allows you to retrieve an existing wallet by its ID.",
        responses={**error_json_api_schema},
    ),
)
@method_decorator(
    name="patch",
    decorator=swagger_auto_schema(
        operation_summary="Partially update an existing wallet",
        operation_description="This endpoint allows you to partially update an existing wallet.",
        responses={**error_json_api_schema},
    ),
)
class WalletRetrieveUpdateAPIView(UpdateModelMixin, generics.RetrieveAPIView):
    """
    API endpoint to update and retrieve a wallet.
    """

    queryset = Wallet.objects.all()
    serializer_class = WalletSerializer
    permission_classes = [AllowAny]

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)


@method_decorator(
    name="get",
    decorator=swagger_auto_schema(
        operation_summary="List transactions",
        operation_description="This endpoint allows you to list all transactions related to a specific wallet.",
        manual_parameters=transaction_manual_parameters,
        responses={**error_json_api_schema},
    ),
)
@method_decorator(
    name="post",
    decorator=swagger_auto_schema(
        operation_summary="Create a new transaction",
        operation_description="This endpoint allows you to create a new transaction.",
        responses={**error_json_api_schema},
    ),
)
class TransactionListCreateAPIView(generics.ListCreateAPIView):
    """
    API endpoint for creation and listing transactions for a specific wallet.
    """

    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [AllowAny]
    filter_backends = (
        filters.QueryParameterValidationFilter,
        filters.OrderingFilter,
        django_filters.DjangoFilterBackend,
        SearchFilter,
    )
    filterset_fields = {
        "amount": ("exact", "lt", "gt", "gte", "lte", "in"),
        "created": ("exact", "lt", "gt", "gte", "lte", "in"),
        "modified": ("exact", "lt", "gt", "gte", "lte", "in"),
        "txid": ("exact",),
        "wallet": ("exact",),
    }
    search_fields = (
        "txid",
        "amount",
    )


@method_decorator(
    name="patch",
    decorator=swagger_auto_schema(
        operation_summary="Partially update a transaction",
        operation_description="This endpoint allows you to partially update an existing transaction.",
        responses={**error_json_api_schema},
    ),
)
@method_decorator(
    name="get",
    decorator=swagger_auto_schema(
        operation_summary="Retrieve a transaction",
        operation_description="This endpoint allows you to retrieve an existing transaction by its ID.",
        responses={**error_json_api_schema},
    ),
)
class TransactionRetrieveUpdateAPIView(UpdateModelMixin, generics.RetrieveAPIView):
    """
    API endpoint to update and retrieve a transaction.
    """

    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [AllowAny]

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)
