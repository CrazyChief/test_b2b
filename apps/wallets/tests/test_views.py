import json
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse
from django.utils.crypto import get_random_string
from rest_framework.test import APIClient

from apps.wallets.tests.factories import WalletFactory, TransactionFactory
from apps.wallets.models import Transaction


class BaseTestCase(TestCase):
    """
    Helper base class that sets up JSON:API headers for every request.
    """

    def setUp(self):
        super().setUp()
        self.client = APIClient()
        self.client.credentials(
            HTTP_ACCEPT="application/vnd.api+json",
            HTTP_CONTENT_TYPE="application/vnd.api+json",
        )

    # ------------------------------------------------------------------
    # quick factories
    # ------------------------------------------------------------------
    def create_wallet(self, **kw):
        return WalletFactory(balance=Decimal("0.0"), **kw)

    def create_transaction(self, wallet, **kw):
        return TransactionFactory(wallet=wallet, **kw)

    # ------------------------------------------------------------------
    # payload helpers
    # ------------------------------------------------------------------
    @staticmethod
    def wallet_payload(label="Test-Wallet"):
        return {"data": {"type": "Wallet", "attributes": {"label": label}}}

    @staticmethod
    def transaction_payload(wallet, txid=None, amount="1.0"):
        return {
            "data": {
                "type": "Transaction",
                "attributes": {
                    "txid": txid or get_random_string(66),
                    "amount": str(amount),
                },
                "relationships": {"wallet": {"data": {"type": "Wallet", "id": str(wallet.id)}}},
            }
        }


class TestWalletListCreate(BaseTestCase):
    def test_list_empty(self):
        url = reverse("wallets:wallet-list-create")
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()["data"], [])

    def test_list_with_wallets(self):
        WalletFactory(label="Alpha")
        WalletFactory(label="Beta")
        url = reverse("wallets:wallet-list-create")
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(len(resp.json()["data"]), 2)

    def test_create_wallet(self):
        url = reverse("wallets:wallet-list-create")
        resp = self.client.post(
            url,
            data=json.dumps(self.wallet_payload()),
            content_type="application/vnd.api+json",
        )
        self.assertEqual(resp.status_code, 201)
        data = resp.json()["data"]
        self.assertEqual(data["attributes"]["label"], "Test-Wallet")
        self.assertEqual(Decimal(data["attributes"]["balance"]), Decimal("0.0"))

    def test_duplicate_label_rejected(self):
        WalletFactory(label="Test-Wallet")
        url = reverse("wallets:wallet-list-create")
        resp = self.client.post(
            url,
            data=json.dumps(self.wallet_payload()),
            content_type="application/vnd.api+json",
        )
        self.assertEqual(resp.status_code, 400)
        self.assertIn("label", resp.json()["errors"][0]["source"]["pointer"])


class TestWalletRetrieveUpdate(BaseTestCase):
    def setUp(self):
        super().setUp()
        self.wallet = self.create_wallet()

    def test_retrieve(self):
        url = reverse("wallets:wallet-update", kwargs={"pk": self.wallet.id})
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()["data"]["id"], str(self.wallet.id))

    def test_patch_label(self):
        payload = {
            "data": {
                "type": "Wallet",
                "id": str(self.wallet.id),
                "attributes": {"label": "Renamed"},
            }
        }
        url = reverse("wallets:wallet-update", kwargs={"pk": self.wallet.id})
        resp = self.client.patch(
            url,
            data=json.dumps(payload),
            content_type="application/vnd.api+json",
        )
        self.assertEqual(resp.status_code, 200)
        self.wallet.refresh_from_db()
        self.assertEqual(self.wallet.label, "Renamed")

    def test_balance_is_readonly(self):
        payload = {
            "data": {
                "type": "Wallet",
                "id": str(self.wallet.id),
                "attributes": {"balance": "9999.0"},
            }
        }
        url = reverse("wallets:wallet-update", kwargs={"pk": self.wallet.id})
        resp = self.client.patch(
            url,
            data=json.dumps(payload),
            content_type="application/vnd.api+json",
        )
        self.wallet.refresh_from_db()
        self.assertEqual(self.wallet.balance, Decimal("0.0"))


