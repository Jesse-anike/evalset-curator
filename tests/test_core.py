import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import validate,split_rows
class EvalsetTests(unittest.TestCase):
 def test_missing_fields(self): self.assertFalse(validate([{"id":"x"}])["valid"])
 def test_duplicate_prompts(self): self.assertEqual(len(validate([{"id":"1","prompt":"Hello","reference":"A"},{"id":"2","prompt":" hello ","reference":"B"}])["duplicates"]),1)
 def test_split_is_reproducible(self):
  rows=[{"id":str(i)} for i in range(100)]; self.assertEqual(split_rows(rows,3),split_rows(rows,3))
