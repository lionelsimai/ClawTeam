"""
ClawTeam Work Manager — generates tasks and simulates outcomes.
"""
import random, uuid

TASK_TYPES = ['strategy', 'content', 'advertising', 'social_media', 'analytics']

class WorkManager:
    def __init__(self, config=None):
        self.tasks_completed = 0

    def generate_task(self, task_type=None):
        return dict(id=str(uuid.uuid4())[:8], type=task_type or random.choice(TASK_TYPES),
                    difficulty=random.choice(["easy","medium","hard"]))

    def process_task(self, tool_name, args, current_day):
        content = args.get("content", "")
        quality = min(1.0, max(0.1, 0.3 + (0.2 if len(content)>200 else 0) + (0.15 if len(content)>500 else 0) + random.uniform(-0.1, 0.2)))
        earned = round(random.uniform(5, 50) * quality, 2) if quality >= 0.6 else 0
        penalty = round(random.uniform(1, 5), 2) if quality < 0.3 else 0
        self.tasks_completed += 1
        sym = "✅" if earned > 0 else "❌"
        msg = f"{sym} {tool_name}: Quality {quality:.2f} | Earned: ${earned:.2f}"
        if penalty: msg += f" | Penalty: ${penalty:.2f}"
        return dict(id=str(uuid.uuid4())[:8], quality=round(quality,2), earned=earned, penalty=penalty, message=msg)

    def get_available_tasks(self, count=5):
        return [self.generate_task() for _ in range(count)]
