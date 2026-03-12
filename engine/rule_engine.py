class RuleEngine:

    def evaluate(self, condition: str, data: dict):

        try:
            return eval(condition, {}, data)

        except Exception:

            return False