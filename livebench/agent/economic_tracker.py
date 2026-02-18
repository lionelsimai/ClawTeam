"""
ClawTeam Economic Tracker
"""
import os
from dataclasses import dataclass, field
from typing import List

@dataclass
class TaskRecord:
    task_id: str; task_type: str; quality: float; earned: float; day: int

@dataclass
class DailyRecord:
    day: int; starting_balance: float; ending_balance: float
    token_cost: float; revenue: float; tasks_completed: int

class EconomicTracker:
    def __init__(self, initial_balance=10, input_per_1m=2.5, output_per_1m=10.0, output_dir="./output"):
        self.initial_balance = initial_balance; self.balance = initial_balance
        self.input_per_1m = input_per_1m; self.output_per_1m = output_per_1m
        self.output_dir = output_dir; os.makedirs(output_dir, exist_ok=True)
        self.total_token_cost = self.total_revenue = 0.0; self.total_tasks = 0
        self.current_day = 0; self.total_days = 14
        self.day_token_cost = self.day_revenue = 0.0; self.day_tasks = 0
        self.task_records: List[TaskRecord] = []; self.daily_records: List[DailyRecord] = []
        self.alive = True

    @property
    def tier(self):
        if not self.alive: return "dead"
        r = self.balance / self.initial_balance
        if r >= 5: return "thriving"
        if r >= 2: return "profitable"
        if r >= 1: return "building"
        if r >= 0.5: return "struggling"
        return "critical" if self.balance > 0 else "dead"

    @property
    def roi(self):
        return ((self.total_revenue - self.total_token_cost) / self.total_token_cost * 100) if self.total_token_cost else 0

    def track_tokens(self, inp, out):
        cost = (inp/1e6)*self.input_per_1m + (out/1e6)*self.output_per_1m
        self.balance -= cost; self.total_token_cost += cost; self.day_token_cost += cost
        if self.balance <= 0: self.alive = False
        return cost

    def record_task(self, tid, ttype, quality, earned):
        self.balance += earned; self.total_revenue += earned; self.total_tasks += 1
        self.day_revenue += earned; self.day_tasks += 1
        self.task_records.append(TaskRecord(tid, ttype, quality, earned, self.current_day))

    def record_penalty(self, amt):
        self.balance -= amt; self.total_token_cost += amt; self.day_token_cost += amt
        if self.balance <= 0: self.alive = False

    def start_day(self, day):
        self.current_day = day; self.day_token_cost = self.day_revenue = 0; self.day_tasks = 0

    def end_day(self):
        r = DailyRecord(self.current_day, self.balance+self.day_token_cost-self.day_revenue,
                         self.balance, self.day_token_cost, self.day_revenue, self.day_tasks)
        self.daily_records.append(r); return r

    def get_state(self):
        return dict(balance=round(self.balance,4), tier=self.tier, alive=self.alive,
                    day=self.current_day, total_days=self.total_days,
                    total_token_cost=round(self.total_token_cost,4),
                    total_revenue=round(self.total_revenue,4), total_tasks=self.total_tasks,
                    roi=round(self.roi,1))
