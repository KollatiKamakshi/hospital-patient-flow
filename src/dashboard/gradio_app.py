# src/dashboard/gradio_app.py
import gradio as gr
import asyncio
from src.tools.fhir_mock import FHIRMock
from src.agents.orchestrator_agent import OrchestratorAgent

fhir = FHIRMock()
orch = OrchestratorAgent(fhir)

def admit(name, ward):
    res = asyncio.run(orch.admit_patient(name, ward))
    return res

with gr.Blocks() as demo:
    gr.Markdown("# Patient Flow Demo")
    name = gr.Textbox(label="Patient name")
    ward = gr.Dropdown(["A","B","Any"], value="Any", label="Ward preference")
    btn = gr.Button("Admit")
    out = gr.JSON()
    btn.click(fn=admit, inputs=[name, ward], outputs=out)

if __name__ == "__main__":
    demo.launch()
