import unittest
from gfl_plugin_biopython_tools.plugin import BiopythonToolsPlugin


class TestBiopythonToolsPlugin(unittest.TestCase):
    
    def setUp(self):
        self.plugin = BiopythonToolsPlugin()
    
    def test_translate_dna(self):
        # Test with a valid DNA sequence
        params = {'dna_sequence': 'ATGCGATCG'}
        result = self.plugin.translate_dna(params)
        self.assertIn('protein_sequence', result)
        self.assertEqual(result['protein_sequence'], 'MRS')
        
        # Test with missing parameter
        params = {}
        result = self.plugin.translate_dna(params)
        self.assertIn('error', result)
        
    def test_gc_content(self):
        # Test with a valid DNA sequence
        params = {'dna_sequence': 'ATGCGATCG'}
        result = self.plugin.gc_content(params)
        self.assertIn('gc_content', result)
        # 5 G/C out of 9 total = 55.56%
        self.assertAlmostEqual(float(result['gc_content']), 55.56, places=2)
        
        # Test with missing parameter
        params = {}
        result = self.plugin.gc_content(params)
        self.assertIn('error', result)
        
    def test_empty_sequence(self):
        # Test translate_dna with empty sequence
        params = {'dna_sequence': ''}
        result = self.plugin.translate_dna(params)
        self.assertIn('error', result)
        
        # Test gc_content with empty sequence
        params = {'dna_sequence': ''}
        result = self.plugin.gc_content(params)
        self.assertIn('error', result)


if __name__ == '__main__':
    unittest.main()