class StateManager:

    def __init__(self):
        # stores audit trail of workflow
        self.audit_log = []

        # tracks processed request ids for idempotency
        self.processed_requests = set()

    def is_duplicate(self, request_id: str):
        """
        Check if request was already processed
        """
        if request_id in self.processed_requests:
            return True

        self.processed_requests.add(request_id)
        return False

    def log_step(self, step_name: str, status: str, details=None):
        """
        Record each workflow step
        """

        entry = {
            "step": step_name,
            "status": status,
            "details": details
        }

        self.audit_log.append(entry)

    def get_audit_log(self):
        return self.audit_log