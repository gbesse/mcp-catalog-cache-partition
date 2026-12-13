import unittest
from mcp_catalog_cache_partition import run
fixture = {'observations': [{'key': 'v2-en', 'observation': 'worker-a', 'tools': [{'name': 'lookup'}]}, {'key': 'v2-en', 'observation': 'worker-b', 'tools': [{'name': 'quote'}]}]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'keys_checked': 1, 'divergent_keys': [{'key': 'v2-en', 'observations': ['worker-a', 'worker-b']}]})
    
    def test_separate_keys_and_ignore_list_order(self):
        rows = [
            {"key":"en","observation":"a","tools":[{"name":"x"},{"name":"y"}]},
            {"key":"en","observation":"b","tools":[{"name":"y"},{"name":"x"}]},
            {"key":"fr","observation":"c","tools":[]},
        ]
        self.assertEqual(run({"observations":rows}), {"keys_checked":2,"divergent_keys":[]})
