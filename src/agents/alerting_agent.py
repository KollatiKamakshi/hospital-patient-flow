# src/agents/alerting_agent.py
class AlertingAgent:
    def __init__(self):
        pass

    async def raise_alert(self, code, payload):
        # for demo simply print; in production integrate with email/SMS
        print(f"[ALERT] {code}: {payload}")
