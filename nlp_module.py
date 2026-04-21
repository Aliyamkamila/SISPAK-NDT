import re
import json

class ReportAnalyzer:
    """
    NLP Module untuk analisis laporan inspeksi
    Menggunakan keyword-based matching dan context extraction
    """
    
    def __init__(self, kb_path="knowledge_base.json"):
        """
        Inisialisasi NLP Analyzer
        
        Args:
            kb_path (str): Path ke knowledge base untuk enrichment
        """
        # Keyword dictionary (bilingual: ID + EN)
        self.keywords = {
            "Undercut": [
                "undercut",
                "cerukan",
                "alur",
                "groove"
            ],
            "Porosity": [
                "porosity",
                "porositas",
                "lubang",
                "blow hole",
                "gas pore",
                "rongga"
            ],
            "Slag Inclusion": [
                "slag inclusion",
                "slag",
                "terak",
                "flux terjebak"
            ],
            "Tungsten Inclusion": [
                "tungsten inclusion",
                "tungsten",
                "gtaw",
                "tig"
            ],
            "Incomplete Penetration": [
                "incomplete penetration",
                "penetrasi tidak sempurna",
                "tidak tembus",
                "root tidak tembus"
            ],
            "Incomplete Fusion": [
                "incomplete fusion",
                "lack of fusion",
                "fusion",
                "tidak menyatu",
                "penyambungan tidak sempurna"
            ],
            "Over Spatter": [
                "over spatter",
                "spatter",
                "percikan",
                "excessive spatter"
            ],
            "Hot Crack": [
                "hot crack",
                "retak panas",
                "solidification crack",
                "pemadatan"
            ],
            "Cold Cracking": [
                "cold crack",
                "cold cracking",
                "retak dingin",
                "delayed crack",
                "crack",  # Generic, checked last
                "retak"   # Generic, checked last
            ],
            "Distorsi": [
                "distortion",
                "distorsi",
                "bengkok",
                "perubahan bentuk",
                "warping"
            ]
        }
        
        # Load KB untuk enrichment
        try:
            with open(kb_path, 'r', encoding='utf-8') as f:
                self.knowledge_base = json.load(f)
        except:
            self.knowledge_base = {}
            print("Warning: Knowledge base not loaded for enrichment")
    
    def analyze(self, report_text):
        """
        Analisis laporan inspeksi menggunakan keyword matching
        
        Args:
            report_text (str): Teks laporan inspeksi
        
        Returns:
            list: List of findings
                Format: [{
                    "defect": str,
                    "keyword_found": str,
                    "context": str
                }, ...]
        
        Algorithm:
            1. Preprocessing: lowercase untuk matching
            2. Loop setiap defect type
            3. Loop setiap keyword untuk defect tersebut
            4. Jika keyword found:
               a. Extract context (±50 chars)
               b. Add to findings
               c. Break (avoid duplicate)
            5. Return findings
        """
        # Preprocessing
        report_lower = report_text.lower()
        findings = []
        
        # Keyword matching
        for defect_name, keywords in self.keywords.items():
            for keyword in keywords:
                if keyword in report_lower:
                    # Extract context
                    context = self._extract_context(report_text, keyword)
                    
                    # Add finding
                    findings.append({
                        "defect": defect_name,
                        "keyword_found": keyword,
                        "context": context
                    })
                    
                    # Break untuk avoid duplicate detection
                    break
        
        return findings
    
    def _extract_context(self, text, keyword, window=50):
        """
        Extract context di sekitar keyword
        
        Args:
            text (str): Original text (preserve case)
            keyword (str): Keyword yang ditemukan
            window (int): Jumlah karakter di kiri/kanan keyword
        
        Returns:
            str: Context snippet dengan "..." di awal/akhir
        """
        # Find keyword position (case-insensitive)
        idx = text.lower().find(keyword.lower())
        
        if idx == -1:
            return ""
        
        # Calculate start and end positions
        start = max(0, idx - window)
        end = min(len(text), idx + len(keyword) + window)
        
        # Extract snippet
        snippet = text[start:end]
        
        # Add ellipsis
        if start > 0:
            snippet = "..." + snippet
        if end < len(text):
            snippet = snippet + "..."
        
        return snippet
    
    def analyze_with_enrichment(self, report_text):
        """
        Analisis dengan data enrichment dari knowledge base
        
        Args:
            report_text (str): Teks laporan
        
        Returns:
            list: Findings dengan MB, description, prevention
        """
        findings = self.analyze(report_text)
        
        # Enrich dengan data dari KB
        for finding in findings:
            defect_name = finding["defect"]
            if defect_name in self.knowledge_base:
                kb_data = self.knowledge_base[defect_name]
                finding["mb"] = kb_data.get("mb", 0)
                finding["description"] = kb_data.get("description", "")
                finding["prevention"] = kb_data.get("prevention", [])
        
        return findings
    
    def get_statistics(self, findings):
        """
        Generate statistik dari findings
        
        Args:
            findings (list): List of findings
        
        Returns:
            dict: Statistics
                - total_findings: int
                - unique_defects: int
                - defect_counts: dict {defect: count}
        """
        defect_counts = {}
        
        for finding in findings:
            defect = finding["defect"]
            defect_counts[defect] = defect_counts.get(defect, 0) + 1
        
        return {
            "total_findings": len(findings),
            "unique_defects": len(defect_counts),
            "defect_counts": defect_counts
        }
    
    def tokenize(self, text):
        """
        Simple tokenization (split by word boundaries)
        
        Args:
            text (str): Input text
        
        Returns:
            list: List of tokens (words)
        """
        # Remove punctuation and split
        tokens = re.findall(r'\w+', text.lower())
        return tokens
    
    def highlight_keywords(self, text, findings):
        """
        Highlight keywords yang ditemukan dalam teks
        (Untuk display purposes)
        
        Args:
            text (str): Original text
            findings (list): List of findings
        
        Returns:
            str: Text dengan HTML highlight
        """
        highlighted = text
        
        for finding in findings:
            keyword = finding["keyword_found"]
            # Case-insensitive replace dengan highlight
            pattern = re.compile(re.escape(keyword), re.IGNORECASE)
            highlighted = pattern.sub(
                f'<mark style="background-color: #ff6400; color: white;">{keyword}</mark>',
                highlighted
            )
        
        return highlighted


