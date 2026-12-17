import json,unittest
from pathlib import Path
from src.validate import evaluate,load_events,metrics,validate_rules
class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.events=load_events(Path("fixtures/telemetry.jsonl"))
    def rules(self,name):return json.loads(Path(f"rules/{name}.json").read_text())
    def test_baseline(self):
        s=evaluate(self.events,self.rules("baseline"))["summary"]
        self.assertEqual((s["tp"],s["fp"],s["fn"],s["tn"]),(3,2,2,5))
    def test_tuned(self):
        s=evaluate(self.events,self.rules("tuned"))["summary"]
        self.assertEqual((s["tp"],s["fp"],s["fn"],s["tn"]),(5,0,0,7))
        self.assertEqual(s["precision"],1)
    def test_undefined_metrics(self):
        self.assertIsNone(metrics([])["recall"])
    def test_duplicate_rule(self):
        rules=self.rules("baseline");rules.append(rules[0])
        with self.assertRaises(ValueError):validate_rules(rules)
