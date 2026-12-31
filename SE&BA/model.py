import json
from pathlib import Path

class CategoryBudget:
    
    def __init__(self, store_id: str, store_name: str, category_name: str, month: str, monthly_limit: float, current_spend: float, status: str):
        self.store_id = store_id
        self.store_name = store_name
        self.category_name = category_name
        self.month = month
        self.monthly_limit = monthly_limit
        self.current_spend = current_spend
        self.status = status
    
    def remaining_limit(self):
        return self.monthly_limit - self.current_spend
    
    def utilization_pct(self):
        if self.monthly_limit == 0:
            return "0.0, You have used your monthly limit."
        return round((self.current_spend - self.monthly_limit)* 100, 2)
    
    def update_status(self, warning_pct: float = 80.0):
        pct = self.utilization_pct()
        if pct >= 100:
            self.status = "Over Limit"
        elif pct >= warning_pct:
            self.status = "Near Limit"
        else:
            self.status = "Within Limit"
        
        return self.status
    
    def add_expense(self, amount: float):
        self.current_spend += amount
        self.update_status()
    
    def to_dict(self):
        return{
            "store_id": self.store_id,
            "store_name": self.store_name,
            "catogery_name": self.catogery_name,
            "month": self.month,
            "monthly_limit": self.momthly_limit,
            "current_spend": self.current_spend,
            "status": self.status,
        }
        
    @classmethod
    
    def from_dict(cls, data: dict) -> "CategoryBudget":
        return cls(**data)
    
    def __repr__(self):
        return (
            f"CategoryBudget({self.store_id}, {self.category_name},"
            f"{self.current_spend}/ {self.monthly_limit}, {self.status})"
        )
        
        
class BudgetManager:
    
    def __init__(self, file_path: Path):
        self.file_path = Path(file_path)
        self.records: list[CategoryBudget] = []
        
    def load(self):
        with open(self.file_path, "r") as f:
            raw_data = json.load(f)
            
        self.records = [CategoryBudget.from_dict(row) for row in raw_data]
        
    def save(self):
        with open(self.file_path, "w") as f:
            json.dump([r.to_dict() for r in self.records], f, indent=2)
            
    def get_by_store(self, store_id: str):
        return [ r for r in self.records if r.store_id == store_id]
    
    def get_by_category(self, category_name: str):
        return [ r for r in self.records if r.catogery_name == category_name]
    
    def get_near_limit(self):
        return [ r for r in self.records if r.status in ("Near Limit", "Over Limit")]
    
    def total_spend(self):
        return sum(r.current_spend for r in self.records)
    
    def total_limit(self):
        return sum(r.monthly_limit for r in self. records)