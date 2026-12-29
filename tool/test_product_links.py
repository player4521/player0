"""Regional store links only appear in the languages that can buy there."""
import json
import unittest
from pathlib import Path

import presentation

PRODUCT = json.loads((Path(__file__).resolve().parent.parent / 'content/products/keycerto.json').read_text(encoding='utf-8'))


class ProductLinks(unittest.TestCase):
    def test_a_link_without_languages_is_offered_everywhere(self):
        product = {'links': [{'url': 'a'}, {'url': 'b', 'languages': ['ko']}]}
        self.assertEqual([l['url'] for l in presentation.product_links(product, 'en')], ['a'])
        self.assertEqual([l['url'] for l in presentation.product_links(product, 'ko')], ['a', 'b'])

    def test_store_buttons_are_not_repeated_as_other_links(self):
        for lang in ('en', 'ko'):
            others = presentation.other_links(PRODUCT, lang)
            self.assertFalse(any(link.get('primary') or link.get('buy') for link in others))

    def test_stove_is_korean_only(self):
        for lang, expected in {'en': 0, 'ko': 1, 'ja': 0, 'zh-TW': 0}.items():
            stove = [l for l in presentation.product_links(PRODUCT, lang) if l['platform'] == 'stove']
            self.assertEqual(len(stove), expected, lang)


if __name__ == '__main__':
    unittest.main()
