import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'scripts'))
from sync_linear import issue_labels, QUERY

class LabelTests(unittest.TestCase):
    def test_optional_and_partial_label_metadata(self):
        self.assertIn('labels(first: 32)', QUERY)
        self.assertEqual(issue_labels(None), ([], False))
        a = {'id': 'fictional-a', 'name': 'Ready for testing'}
        b = {'id': 'fictional-b', 'name': 'Ready for testing'}
        def connection(nodes, more=False):
            return {'nodes': nodes, 'pageInfo': {'hasNextPage': more}}
        self.assertEqual(issue_labels(connection([a, b])), ([a, b], True))
        self.assertEqual(issue_labels(connection([])), ([], True))
        self.assertEqual(issue_labels(connection([a], True)), ([a], False))
        self.assertEqual(issue_labels(connection([a, a, {'id': 'x', 'name': '\n'}])), ([a], False))
