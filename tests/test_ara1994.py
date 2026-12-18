import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from sous_vide_notebook.core import plan, DEMO, pasteurize_hold_min
from sous_vide_notebook.grafico import grafico_svg
from sous_vide_notebook.server import make_server
from sous_vide_notebook.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class Core(unittest.TestCase):
    def test_demo(self):
        r = plan(DEMO)
        self.assertEqual(r["heat_to_core_min"], 144)
        self.assertEqual(r["pasteurize_hold_min"], 180)
        self.assertEqual(r["total_min"], 324)
        self.assertEqual(r["bath_f"], 133.7)

    def test_thickness_quadratic(self):
        self.assertEqual(plan({**DEMO, "thickness_mm": 20})["heat_to_core_min"], 36)
        self.assertEqual(plan({**DEMO, "thickness_mm": 50})["heat_to_core_min"], 225)

    def test_frozen_slower(self):
        self.assertEqual(plan({**DEMO, "frozen": True})["heat_to_core_min"], 216)

    def test_hold_bands(self):
        self.assertIsNone(pasteurize_hold_min(50))
        self.assertEqual(pasteurize_hold_min(56.5), 180)
        self.assertEqual(pasteurize_hold_min(62), 45)
        self.assertEqual(pasteurize_hold_min(70), 10)

    def test_danger_bath(self):
        r = plan({**DEMO, "bath_c": 50})
        self.assertEqual(r["pasteurize_hold_min"], "not pasteurizing")
        self.assertTrue(any("DANGER" in w for w in r["warnings"]))

    def test_chicken_low_bath_warns(self):
        r = plan({"protein": "chicken", "thickness_mm": 30, "bath_c": 58, "frozen": False})
        self.assertTrue(any("Poultry" in w for w in r["warnings"]))

    def test_long_total_warns(self):
        self.assertTrue(any("4 hours" in w for w in plan(DEMO)["warnings"]))

    def test_validation(self):
        for bad in ({**DEMO, "protein": "tofu"}, {**DEMO, "thickness_mm": 1},
                    {**DEMO, "bath_c": 200}, {}):
            with self.assertRaises(ValueError):
                plan(bad)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("40 mm", grafico_svg())


class Trilingual(unittest.TestCase):
    def test_i18n_keys_equal(self):
        m = re.search(r"const I18N = (\{.*\});", PAGE)
        i18n = json.loads(m.group(1))
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        self.assertEqual(set(i18n["en"]), set(i18n["pt"]))
        self.assertEqual(set(i18n["en"]), set(i18n["es"]))

    def test_selector_and_storage(self):
        for token in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                      "localStorage", "ara1994-lang"):
            self.assertIn(token, PAGE)

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)


class Server(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = make_server(0)
        cls.port = cls.httpd.server_address[1]
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()

    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as r:
            return json.loads(r.read())

    def test_health(self):
        self.assertEqual(self.get("/api/health"),
                         {"ok": True, "agente": "ara1994", "porta": self.port})

    def test_demo_endpoint(self):
        self.assertEqual(self.get("/api/demo")["protein"], "beef")

    def test_post_bath(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/bath",
            data=json.dumps(DEMO).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            self.assertEqual(json.loads(r.read())["total_min"], 324)


if __name__ == "__main__":
    unittest.main()
