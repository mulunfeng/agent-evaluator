# Agent Evaluator

Performance evaluation and benchmarking toolkit for AI agents.

## Features
- Performance metrics scoring
- Benchmark test suites
- Multi-agent comparison
- Error analysis & suggestions
- ASCII visualization

## Metrics
| Metric | Weight |
|--------|--------|
| Task Success Rate | 40% |
| Error Rate | 30% |
| Tool Usage | 20% |
| Response Time | 10% |

## Usage
```python
from agent_evaluator import BenchmarkSuite, AgentComparator

benchmark = BenchmarkSuite()
benchmark.add_test("math", "Calculate 2+2", "4")

agents = [agent1, agent2, agent3]
comparator = AgentComparator(agents)
results = comparator.compare(benchmark)
ranking = comparator.rank(results)
```

## Output
```
Agent Comparison:
agent-1         | ████████████████████ 0.85
agent-2         | ███████████████ 0.72
agent-3         | ██████████ 0.58
```