# ===== TESTING & USAGE EXAMPLE =====
if __name__ == "__main__":
    # Initialize analyzer
    analyzer = ReportAnalyzer()
    
    # Test case 1: English report
    print("=" * 60)
    print("TEST CASE 1: English Report")
    print("=" * 60)
    
    report_en = """
    Inspection Report - Weld Joint A1
    Date: March 4, 2026
    Inspector: John Doe
    
    Observations:
    - Crack detected on joint after 2 hours of cooling
    - Welding current was lower than specified (approximately 80A)
    - No preheat treatment was performed prior to welding
    - Surface contamination observed with rust on several sections
    - Root penetration appears incomplete
    """
    
    findings_en = analyzer.analyze_with_enrichment(report_en)
    
    print(f"\nFindings: {len(findings_en)}")
    for i, finding in enumerate(findings_en, 1):
        print(f"\n{i}. {finding['defect']}")
        print(f"   Keyword: {finding['keyword_found']}")
        print(f"   Context: {finding['context']}")
        print(f"   MB Score: {finding.get('mb', 'N/A')}")
    
    stats = analyzer.get_statistics(findings_en)
    print(f"\nStatistics: {stats}")
    
    # Test case 2: Indonesian report
    print("\n" + "=" * 60)
    print("TEST CASE 2: Indonesian Report")
    print("=" * 60)
    
    report_id = """
    Laporan Inspeksi - Sambungan Las B2
    Tanggal: 4 Maret 2026
    Inspektur: Ahmad
    
    Hasil Pemeriksaan:
    - Ditemukan retak dingin pada sambungan setelah 3 jam pendinginan
    - Terdapat porositas cluster di bagian tengah lasan
    - Terak tidak dibersihkan sempurna sebelum pengelasan lapis kedua
    - Permukaan mengalami distorsi akibat panas berlebih
    """
    
    findings_id = analyzer.analyze_with_enrichment(report_id)
    
    print(f"\nFindings: {len(findings_id)}")
    for i, finding in enumerate(findings_id, 1):
        print(f"\n{i}. {finding['defect']}")
        print(f"   Keyword: {finding['keyword_found']}")
        print(f"   Context: {finding['context']}")
    
    # Test case 3: Tokenization
    print("\n" + "=" * 60)
    print("TEST CASE 3: Tokenization")
    print("=" * 60)
    
    sample_text = "Crack detected with porosity in weld metal."
    tokens = analyzer.tokenize(sample_text)
    print(f"Tokens: {tokens}")