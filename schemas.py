from pydantic import BaseModel, ValidationError, Field
class ExtractedExpense(BaseModel):
    item:str = Field(min_length=1)
    amount:float = Field(gt=0)
    category:str= Field(min_length=1)