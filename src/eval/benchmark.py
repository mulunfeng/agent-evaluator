"""Benchmark Suite"""
class BenchmarkSuite:
    def __init__(self):
        self.tests = []
    
    def add_test(self, name: str, task: str, expected: str):
        self.tests.append({
            "name": name,
            "task": task,
            "expected": expected
        })
    
    def run(self, agent):
        results = []
        for test in self.tests:
            output = agent.run(test["task"])
            passed = self._evaluate(output, test["expected"])
            results.append({
                "test": test["name"],
                "passed": passed,
                "output": output
            })
        return results
    
    def _evaluate(self, output, expected):
        return expected.lower() in output.lower()
