"""
ClawTeam ClawMode Integration
"""
class AgentLoop:
    def __init__(self, config):
        from livebench.agent.economic_tracker import EconomicTracker
        from livebench.work.work_manager import WorkManager
        eco = config.get("clawteam",{}).get("economic",{})
        tok = eco.get("token_pricing",{})
        self.tracker = EconomicTracker(eco.get("initial_balance",10), tok.get("input_per_1m",2.5), tok.get("output_per_1m",10.0))
        self.work_mgr = WorkManager(config); self.kb = []; self.day = 1
    def process_tool_call(self, name, args):
        from livebench.tools.domain_tools import execute_tool
        return execute_tool(name, args, self.tracker, self.work_mgr, self.kb, self.day)
