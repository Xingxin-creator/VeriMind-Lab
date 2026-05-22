from src.agents.requirement_agent import RequirementAgent
from src.agents.code_agent import CodeAgent
from src.agents.testbench_agent import TestbenchAgent
from src.agents.simulation_agent import SimulationAgent
from src.agents.debug_agent import DebugAgent
from src.agents.report_agent import ReportAgent


class VeriMindWorkflow:
    """多 Agent 工作流编排器。"""

    def __init__(self):
        self.requirement_agent = RequirementAgent()
        self.code_agent = CodeAgent()
        self.testbench_agent = TestbenchAgent()
        self.simulation_agent = SimulationAgent()
        self.debug_agent = DebugAgent()
        self.report_agent = ReportAgent()

    def run(self, task: str, code: str) -> dict:
        requirement = self.requirement_agent.run(task)
        code_analysis = self.code_agent.analyze(code)
        testbench = self.testbench_agent.run()
        simulation_log = self.simulation_agent.run()
        debug = self.debug_agent.run(code_analysis)
        fixed_code = self.code_agent.fix(code)
        report = self.report_agent.run()

        return {
            "requirement": requirement,
            "code_analysis": code_analysis,
            "testbench": testbench,
            "simulation_log": simulation_log,
            "debug": debug,
            "fixed_code": fixed_code,
            "report": report,
        }
