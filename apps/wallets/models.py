from decimal import Decimal
from django.db import models
from django.utils.translation import gettext_lazy as _
from model_utils.models import TimeStampedModel, UUIDModel


class Wallet(UUIDModel, TimeStampedModel):
    """
    Describes a Wallet model.
    Holds balance as a SUM of all transactions associated with it.
    Balance should never be negative.
    """

    label = models.CharField(max_length=100, unique=True, verbose_name=_("label"))
    balance = models.DecimalField(max_digits=30, decimal_places=18, default=Decimal("0.00"), verbose_name=_("balance"))

    class Meta:
        verbose_name = _("Wallet")
        verbose_name_plural = _("Wallets")



class Transaction(UUIDModel, TimeStampedModel):
    """
    Describes a Transaction model.
    """

    wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE, related_name="transactions")
    # Assume txid is a unique which represents the transaction hash in blockchain
    txid = models.CharField(max_length=66, unique=True)
    amount = models.DecimalField(max_digits=30, decimal_places=18)

    class Meta:
        verbose_name = _("Transaction")
        verbose_name_plural = _("Transactions")
