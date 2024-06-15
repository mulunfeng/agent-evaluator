"""Error Analysis"""
class ErrorAnalyzer:
    def __init__(self):
        self.errors = []
    
    def collect(self, error_logs: list):
        self.errors = error_logs
    
    def categorize(self):
        categories = {}
        for error in self.errors:
            type_ = error.get("type", "unknown")
            if type_ not in categories:
                categories[type_] = []
            categories[type_].append(error)
        return categories
    
    def suggest_fixes(self):
        suggestions = {
            "tool_error": "Check tool registration and parameters",
            "timeout": "Increase timeout or optimize task",
            "parse_error": "Review output format expectations"
        }
        return suggestions
