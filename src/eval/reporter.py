"""Evaluation Reporter"""
import json

class EvaluationReporter:
    def __init__(self, results):
        self.results = results
    
    def generate_report(self):
        passed = sum(1 for r in self.results if r["passed"])
        total = len(self.results)
        return {
            "summary": {
                "passed": passed,
                "failed": total - passed,
                "pass_rate": passed / total if total > 0 else 0
            },
            "details": self.results
        }
    
    def save(self, path: str):
        with open(path, 'w') as f:
            json.dump(self.generate_report(), f, indent=2)
    
    def print_summary(self):
        report = self.generate_report()
        print(f"Pass Rate: {report['summary']['pass_rate']:.2%}")
