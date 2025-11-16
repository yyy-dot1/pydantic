from pydantic import BaseModel
from typing import List

branch = {
    "branch_name" : "大阪",
    "staff": [
        {"number": "1","name":"佐藤","夜勤可能":True},
        {"number": 2,"name":"田中","夜勤可能":False},
        {"number": 3,"name":"山本","夜勤可能":True}
    ]
}

class Staff(BaseModel):
    number: int
    name : int
    夜勤可能 : bool

class Branch(BaseModel):
    branch_name : str
    staff : List[Staff]

model = Branch(**branch)

