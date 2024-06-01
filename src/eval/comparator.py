"""Agent Comparison"""
class AgentComparator:
    def __init__(self, agents: list):
        self.agents = agents
    
    def compare(self, benchmark):
        results = {}
        for agent in self.agents:
            name = agent.name
            bench_results = benchmark.run(agent)
            metrics = AgentMetrics(
                task_success_rate=sum(1 for r in bench_results if r["passed"]) / len(bench_results),
                average_response_time=0,
                tool_usage_count=0,
                error_rate=0
            )
            results[name] = metrics.compute_score()
        return results
    
    def rank(self, results):
        return sorted(results.items(), key=lambda x: -x[1])