class TestTransactionListCreate(BaseTestCase):
    def setUp(self):
        super().setUp()
        self.wallet = self.create_wallet()

    def test_list_empty(self):
        url = reverse("wallets:transaction-list-create", kwargs={"wallet_id": self.wallet.id})
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()["data"], [])

    def test_list_with_transactions(self):
        tx = self.create_transaction(self.wallet)
        url = reverse("wallets:transaction-list-create", kwargs={"wallet_id": tx.wallet.id})
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(len(resp.json()["data"]), 1)

    def test_create_transaction_success(self):
        url = reverse("wallets:transaction-list-create", kwargs={"wallet_id": self.wallet.id})
        resp = self.client.post(
            url,
            data=json.dumps(self.transaction_payload(self.wallet)),
            content_type="application/vnd.api+json",
        )
        self.assertEqual(resp.status_code, 201)
        self.wallet.refresh_from_db()
        self.assertEqual(self.wallet.balance, Decimal("1.0"))

    def test_create_transaction_insufficient_balance(self):
        payload = self.transaction_payload(self.wallet, amount="-10.0", txid="b" * 66)
        url = reverse("wallets:transaction-list-create", kwargs={"wallet_id": self.wallet.id})
        resp = self.client.post(
            url,
            data=json.dumps(payload),
            content_type="application/vnd.api+json",
        )
        self.assertEqual(resp.status_code, 400)
        self.assertIn("Insufficient balance", resp.json()["errors"][0]["detail"])

    def test_txid_unique_check(self):
        tx = self.create_transaction(self.wallet)
        payload = self.transaction_payload(self.wallet, txid=tx.txid)
        url = reverse("wallets:transaction-list-create", kwargs={"wallet_id": self.wallet.id})
        resp = self.client.post(
            url,
            data=json.dumps(payload),
            content_type="application/vnd.api+json",
        )
        self.assertEqual(resp.status_code, 400)
        self.assertIn("must be unique", resp.json()["errors"][0]["detail"])

    def test_txid_length_check(self):
        payload = self.transaction_payload(self.wallet, txid="short")
        url = reverse("wallets:transaction-list-create", kwargs={"wallet_id": self.wallet.id})
        resp = self.client.post(
            url,
            data=json.dumps(payload),
            content_type="application/vnd.api+json",
        )
        self.assertEqual(resp.status_code, 400)
        self.assertIn("Invalid transaction ID", resp.json()["errors"][0]["detail"])


class TestTransactionRetrieveUpdate(BaseTestCase):
    def setUp(self):
        super().setUp()
        self.wallet = self.create_wallet()
        self.transaction = self.create_transaction(self.wallet)

    def test_retrieve(self):
        url = reverse(
            "wallets:transaction-update",
            kwargs={"wallet_id": self.transaction.wallet.id, "pk": self.transaction.id},
        )
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()["data"]["id"], str(self.transaction.id))

    def test_patch_amount_success(self):
        old_amount = "2.0"
        url = reverse("wallets:transaction-list-create", kwargs={"wallet_id": self.wallet.id})
        resp = self.client.post(
            url,
            data=json.dumps(self.transaction_payload(self.wallet, amount=old_amount)),
            content_type="application/vnd.api+json",
        )
        transaction_id = resp.json()["data"]["id"]
        wallet_id = resp.json()["data"]["relationships"]["wallet"]["data"]["id"]

        new_amount = "3.0"
        payload = {
            "data": {
                "type": "Transaction",
                "id": str(transaction_id),
                "attributes": {"amount": new_amount},
            }
        }
        url = reverse(
            "wallets:transaction-update",
            kwargs={"wallet_id": wallet_id, "pk": transaction_id},
        )
        resp = self.client.patch(
            url,
            data=json.dumps(payload),
            content_type="application/vnd.api+json",
        )
        transaction = Transaction.objects.get(id=transaction_id)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(transaction.amount, Decimal("3.0"))
        self.assertEqual(transaction.wallet.balance, Decimal("3.0"))

    def test_patch_wallet_is_readonly(self):
        other_wallet = self.create_wallet()
        payload = {
            "data": {
                "type": "Transaction",
                "id": str(self.transaction.id),
                "relationships": {"wallet": {"data": {"type": "Wallet", "id": str(other_wallet.id)}}},
            }
        }
        url = reverse(
            "wallets:transaction-update",
            kwargs={"wallet_id": self.transaction.wallet.id, "pk": self.transaction.id},
        )
        resp = self.client.patch(
            url,
            data=json.dumps(payload),
            content_type="application/vnd.api+json",
        )
        self.assertEqual(resp.status_code, 200)
        self.transaction.refresh_from_db()
        self.assertNotEqual(self.transaction.wallet, other_wallet)

    def test_patch_amount_insufficient_balance(self):
        payload = {
            "data": {
                "type": "Transaction",
                "id": str(self.transaction.id),
                "attributes": {"amount": "-10.0"},
            }
        }
        url = reverse(
            "wallets:transaction-update",
            kwargs={"wallet_id": self.transaction.wallet.id, "pk": self.transaction.id},
        )
        resp = self.client.patch(
            url,
            data=json.dumps(payload),
            content_type="application/vnd.api+json",
        )
        self.assertEqual(resp.status_code, 400)
        self.assertIn("Insufficient balance", resp.json()["errors"][0]["detail"])
