# src/agents/scheduling_agent.py
from datetime import datetime, timedelta

class SchedulingAgent:
    def __init__(self, fhir):
        self.fhir = fhir

    async def plan_admission(self, patient_id):
        # simple plan: estimate 6 hours stay
        now = datetime.utcnow()
        plan = {"admit_time": now.isoformat(), "expected_discharge": (now + timedelta(hours=6)).isoformat()}
        return plan
