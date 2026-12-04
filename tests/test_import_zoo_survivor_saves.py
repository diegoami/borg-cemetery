import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('survivors', ROOT / 'scripts/import_zoo_survivor_saves.py')
survivors = importlib.util.module_from_spec(spec)
spec.loader.exec_module(survivors)


def cell(profile, cls, level, seed, depth=3):
    return {'profile': profile, 'played_class': cls, 'seed': seed,
            'final': {'level': level, 'max_depth': depth}}


class SurvivorSelectionTest(unittest.TestCase):
    def test_best_level_per_profile_and_class(self):
        rows = [('0', cell('a', 'Mage', 7, 1)), ('1', cell('a', 'Mage', 9, 2)),
                ('1', cell('a', 'Rogue', 5, 3)), ('0', cell('b', 'Mage', 6, 4))]
        picked = {(c['profile'], c['played_class']): c['seed'] for _, c in survivors.choose(rows)}
        self.assertEqual(picked, {('a', 'Mage'): 2, ('a', 'Rogue'): 3, ('b', 'Mage'): 4})

    def test_tie_goes_to_deeper_then_lower_seed(self):
        rows = [('0', cell('a', 'Mage', 9, 5, 2)), ('0', cell('a', 'Mage', 9, 7, 4)),
                ('0', cell('a', 'Mage', 9, 6, 4))]
        self.assertEqual([c['seed'] for _, c in survivors.choose(rows)], [6])

    def test_catalogued_indices_match_angband(self):
        entries = json.loads((ROOT / 'characters/catalog.json').read_text())['entries']
        survivors.index_tables(entries)


if __name__ == '__main__':
    unittest.main()
