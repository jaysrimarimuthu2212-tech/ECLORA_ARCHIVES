from django.core.management import call_command
from django.test import TestCase

class ApiTests(TestCase):
    def setUp(self):
        call_command("load_history", verbosity=0)

    def test_endpoints(self):
        for url in ("/", "/api/incidents/", "/api/achievements/", "/api/timeline/?year=1957", "/api/search/?q=apollo", "/api/missions/compare/?first=1&second=2"):
            self.assertEqual(self.client.get(url).status_code, 200, url)

    def test_spelling_and_errors(self):
        self.assertTrue(self.client.get("/api/search/?q=sputnic").json()["results"])
        self.assertEqual(self.client.get("/api/timeline/?year=abc").status_code, 400)
        self.assertEqual(self.client.get("/api/incidents/999/").status_code, 404)
