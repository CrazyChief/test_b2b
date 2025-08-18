from decimal import Decimal
from django.utils.crypto import get_random_string
from django.utils import timezone
from factory.django import DjangoModelFactory
from factory import Faker, SubFactory, LazyAttribute, fuzzy


class WalletFactory(DjangoModelFactory):
    """
    Describes factory for Wallet objects to quickly generate test
    """

    label = Faker("word")
    created = fuzzy.FuzzyDateTime(timezone.now())

    class Meta:
        model = "wallets.Wallet"


class TransactionFactory(DjangoModelFactory):
    """
    Describes factory for Transaction objects to quickly generate test
    """

    wallet = SubFactory(WalletFactory)
    amount = Decimal("1.00")
    created = fuzzy.FuzzyDateTime(timezone.now())
    txid = LazyAttribute(lambda x: get_random_string(66, allowed_chars="abcdef0123456789"))

    class Meta:
        model = "wallets.Transaction"
