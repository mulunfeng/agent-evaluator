"""Agent Performance Metrics"""
from dataclasses import dataclass

@dataclass
class AgentMetrics:
    task_success_rate: float
    average_response_time: float
    tool_usage_count: int
    error_rate: float
    
    def compute_score(self):
        return (
            self.task_success_rate * 0.4 +
            (1 - self.error_rate) * 0.3 +
            min(1, self.tool_usage_count / 10) * 0.2 +
            (1 - min(1, self.average_response_time / 5)) * 0.1
        )
