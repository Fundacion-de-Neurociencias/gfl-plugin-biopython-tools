from Bio.Seq import Seq


class BiopythonToolsPlugin:
    """
    A GFL plugin wrapper for key Biopython functionalities.
    Implements translate_dna and gc_content methods.
    """
    
    def __init__(self):
        self.name = "biopython-tools"
        self.description = "A GFL plugin wrapper for Biopython functionalities"
        self.version = "0.1.0"
    
    def translate_dna(self, params):
        """
        Translate DNA sequence to protein sequence.
        
        Args:
            params (dict): Dictionary containing 'dna_sequence' key with DNA sequence string
            
        Returns:
            dict: Dictionary containing 'protein_sequence' key with translated protein sequence
        """
        dna_sequence = params.get('dna_sequence', '')
        if not dna_sequence:
            return {'error': 'dna_sequence parameter is required'}
        
        try:
            dna_seq = Seq(dna_sequence)
            protein_seq = dna_seq.translate()
            return {'protein_sequence': str(protein_seq)}
        except Exception as e:
            return {'error': f'Error translating DNA: {str(e)}'}
    
    def gc_content(self, params):
        """
        Calculate GC content of DNA sequence.
        
        Args:
            params (dict): Dictionary containing 'dna_sequence' key with DNA sequence string
            
        Returns:
            dict: Dictionary containing 'gc_content' key with GC content percentage
        """
        dna_sequence = params.get('dna_sequence', '')
        if not dna_sequence:
            return {'error': 'dna_sequence parameter is required'}
        
        try:
            dna_seq = Seq(dna_sequence)
            gc_count = dna_seq.count('G') + dna_seq.count('C')
            gc_content = (gc_count / len(dna_seq)) * 100 if len(dna_seq) > 0 else 0
            return {'gc_content': gc_content}
        except Exception as e:
            return {'error': f'Error calculating GC content: {str(e)}'}