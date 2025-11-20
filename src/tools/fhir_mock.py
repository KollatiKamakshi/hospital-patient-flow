# src/tools/fhir_mock.py
import pandas as pd
import uuid
from datetime import datetime, timedelta

class FHIRMock:
    def __init__(self, beds_df=None, patients_df=None):
        # initialize with provided DataFrames or create a small sample
        if beds_df is None:
            self.beds = pd.DataFrame([
                {"bed_id":"B1","ward":"A","occupied":False,"patient_id":None,"expected_free_time":None},
                {"bed_id":"B2","ward":"A","occupied":True,"patient_id":"P100","expected_free_time":(datetime.utcnow()+timedelta(hours=2)).isoformat()},
                {"bed_id":"B3","ward":"B","occupied":False,"patient_id":None,"expected_free_time":None},
            ])
        else:
            self.beds = beds_df.copy()

        if patients_df is None:
            self.patients = pd.DataFrame([
                {"patient_id":"P1","name":"John Doe","status":"waiting","priority":2,"admission_time":None,"expected_discharge_time":None},
                {"patient_id":"P2","name":"Jane Roe","status":"in_treatment","priority":1,"admission_time":datetime.utcnow().isoformat(),"expected_discharge_time":(datetime.utcnow()+timedelta(hours=6)).isoformat()},
            ])
        else:
            self.patients = patients_df.copy()

    def get_free_beds(self, ward=None):
        df = self.beds[self.beds["occupied"]==False]
        if ward:
            df = df[df["ward"]==ward]
        return df.to_dict(orient="records")

    def assign_bed(self, bed_id, patient_id, expected_free_time=None):
        idx = self.beds.index[self.beds['bed_id'] == bed_id]
        if len(idx)==0:
            raise ValueError("Bed not found")
        i = idx[0]
        self.beds.at[i,'occupied'] = True
        self.beds.at[i,'patient_id'] = patient_id
        self.beds.at[i,'expected_free_time'] = expected_free_time

    def release_bed(self, bed_id):
        idx = self.beds.index[self.beds['bed_id'] == bed_id]
        if len(idx)==0:
            raise ValueError("Bed not found")
        i = idx[0]
        self.beds.at[i,'occupied'] = False
        self.beds.at[i,'patient_id'] = None
        self.beds.at[i,'expected_free_time'] = None

    def get_patient(self, patient_id):
        df = self.patients
        rec = df[df['patient_id']==patient_id]
        if rec.empty:
            return None
        return rec.to_dict(orient='records')[0]

    def add_patient(self, name, priority=2):
        pid = str(uuid.uuid4())[:8]
        rec = {"patient_id":pid,"name":name,"status":"waiting","priority":priority,"admission_time":None,"expected_discharge_time":None}
        self.patients = pd.concat([self.patients, pd.DataFrame([rec])], ignore_index=True)
        return pid
