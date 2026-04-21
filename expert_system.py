import json

class WeldWiseExpert:
    """
    Expert System untuk diagnosis cacat pengelasan
    Menggunakan Forward Chaining dan Certainty Factor
    """
    
    def __init__(self, kb_path="knowledge_base.json"):
        """
        Inisialisasi Expert System
        
        Args:
            kb_path (str): Path ke file knowledge base JSON
        """
        self.knowledge = self._load_knowledge_base(kb_path)
    
    def _load_knowledge_base(self, path):
        """
        Load knowledge base dari file JSON
        
        Args:
            path (str): Path ke file JSON
            
        Returns:
            dict: Knowledge base dictionary
            
        Raises:
            FileNotFoundError: Jika file tidak ditemukan
            json.JSONDecodeError: Jika format JSON invalid
        """
        try:
            with open(path, 'r', encoding='utf-8') as f:
                kb = json.load(f)
            print(f"✓ Knowledge base loaded: {len(kb)} defect types")
            return kb
        except FileNotFoundError:
            raise FileNotFoundError(f"Knowledge base file not found: {path}")
        except json.JSONDecodeError as e:
            raise json.JSONDecodeError(f"Invalid JSON format: {e}")
    
    def diagnose(self, user_facts, user_confidence=1.0):
        """
        Melakukan diagnosis menggunakan Forward Chaining dan CF
        
        Args:
            user_facts (dict): Fakta dari user
                Format: {"parameter": "value", ...}
                Contoh: {"arus": "tinggi", "speed": "tinggi"}
            
            user_confidence (float): Tingkat keyakinan user (0.0-1.0)
                Default: 1.0 (100% yakin)
        
        Returns:
            list: Sorted list of diagnosis results
                Format: [{
                    "defect": str,
                    "confidence": float,
                    "matched": int,
                    "total": int,
                    "description": str,
                    "prevention": list
                }, ...]
        
        Algorithm:
            1. Loop setiap defect di knowledge base
            2. Hitung jumlah symptom yang match
            3. Calculate CF = (matched/total) × MB × user_confidence
            4. Simpan hasil jika matched > 0
            5. Sort hasil berdasarkan CF (descending)
        """
        results = []
        
        # Forward Chaining: Loop setiap defect type
        for defect_name, defect_data in self.knowledge.items():
            symptoms = defect_data["symptoms"]
            mb = defect_data["mb"]  # Measure of Belief
            
            # Hitung berapa banyak gejala yang cocok
            matched_count = sum(
                1 for key, expected_value in symptoms.items() 
                if user_facts.get(key) == expected_value
            )
            
            total_symptoms = len(symptoms)
            
            # Jika ada minimal 1 gejala yang cocok
            if matched_count > 0:
                # Calculate Certainty Factor
                match_ratio = matched_count / total_symptoms
                cf = match_ratio * mb * user_confidence
                
                # Simpan hasil
                results.append({
                    "defect": defect_name,
                    "confidence": cf,
                    "matched": matched_count,
                    "total": total_symptoms,
                    "description": defect_data["description"],
                    "prevention": defect_data["prevention"]
                })
        
        # Sort berdasarkan confidence (tertinggi dulu)
        results.sort(key=lambda x: x["confidence"], reverse=True)
        
        return results
    
    def explain_diagnosis(self, result):
        """
        Generate explanation untuk diagnosis
        
        Args:
            result (dict): Single diagnosis result
        
        Returns:
            str: Human-readable explanation
        """
        explanation = f"""
Diagnosis: {result['defect']}
Confidence Level: {result['confidence']*100:.1f}%

Penjelasan:
- Sistem menemukan {result['matched']} dari {result['total']} gejala yang cocok
- Tingkat keyakinan pakar: {self.knowledge[result['defect']]['mb']*100:.0f}%
- Hasil akhir: {result['confidence']*100:.1f}%

Interpretasi:
{self._interpret_confidence(result['confidence'])}

Deskripsi Cacat:
{result['description']}

Langkah Pencegahan:
"""
        for i, step in enumerate(result['prevention'], 1):
            explanation += f"{i}. {step}\n"
        
        return explanation
    
    def _interpret_confidence(self, cf):
        """
        Interpretasi CF value
        
        Args:
            cf (float): Certainty Factor (0.0-1.0)
        
        Returns:
            str: Interpretasi verbal
        """
        if cf >= 0.9:
            return "Sangat yakin - Diagnosis sangat kuat"
        elif cf >= 0.7:
            return "Yakin - Diagnosis cukup kuat"
        elif cf >= 0.5:
            return "Cukup yakin - Perlu verifikasi tambahan"
        elif cf >= 0.3:
            return "Kurang yakin - Gejala tidak lengkap"
        else:
            return "Sangat tidak yakin - Banyak gejala yang tidak cocok"
    
    def get_defect_info(self, defect_name):
        """
        Mendapatkan informasi lengkap tentang satu jenis cacat
        
        Args:
            defect_name (str): Nama defect
        
        Returns:
            dict: Informasi defect atau None jika tidak ditemukan
        """
        return self.knowledge.get(defect_name, None)
    
    def list_all_defects(self):
        """
        List semua jenis cacat yang ada di knowledge base
        
        Returns:
            list: List nama defect
        """
        return list(self.knowledge.keys())


# ===== TESTING & USAGE EXAMPLE =====
if __name__ == "__main__":
    # Initialize expert system
    expert = WeldWiseExpert()
    
    # Test case 1: Undercut (should get high CF)
    print("=" * 60)
    print("TEST CASE 1: Undercut Detection")
    print("=" * 60)
    
    user_input = {
        "arus": "tinggi",
        "speed": "tinggi",
        "busur": "tinggi"
    }
    
    results = expert.diagnose(user_input, user_confidence=1.0)
    
    if results:
        print(f"\nPrimary Diagnosis:")
        print(expert.explain_diagnosis(results[0]))
        
        if len(results) > 1:
            print("\nAlternative Diagnoses:")
            for result in results[1:4]:
                print(f"- {result['defect']}: {result['confidence']*100:.1f}%")
    else:
        print("No diagnosis found")
    
    # Test case 2: Partial match
    print("\n" + "=" * 60)
    print("TEST CASE 2: Partial Match (Lower Confidence)")
    print("=" * 60)
    
    user_input_partial = {
        "arus": "tinggi",
        "speed": "rendah"  # Tidak sepenuhnya match
    }
    
    results_partial = expert.diagnose(user_input_partial, user_confidence=0.8)
    
    if results_partial:
        print(f"\nTop 3 Diagnoses:")
        for i, result in enumerate(results_partial[:3], 1):
            print(f"{i}. {result['defect']}: {result['confidence']*100:.1f}% "
                  f"({result['matched']}/{result['total']} matched)")