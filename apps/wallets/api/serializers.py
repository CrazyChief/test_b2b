from decimal import Decimal
from rest_framework_json_api.relations import ResourceRelatedField
from rest_framework import serializers

from apps.wallets.models import Wallet, Transaction



class WalletSerializer(serializers.ModelSerializer):
    """
    Describes a Wallet serializer.
    """

    class Meta:
        model = Wallet
        fields = "__all__"
        read_only_fields = (
            "id",
            "balance",
            "created",
            "modified"
        )


def validate_txid_len(value):
    """
    Custom validator for txid to ensure it is a valid transaction ID.
    """

    if not value or len(value) != 66:  # Example length for a typical transaction ID
        raise serializers.ValidationError("Invalid transaction ID.")
    return value


def validate_txid_unique(value):
    """
    Custom validator to ensure txid is unique.
    """

    if Transaction.objects.filter(txid=value).exists():
        raise serializers.ValidationError("Transaction ID must be unique.")
    return value


class TransactionSerializer(serializers.ModelSerializer):
    """
    Describes a Transaction serializer.
    """

    wallet = ResourceRelatedField(queryset=Wallet.objects)

    class Meta:
        model = Transaction
        fields = "__all__"
        read_only_fields = (
            "id",
            "created",
            "modified"
        )
        extra_kwargs = {
            "txid": {
                "validators": [
                    validate_txid_len,
                    validate_txid_unique
                ]
            }
        }

    def validate_balance(self, wallet: Wallet, amount: Decimal):
        """
        Validate that the transaction amount does not move the wallet balance to less than zero.
        """

        if wallet.balance + amount < 0:
            raise serializers.ValidationError("Insufficient balance in the wallet.")

        return amount

    def create(self, validated_data):
        """
        Create a new transaction and update the wallet balance.
        """

        self.validate_balance(
            wallet=validated_data.get("wallet"),
            amount=validated_data.get("amount")
        )

        instance = super().create(validated_data)
        self.update_balance(instance, validated_data.get("amount"))
        return instance

    def update(self, instance, validated_data):
        """
        Update an existing transaction and update the wallet balance.
        """

        is_amount_changed = "amount" in validated_data and instance.amount != validated_data.get("amount")
        amount_difference = Decimal("0.00")

        # Need to update the wallet balance only if the amount is changed
        if is_amount_changed:
            # Need to account difference in the amount
            amount_difference = validated_data.get("amount", instance.amount) - instance.amount
            self.validate_balance(
                wallet=instance.wallet,
                amount=amount_difference
            )

        instance = super().update(instance, validated_data)

        # Update the wallet balance after updating the transaction
        # This is necessary to ensure the balance reflects the new transaction amount
        if is_amount_changed:
            self.update_balance(instance, amount_difference)

        return instance

    def update_balance(self, instance: Transaction, value: Decimal):
        """
        Update the wallet balance after updating a transaction.
        """
        wallet = instance.wallet


        wallet.balance += value
        wallet.save()


