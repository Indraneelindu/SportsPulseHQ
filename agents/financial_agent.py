# agents/financial_agent.py

import os

class FinancialAgent:
    def __init__(self):
        self.daily_budget = float(os.getenv('DAILY_BUDGET', 12.00))
        self.costs_today = 0.00
        print("  ✓ Financial Agent initialized")
    
    def check_budget(self):
        return self.costs_today < self.daily_budget
    
    def add_cost(self, amount):
        self.costs_today += amount
        print(f"💰 Cost: +${amount:.2f} (Total: ${self.costs_today:.2f})")