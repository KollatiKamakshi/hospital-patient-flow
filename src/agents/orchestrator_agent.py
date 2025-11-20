# src/agents/orchestrator_agent.py
import asyncio
from src.tools.fhir_mock import FHIRMock
from src.agents.resource_management_agent import ResourceManagementAgent
from src.agents.patient_tracking_agent import PatientTrackingAgent
from src.agents.scheduling_agent import SchedulingAgent
from src.agents.alerting_agent import AlertingAgent

class OrchestratorAgent:
    def __init__(self, fhir=None):
        self.fhir = fhir or FHIRMock()
        self.patient_agent = PatientTrackingAgent(self.fhir)
        self.resource_agent = ResourceManagementAgent(self.fhir)
        self.scheduler = SchedulingAgent(self.fhir)
        self.alerting = AlertingAgent()

    async def admit_patient(self, patient_name, ward_preference=None):
        # Add patient
        patient_id = self.fhir.add_patient(patient_name)
        # Gather patient state
        patient_state = await self.patient_agent.get_patient_state(patient_id)
        # Parallel: find bed and plan schedule
        bed_task = asyncio.create_task(self.resource_agent.find_and_reserve_bed(patient_id, ward_preference))
        plan_task = asyncio.create_task(self.scheduler.plan_admission(patient_id))
        bed = await bed_task
        plan = await plan_task
        if not bed:
            await self.alerting.raise_alert("no_beds", {"patient_id":patient_id})
            return {"status":"queued","patient_id":patient_id}
        else:
            return {"status":"admitted","patient_id":patient_id,"bed":bed,"plan":plan}
