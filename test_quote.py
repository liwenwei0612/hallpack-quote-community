import unittest
from fastapi.testclient import TestClient
from api.app import app

client = TestClient(app)
base = dict(product="Tube", paper="Kraft", finish="Print", zone="A",
            diameter=100, height=100, quantity=125)


class QuoteTests(unittest.TestCase):
    def quote(self, **kwargs):
        return client.post("/api/quote/tube", json={**base, **kwargs})

    def test_home(self):
        self.assertIn("虚拟积分", client.get("/").text)

    def test_full(self):
        row = self.quote().json()[0]
        self.assertEqual((row["full"], row["tail"], row["cbm"]), (1, 0, .125))

    def test_tail(self):
        row = self.quote(quantity=126).json()[0]
        self.assertEqual((row["boxes"], row["tail"], row["tail_height"]), (2, 1, 100))
        self.assertEqual(row["cbm"], .15)

    def test_limits(self):
        for args in (dict(quantity=0), dict(height=501), dict(diameter=-2),
                     dict(zone="unknown"), dict(customer="example")):
            self.assertEqual(self.quote(**args).status_code, 422)

    def test_tiers(self):
        self.assertEqual([r["quantity"] for r in self.quote().json()], [125, 250, 625])
        self.assertEqual(len(self.quote(quantity=100000).json()), 1)

    def test_matrix(self):
        for product in ("Tube", "Sleeve", "Three-piece"):
            for zone in "ABC":
                for n in (1, 125, 126, 5000):
                    row = self.quote(product=product, zone=zone, quantity=n).json()[0]
                    self.assertEqual(row["total"], row["production"] + row["freight"])
                    self.assertEqual(row["full"] * row["capacity"] + row["tail"], n)
