# src/agents/patient_tracking_agent.py
class PatientTrackingAgent:
    def __init__(self, fhir):
        self.fhir = fhir

    async def get_patient_state(self, patient_id):
        return self.fhir.get_patient(patient_id)
