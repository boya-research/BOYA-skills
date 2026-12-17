import copy
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / 'skills/claim-audit/scripts'
sys.path.insert(0, str(SCRIPTS))
import paragraph_coverage as pc
sys.path.pop(0)


class CoverageTests(unittest.TestCase):
    def setUp(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        self.path = Path(td.name) / 'paper.md'
        self.path.write_text('# Report\n\nOne. Two.\n| Total |\n|---|\n| 2 |\n', encoding='utf-8')
        self.ledger = pc.inventory(self.path)
        self.rows = self.ledger['items']
        self.assertEqual(len(self.rows), 4)

    def test_review_is_distinct_from_support_and_decision(self):
        for row in self.rows:
            row.update(reviewed=True, reason='Label')
        self.rows[1].update(expected=['P0002.a', 'P0002.b'], reason='')
        self.rows[3].update(expected=['P0004.a'], reason='')
        result = pc.check(self.path, self.ledger)
        self.assertEqual(result['coverage'], 'review')
        self.assertEqual(result['expected'], 3)
        self.assertEqual(len(result['author_pending']), 4)
        self.rows[0]['reason'] = ''
        self.assertEqual(pc.check(self.path, self.ledger)['unreviewed'], ['P0001'])

    def test_reject_stale_missing_duplicate_or_foreign_key(self):
        for field, value in [('id', 'P0002'), ('line', 3), ('expected', ['wrong.a']), ('links', ['ghost'])]:
            data = copy.deepcopy(self.ledger)
            data['items'][0][field] = value
            with self.assertRaises(ValueError):
                pc.check(self.path, data)
        self.rows.pop()
        with self.assertRaises(ValueError):
            pc.check(self.path, self.ledger)
        self.path.write_text('changed', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'stale'):
            pc.check(self.path, self.ledger)

    def test_repeated_and_moved_text(self):
        self.path.write_text('intro\nOne. Two.\n# Report\n# Report\n', encoding='utf-8')
        updated = pc.reindex(self.path, self.ledger)
        pc.check(self.path, updated)
        self.assertEqual(updated['items'][1]['id'], 'P0002')
        self.assertIn('P0001', updated['retired'])
        self.assertEqual(updated['items'][2]['candidates'], ['P0001'])
        self.assertFalse(updated['items'][2]['decision'])

    def test_supported_subset_does_not_certify_text(self):
        for row in self.rows:
            row.update(reviewed=True, reason='Heading or label')
        self.rows[1].update(expected=['P0002.a', 'P0002.b'], reason='')
        audit = {'schema_version': 'boya-claim-audit/v1', 'audited_at': '2026-12-14T00:00:00Z',
                 'document': {'path': str(self.path), 'id': 'example', 'sha256': self.ledger['sha256']},
                 'claims': [{'id': 'P0002.a', 'text': 'One.', 'location': 'P0002', 'claim_type': 'number',
                             'sources': [{'id': 's', 'pointer': 'fixture', 'locator': 'p. 1',
                                          'checked_at': '2026-12-14', 'access_level': 'full_text',
                                          'excerpt': 'One.', 'note': ''}], 'verdict': 'supported',
                             'reason': 'fixture', 'repair_action': ''}]}
        result = pc.check(self.path, self.ledger, audit)
        self.assertEqual(result['coverage'], 'review')
        self.assertEqual(result['missing'], ['P0002.b'])
        audit['document']['sha256'] = '0' * 64
        with self.assertRaisesRegex(ValueError, 'stale'):
            pc.check(self.path, self.ledger, audit)

    def test_translation_and_dependency_cycle(self):
        self.rows[0]['links'] = ['P0002']
        self.rows[1]['links'] = ['P0003']
        self.rows[2]['links'] = ['P0001']
        updated = copy.deepcopy(self.ledger)
        updated['items'][1]['translation'] = '新版'
        result = pc.changes(self.ledger, updated)
        self.assertEqual(result['changed'], ['P0002'])
        self.assertEqual(result['related'], ['P0001', 'P0003'])
        self.assertEqual(len(result['recheck']), 3)
