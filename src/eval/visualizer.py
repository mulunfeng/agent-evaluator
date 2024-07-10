"""Evaluation Visualizer"""
class EvaluationVisualizer:
    def bar_chart(self, data: dict):
        lines = []
        max_val = max(data.values())
        for name, value in data.items():
            bar_len = int(40 * value / max_val)
            bar = "█" * bar_len
            lines.append(f"{name:15} | {bar} {value:.2f}")
        return "\n".join(lines)
    
    def comparison_table(self, results: list):
        lines = ["| Agent | Score | Rank |", "|-------|-------|------|"]
        for i, (name, score) in enumerate(results, 1):
            lines.append(f"| {name} | {score:.2f} | {i} |")
        return "\n".join(lines)
