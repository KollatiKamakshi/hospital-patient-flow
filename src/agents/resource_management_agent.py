# src/agents/resource_management_agent.py
class ResourceManagementAgent:
    def __init__(self, fhir):
        self.fhir = fhir

    async def find_and_reserve_bed(self, patient_id, ward=None):
        free = self.fhir.get_free_beds(ward)
        if not free:
            return None
        bed = free[0]
        # reserve with a simple expected_free_time
        self.fhir.assign_bed(bed["bed_id"], patient_id, expected_free_time=None)
        return bed
