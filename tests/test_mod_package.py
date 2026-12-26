from pathlib import Path
import struct
import subprocess
import sys
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]


class NucleardustryPackageTests(unittest.TestCase):
    def test_metadata_declares_the_javascript_mod(self):
        metadata = (ROOT / "mod.hjson").read_text(encoding="utf-8")
        self.assertIn("name: nuclear-factory", metadata)
        self.assertIn("displayName: Nucleardustry", metadata)
        self.assertIn("minGameVersion: 160.7", metadata)
        self.assertNotIn("java: true", metadata)

    def test_script_registers_the_complete_fictional_energy_chain(self):
        script_path = ROOT / "scripts/main.js"
        self.assertTrue(script_path.is_file(), "scripts/main.js is missing")
        script = script_path.read_text(encoding="utf-8")
        required = (
            'Item("nucleario")',
            'Item("celula-nucleario")',
            'extend(OreBlock, "ore-nucleario"',
            'extend(GenericCrafter, "nucleario-refinery"',
            'extend(ConsumeGenerator, "nucleario-reactor"',
            "refinery.consumeItems(",
            "reactor.consumeItem(celulaNucleario)",
        )
        for token in required:
            with self.subTest(token=token):
                self.assertIn(token, script)

    def test_all_required_sprites_are_valid_rgba_pngs_at_mindustry_sizes(self):
        dimensions = {
            "sprites/items/nucleario.png": (32, 32),
            "sprites/items/celula-nucleario.png": (32, 32),
            "sprites/blocks/ore-nucleario1.png": (32, 32),
            "sprites/blocks/ore-nucleario2.png": (32, 32),
            "sprites/blocks/ore-nucleario3.png": (32, 32),
            "sprites/blocks/nucleario-refinery.png": (64, 64),
            "sprites/blocks/nucleario-reactor.png": (96, 96),
        }
        for relative_path, expected_size in dimensions.items():
            with self.subTest(path=relative_path):
                sprite_path = ROOT / relative_path
                self.assertTrue(sprite_path.is_file(), f"missing sprite: {relative_path}")
                if not sprite_path.is_file():
                    continue
                data = sprite_path.read_bytes()
                self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
                length = struct.unpack(">I", data[8:12])[0]
                self.assertEqual(data[12:16], b"IHDR")
                self.assertEqual(length, 13)
                width, height, bit_depth, color_type, compression, filtering, interlace = struct.unpack(">2I5B", data[16:29])
                self.assertEqual((width, height), expected_size)
                self.assertEqual(bit_depth, 8)
                self.assertEqual(color_type, 6, "Mindustry sprites must use 32-bit RGBA")
                self.assertEqual((compression, filtering, interlace), (0, 0, 0))

    def test_bundle_contains_portuguese_names_and_descriptions(self):
        bundle_path = ROOT / "bundles/bundle.properties"
        self.assertTrue(bundle_path.is_file(), "bundles/bundle.properties is missing")
        if not bundle_path.is_file():
            return
        bundle = bundle_path.read_text(encoding="utf-8")
        for key in (
            "item.nuclear-factory-nucleario.name",
            "item.nuclear-factory-celula-nucleario.name",
            "block.nuclear-factory-ore-nucleario.name",
            "block.nuclear-factory-nucleario-refinery.name",
            "block.nuclear-factory-nucleario-reactor.name",
        ):
            with self.subTest(key=key):
                self.assertIn(key, bundle)

    def test_package_has_mod_hjson_at_archive_root(self):
        package_script = ROOT / "tools/package_mod.py"
        self.assertTrue(package_script.is_file(), "tools/package_mod.py is missing")
        if not package_script.is_file():
            return
        subprocess.run([sys.executable, str(package_script)], cwd=ROOT, check=True)
        package = ROOT / "dist/Nucleardustry.zip"
        self.assertTrue(package.is_file())
        with zipfile.ZipFile(package) as archive:
            names = set(archive.namelist())
        self.assertIn("mod.hjson", names)
        self.assertIn("scripts/main.js", names)
        self.assertIn("sprites/items/nucleario.png", names)
        self.assertFalse(any(name.startswith("nuclear-factory/") for name in names))


if __name__ == "__main__":
    unittest.main()
