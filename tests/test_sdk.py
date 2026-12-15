import json
import subprocess
import sys
import unittest

from dwd_visualizer import generate_prompt, generate_multiple_prompts, ANIMALS


class PythonStudioTests(unittest.TestCase):
    def cli(self, *args):
        return subprocess.check_output([sys.executable, "-m", "dwd_visualizer.cli", *args], text=True)

    def test_labels_and_random_overrides(self):
        result = json.loads(self.cli("--random", "--sex", "Female", "--body-style", "Slim",
                                    "--hairstyle", "Long braids", "--skin-tone", "Deep bronze",
                                    "--location", "Moonlit square", "--json"))
        output = result["prompts"][0].lower()
        for expected in ["slim female", "long braids", "deep bronze", "moonlit square"]:
            self.assertIn(expected, output)

    def test_named_selections(self):
        for name in ANIMALS:
            with self.subTest(name=name):
                self.assertIn(name.lower(), generate_prompt(animal=name.lower()).lower())

    def test_numbered_anchors(self):
        for i, text in enumerate(generate_multiple_prompts(3, image_id="cover"), 1):
            self.assertTrue(text.startswith(f"[CINEMATIC_cover_{i}]"))

    def test_presets_and_modes(self):
        for mode in ("cinematic", "vogue", "candid", "abstract", "gritty"):
            self.assertTrue(generate_prompt(mode))
        for name in ("cinematic_grizzly", "vogue_tiger", "candid_corso", "abstract_raven"):
            self.assertEqual(json.loads(self.cli("--preset", name, "--json"))["mode"], name.split("_")[0])

    def test_bad_inputs(self):
        for options in (dict(animal="unknown"), dict(mode="typo"), dict(character={"sex": "unknown"}),
                        dict(preset="missing"), dict(vehicle_category="missing")):
            with self.assertRaises(ValueError):
                generate_prompt(**options)
        with self.assertRaises(ValueError):
            generate_multiple_prompts(0)

    def test_inventory(self):
        for section in ("modes", "assets", "presets"):
            self.assertTrue(self.cli("--list-" + section).strip())
