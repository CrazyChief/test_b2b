from decimal import Decimal
from rest_framework import serializers
from rest_framework.test import APITestCase

from apps.wallets.tests.factories import WalletFactory, TransactionFactory
from apps.wallets.api.serializers import WalletSerializer, TransactionSerializer


class WalletSerializerTestCase(APITestCase):
    """
    Test case for WalletSerializer.
    """

    @classmethod
    def setUpTestData(cls):
        cls.wallet = WalletFactory()
        cls.serializer_class = WalletSerializer

    def test__attributes(self):
        """
        Test that the serializer returns the correct attributes.
        """

        expected_attributes = (
            "id",
            "label",
            "balance",
            "created",
            "modified",
        )

        keys = self.serializer_class(self.wallet).data.keys()

        for i in expected_attributes:
            with self.subTest(i=i):
                self.assertIn(i, keys)

    def test__empty_data(self):
        expected_errors = {
            "label": ["This field is required."],
        }

        serializer = self.serializer_class(data={})

        self.assertFalse(serializer.is_valid())
        self.assertDictEqual(expected_errors, serializer.errors)

    def test__save(self):
        data = {
            "label": "Test Wallet",
        }

        serializer = self.serializer_class(data=data)
        self.assertTrue(serializer.is_valid())
        wallet = serializer.save()

        self.assertEqual(wallet.label, data["label"])
        self.assertEqual(wallet.balance, Decimal("0.00"))


