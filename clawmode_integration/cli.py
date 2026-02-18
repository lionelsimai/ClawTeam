"""
ClawTeam CLI
"""
import asyncio, json, os
def load_config(p=None):
    p = p or os.path.join(os.path.dirname(__file__),"..","livebench","configs","default.json")
    with open(p) as f: return json.load(f)
if __name__=="__main__":
    from livebench.agent.live_agent import LiveAgent
    asyncio.run(LiveAgent(config=load_config()).run())
