from agents.requirement_agent import RequirementAgent
from agents.architect_agent import ArchitectAgent
from agents.backend_agent import BackendAgent
from agents.qa_agent import QAAgent
from agents.devops_agent import DevOpsAgent

class SoftwareOrchestrator:
    def __init__(self):
        self.req = RequirementAgent()
        self.arch = ArchitectAgent()
        self.backend = BackendAgent()
        self.qa = QAAgent()
        self.devops = DevOpsAgent()

    def run(self, idea):
        requirements = self.req.run(idea)
        architecture = self.arch.run(requirements)
        backend = self.backend.run(architecture)
        tested = self.qa.run(backend)
        deployment = self.devops.run(tested)

        return deployment