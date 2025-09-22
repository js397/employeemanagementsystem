from pydantic import BaseModel, Field
from typing import Optional

#schema for adding new employee
class AddEmployeeModel(BaseModel):
  employee_id:str
  name:str
  age:int = Field(None,gt=18,lt=60)#to ensure no negative age and not exceed certain age
  department:str

#schema for updating employee
class UpdateEmployeeModel(BaseModel):
  name:Optional[str]
  age:Optional[int] = Field(None,gt=18,lt=60)
  department:Optional[str]
  #allowing the user to update the information they desired to update only, as sometimes only want to change one or two fields
  #without optional, FastAPI will force the user to send all fields every time they want to update