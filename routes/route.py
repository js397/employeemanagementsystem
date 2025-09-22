from fastapi import HTTPException, APIRouter
from bson import ObjectId
from models.schemadef import AddEmployeeModel,UpdateEmployeeModel
from database.mongodb import collection

router = APIRouter()

#serialization: convert MongoDB document(BSON, type like ObjectID) into JSON, since FastAPI only understand JSON-serializable type
#convert one employee to JSON-safe dict
def individual_serial(employee) -> dict:
   return{
      "employee_id":str(employee["employee_id"]),
      "name":employee["name"],
      "age":employee["age"],
      "department ": employee["department"],
   }
#packaging multiple employees into list of JSON-safe dict
def list_serial(employees) -> list:
   return [individual_serial(employee) for employee in employees] #apply individual serialization to every employee in the list

#MongoDB driver using motor is asynchronous (async+await allow API to handle many requests in parallel without being slow down by database calls)
#get all the employee
@router.get("/",response_model=list)
async def get_employees():
   employees = []
   async for employee in collection.find({},{"_id":0}):
      employees.append(employee)
   return list_serial(employees)

#create employee
@router.post("/",response_model=dict)
async def create_employee(employee:AddEmployeeModel):
   #check if the newly input employee id are duplicated or not
   if await collection.find_one({"employee_id": employee.employee_id}):
      raise HTTPException(status_code=400, detail="Employee ID already exists")
   
   await collection.insert_one(employee.dict())
   return individual_serial(employee.dict())

#update employee
@router.put("/{employee_id}",response_model=dict)
async def update_employee(employee_id: str, employee_data: UpdateEmployeeModel):
   #go through every key-value pair and filter out None values
   update_data = {k: v for k,v in employee_data.dict().items() if v is not None}

   if not update_data:
      raise HTTPException(status_code=400,detail="No fields to update")
   
   result = await collection.update_one(
      {"employee_id": employee_id}, {"$set": update_data} #update only the specified field
   )

   if result.matched_count == 0:
      raise HTTPException(status_code=404, detail="Employee Not Found")
  
   employee = await collection.find_one({"employee_id": employee_id}, {"_id":0})#hide the MongoDB's internal _id
   return individual_serial(employee)

#delete employee
@router.delete("/{employee_id}",response_model=dict)
async def delete_employee(employee_id:str):
   result = await collection.delete_one({"employee_id": employee_id})

   if result.deleted_count == 0:
      raise HTTPException(status_code=400,detail="Employee Not Found")
   
   return {"Status": "Employee Deleted Successfully"}