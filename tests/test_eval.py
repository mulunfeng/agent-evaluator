"""Evaluator Tests"""
import unittest
from src.eval.metrics import AgentMetrics

class TestMetrics(unittest.TestCase):
    def test_score_calculation(self):
        metrics = AgentMetrics(
            task_success_rate=0.9,
            average_response_time=1.0,
            tool_usage_count=5,
            error_rate=0.1
        )
        score = metrics.compute_score()
        self.assertTrue(0 <= score <= 1)
