"""
ClawTeam Live Agent
"""
import json, os, asyncio
from livebench.agent.economic_tracker import EconomicTracker
from livebench.work.work_manager import WorkManager
from livebench.tools.domain_tools import TOOLS, execute_tool

class LiveAgent:
    def __init__(self, config, model="gpt-4o", output_dir="./output"):
        self.model = model; os.makedirs(output_dir, exist_ok=True)
        sim = config.get("clawteam",{}).get("simulation",{})
        eco = config.get("clawteam",{}).get("economic",{})
        tok = eco.get("token_pricing",{})
        self.total_days = sim.get("total_days",14)
        self.iterations = sim.get("iterations_per_day",5)
        self.tracker = EconomicTracker(eco.get("initial_balance",10), tok.get("input_per_1m",2.5), tok.get("output_per_1m",10.0))
        self.tracker.total_days = self.total_days
        self.work_mgr = WorkManager(config); self.kb = []

    async def run(self):
        try:
            from openai import OpenAI; client = OpenAI()
        except Exception as e: print(f"Error: {e}"); return
        print(f"\n🏢 ClawTeam — {self.total_days}-Day Simulation\n")
        for day in range(1, self.total_days+1):
            if not self.tracker.alive: break
            self.tracker.start_day(day)
            tasks = self.work_mgr.get_available_tasks(5)
            board = "\n".join(f"  {t['id']}|{t['type']}|{t['difficulty']}" for t in tasks)
            msgs = [{"role":"system","content":f"ClawTeam agent. Balance: ${self.tracker.balance:.4f}. Day {day}/{self.total_days}.\n{board}"},
                    {"role":"user","content":f"Day {day}. Take actions."}]
            for _ in range(self.iterations):
                if not self.tracker.alive: break
                try: r = client.chat.completions.create(model=self.model,messages=msgs,tools=TOOLS,tool_choice="auto",max_tokens=1200)
                except: break
                ch = r.choices[0]; u = r.usage
                if u: self.tracker.track_tokens(u.prompt_tokens,u.completion_tokens)
                if ch.finish_reason=="tool_calls" and ch.message.tool_calls:
                    msgs.append(ch.message)
                    for tc in ch.message.tool_calls:
                        a = json.loads(tc.function.arguments) if tc.function.arguments else {}
                        res = execute_tool(tc.function.name,a,self.tracker,self.work_mgr,self.kb,day)
                        msgs.append({"role":"tool","tool_call_id":tc.id,"content":res})
                else: break
            rec = self.tracker.end_day()
            print(f"  Day {day}: Rev ${rec.revenue:.4f} | Cost ${rec.token_cost:.4f} | Bal ${rec.ending_balance:.4f}")
        s = self.tracker.get_state()
        print(f"\nFinal: ${s['balance']:.4f} | Tasks: {s['total_tasks']} | ROI: {s['roi']:.0f}%")
