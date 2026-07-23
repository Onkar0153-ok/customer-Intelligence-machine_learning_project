from pydantic import BaseModel

class CustomerInput(BaseModel):
    Age: int
    Income: float
    total_spending: int
    Total_purchases: int
    Children: int