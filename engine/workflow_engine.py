import json
import time

from engine.rule_engine import RuleEngine
from engine.state_manager import StateManager
from services.external_service import credit_bureau_service


class WorkflowEngine:

    def __init__(self, config_path):

        with open(config_path) as f:
            self.config = json.load(f)

        self.rule_engine = RuleEngine()
        self.state_manager = StateManager()

    def execute(self, request_data):

        # reset audit log for each request
        self.state_manager.audit_log = []

        request_id = request_data["request_id"]

        # idempotency check
        if self.state_manager.is_duplicate(request_id):

            return {
                "message": "Duplicate request detected"
            }

        steps = self.config["steps"]

        for step in steps:

            step_name = step["step_name"]
            step_type = step["type"]

            try:

                if step_type == "validation":

                    self.state_manager.log_step(
                        step_name,
                        "passed"
                    )

                elif step_type == "rule":

                    #retry logic for external service
                    max_retries = 3
                    retry_delay = 1

                    for attempt in range(max_retries):

                        try:
                            credit_bureau_service()
                            break

                        except Exception as e:

                            if attempt == max_retries - 1:
                                raise e

                            time.sleep(retry_delay)

                    condition = step["condition"]

                    result = self.rule_engine.evaluate(
                        condition,
                        request_data
                    )

                    if result:

                        self.state_manager.log_step(
                            step_name,
                            "approved"
                        )

                    else:

                        self.state_manager.log_step(
                            step_name,
                            "rejected"
                        )

                elif step_type == "manual":

                    self.state_manager.log_step(
                        step_name,
                        "manual_review_required"
                    )

            except Exception as e:

                self.state_manager.log_step(
                    step_name,
                    "external_dependency_failure",
                    str(e)
                )

        return self.state_manager.get_audit_log()