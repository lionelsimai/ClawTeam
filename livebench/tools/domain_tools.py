"""
ClawTeam Tools
"""
import json, random, uuid

TOOLS = [
    json.loads('{"type":"function","function":{"name":"set_strategy","description":"Set Strategy tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"allocate_budget","description":"Allocate Budget tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"create_content","description":"Create Content tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"publish_content","description":"Publish Content tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"create_ad","description":"Create Ad tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"run_ad_campaign","description":"Run Ad Campaign tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"create_social_post","description":"Create Social Post tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"engage_audience","description":"Engage Audience tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"pull_metrics","description":"Pull Metrics tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"generate_report","description":"Generate Report tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"team_message","description":"Team Message tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"get_status","description":"Check balance and metrics.","parameters":{"type":"object","properties":{}}}}'),
]

def execute_tool(tool_name, args, tracker, work_mgr, kb, day):
    if tool_name == "decide_activity":
        return f"Activity: {args.get('activity')} — {args.get('reasoning','')}"
    elif tool_name == "learn":
        kb.append(dict(topic=args.get("topic",""), knowledge=args.get("knowledge",""), day=day))
        return f"Learned: {args.get('topic')}. {len(kb)} entries."
    elif tool_name == "get_status":
        s = tracker.get_state()
        return f"Balance: ${s[\'balance\']:.4f} | Tier: {s[\'tier\']} | Day: {s[\'day\']}/{s[\'total_days\']} | Revenue: ${s[\'total_revenue\']:.4f} | Tasks: {s[\'total_tasks\']}"
    else:
        result = work_mgr.process_task(tool_name, args, day)
        if result.get("earned", 0) > 0: tracker.record_task(result["id"], tool_name, result["quality"], result["earned"])
        if result.get("penalty", 0) > 0: tracker.record_penalty(result["penalty"])
        return result.get("message", f"{tool_name} done")