class TransactionSerializerTestCase(APITestCase):
    """
    Test case for TransactionSerializer.
    """

    @classmethod
    def setUpTestData(cls):
        cls.wallet = WalletFactory()
        cls.transaction = TransactionFactory(wallet=cls.wallet)
        cls.serializer_class = TransactionSerializer

    def test__attributes(self):
        """
        Test that the serializer returns the correct attributes.
        """

        expected_attributes = (
            "id",
            "wallet",
            "txid",
            "amount",
            "created",
            "modified",
        )

        keys = self.serializer_class(self.transaction).data.keys()

        for i in expected_attributes:
            with self.subTest(i=i):
                self.assertIn(i, keys)

    def test__empty_data(self):
        expected_errors = {
            "wallet": ["This field is required."],
            "txid": ["This field is required."],
            "amount": ["This field is required."],
        }

        serializer = self.serializer_class(data={})

        self.assertFalse(serializer.is_valid())
        self.assertDictEqual(expected_errors, serializer.errors)

    def test__save(self):
        data = {
            "wallet": {"id": str(self.wallet.id), "type": "Wallet"},
            "txid": "1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdefas",
            "amount": "100.00",
        }

        serializer = self.serializer_class(data=data)
        self.assertTrue(serializer.is_valid())
        transaction = serializer.save()

        self.assertEqual(transaction.wallet, self.wallet)
        self.assertEqual(transaction.txid, data["txid"])
        self.assertEqual(transaction.amount, Decimal(data["amount"]))

        # Verify balance update
        self.wallet.refresh_from_db()
        self.assertEqual(self.wallet.balance, Decimal(data["amount"]))

    def test_txid_length_validation(self):
        """Test txid must be exactly 66 characters"""
        data = {"wallet": {"id": str(self.wallet.id), "type": "Wallet"}, "txid": "short_id", "amount": "100.00"}
        serializer = self.serializer_class(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertEqual(serializer.errors["txid"][0], "Invalid transaction ID.")

    def test_txid_uniqueness_validation(self):
        """Test txid must be unique"""
        txid = "1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdefas"
        TransactionFactory(txid=txid, wallet=self.wallet)

        data = {"wallet": {"id": str(self.wallet.id), "type": "Wallet"}, "txid": txid, "amount": "200.00"}
        serializer = self.serializer_class(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertEqual(serializer.errors["txid"][0], "Transaction ID must be unique.")

    def test_insufficient_balance_on_create(self):
        """Test transaction can't make wallet balance negative"""
        data = {
            "wallet": {"id": str(self.wallet.id), "type": "Wallet"},
            "txid": "2234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdefas",
            "amount": "-100.00",
        }
        serializer = self.serializer_class(data=data)
        with self.assertRaises(serializers.ValidationError) as context:
            serializer.is_valid(raise_exception=True)
            serializer.save()

        self.assertEqual(str(context.exception.detail[0]), "Insufficient balance in the wallet.")

    def test_update_increases_balance(self):
        """Test updating transaction increases wallet balance correctly"""
        # Create initial transaction via serializer to update wallet balance
        create_data = {
            "wallet": {"id": str(self.wallet.id), "type": "Wallet"},
            "txid": "2234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdefqq",
            "amount": "50.00",
        }
        create_serializer = self.serializer_class(data=create_data)
        self.assertTrue(create_serializer.is_valid())
        transaction = create_serializer.save()

        # Store original balance after initial transaction
        self.wallet.refresh_from_db()
        original_balance = self.wallet.balance

        # Update the transaction amount
        update_data = {"amount": "100.00"}
        update_serializer = self.serializer_class(instance=transaction, data=update_data, partial=True)
        self.assertTrue(update_serializer.is_valid())
        update_serializer.save()

        # Verify balance increased by 50 (100 - 50)
        self.wallet.refresh_from_db()
        self.assertEqual(self.wallet.balance, original_balance + Decimal("50.00"))

    def test_update_decreases_balance(self):
        """Test updating transaction decreases wallet balance correctly"""
        # Create initial transaction via serializer to update wallet balance
        create_data = {
            "wallet": {"id": str(self.wallet.id), "type": "Wallet"},
            "txid": "2234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdefqq",
            "amount": "100.00",
        }
        create_serializer = self.serializer_class(data=create_data)
        self.assertTrue(create_serializer.is_valid())
        transaction = create_serializer.save()

        # Store original balance after initial transaction
        self.wallet.refresh_from_db()
        original_balance = self.wallet.balance

        # Update the transaction amount
        update_data = {"amount": "50.00"}
        update_serializer = self.serializer_class(instance=transaction, data=update_data, partial=True)
        self.assertTrue(update_serializer.is_valid())
        update_serializer.save()

        # Verify balance decreased by 50 (50 - 100)
        self.wallet.refresh_from_db()
        self.assertEqual(self.wallet.balance, original_balance - Decimal("50.00"))

    def test_update_insufficient_balance(self):
        """Test update can't make wallet balance negative"""
        # Create initial transaction via serializer to update wallet balance
        create_data = {
            "wallet": {"id": str(self.wallet.id), "type": "Wallet"},
            "txid": "2234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdefqq",
            "amount": "50.00",
        }
        create_serializer = self.serializer_class(data=create_data)
        self.assertTrue(create_serializer.is_valid())
        transaction = create_serializer.save()

        # Update the transaction to a value that would make balance negative
        update_data = {"amount": "-100.00"}
        update_serializer = self.serializer_class(instance=transaction, data=update_data, partial=True)

        with self.assertRaises(serializers.ValidationError) as context:
            update_serializer.is_valid(raise_exception=True)
            update_serializer.save()

        # Verify proper error is raised
        self.assertEqual(str(context.exception.detail[0]), "Insufficient balance in the wallet.")

        # Verify balance remains unchanged
        self.wallet.refresh_from_db()
        self.assertEqual(self.wallet.balance, Decimal("50.00"))

    def test_wallet_read_only_on_update(self):
        """Test wallet field is read-only during updates"""
        new_wallet = WalletFactory()
        transaction = TransactionFactory(wallet=self.wallet)

        data = {"wallet": {"id": str(new_wallet.id), "type": "Wallet"}}
        serializer = self.serializer_class(instance=transaction, data=data, partial=True)
        self.assertTrue(serializer.is_valid())
        serializer.save()

        # Wallet should not change
        transaction.refresh_from_db()
        self.assertEqual(transaction.wallet, self.wallet)

    def test_negative_transaction_updates_balance(self):
        """Test negative transactions properly reduce wallet balance"""
        self.wallet.balance = Decimal("100.00")
        self.wallet.save()

        data = {
            "wallet": {"id": str(self.wallet.id), "type": "Wallet"},
            "txid": "3234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdefas",
            "amount": "-50.00",
        }
        serializer = self.serializer_class(data=data)
        self.assertTrue(serializer.is_valid())
        transaction = serializer.save()

        # Verify balance decreased by 50
        self.wallet.refresh_from_db()
        self.assertEqual(self.wallet.balance, Decimal("50.00"))
