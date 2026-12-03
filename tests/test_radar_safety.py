import ast
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = (
    ROOT / "scripts" / "refresh_business_radar.py",
    ROOT / "scripts" / "build_editorial_dashboard.py",
)

class RadarSafetyTests(unittest.TestCase):
    def test_scripts_are_valid_python(self):
        for path in SCRIPTS:
            with self.subTest(script=path.name):
                ast.parse(path.read_text(encoding="utf-8"), filename=str(path))

    def test_scripts_use_one_consistent_data_directory(self):
        for path in SCRIPTS:
            with self.subTest(script=path.name):
                source = path.read_text(encoding="utf-8")
                self.assertNotIn("DATA/ZONA OESTE", source)
                self.assertNotIn('"ZONA OESTE"', source)

    def test_catalogue_gate_remains_in_place(self):
        for path in SCRIPTS:
            with self.subTest(script=path.name):
                source = path.read_text(encoding="utf-8")
                self.assertIn("catalogo_validado.json", source)

    def test_regional_radar_is_not_activated_without_validated_catalogue(self):
        catalogue = ROOT / "DATA" / "ZONA_OESTE" / "catalogo_validado.json"
        self.assertFalse(
            catalogue.exists(),
            "A catalogue must be reviewed and approved before enabling regional collection.",
        )

if __name__ == "__main__":
    unittest.main()
