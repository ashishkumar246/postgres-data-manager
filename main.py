from fastapi import FastAPI #class
from pydantic import BaseModel #used to define shape of incoming data #set of rules
from crud_app import registration, view_employees, add_employee, update_employee, delete_employee, login, view_registered_users
from typing import Optional #field can be skipped in request . fill only what you want to change . without optional full form must be filled . 
from auth import create_access_token, verify_token
from fastapi import Depends
#pip install python-jose . Helps create and verify token . 
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI() #object
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/") #decorator  "/" = url path 
def home():#normal python function
    return {"message": "API is working "}
#then we run uvicorn main:app --reload in 
# terminal . uvicorn starts server / main is the 
# file name / app is variable you created / --reload 
# auto restart when you code 

class RegisterUser(BaseModel):
    full_name: str
    email: str
    password: str
    confirm_password: str

@app.post("/register")
def register_user(user: RegisterUser):
    result = registration(
        user.full_name,
        user.email,
        user.password,
        user.confirm_password
    )
    return result

@app.get("/all_employees")
def get_employees(current_user: str = Depends(verify_token)):
    result = view_employees()
    return result



class EmployeeCreate(BaseModel):
    name: str
    email: str
    salary: int
    dept_id: str

@app.post("/add_employees")
def create_employee(employee: EmployeeCreate,current_user: str = Depends(verify_token)):
    result = add_employee(
        employee.name,
        employee.email,
        employee.salary,
        employee.dept_id
    )
    return result

class EmployeeUpdate(BaseModel):
    new_name: Optional[str] = None
    new_email: Optional[str] = None
    new_salary: Optional[int] = None
    new_dept_id: Optional[str] = None


@app.put("/employees/{email}")
def edit_employee(email: str, employee: EmployeeUpdate,current_user: str = Depends(verify_token)):
    result = update_employee(
        email,
        employee.new_name,
        employee.new_email,
        employee.new_salary,
        employee.new_dept_id
    )
    return result

@app.delete("/deleate_employees/{email}")
def remove_employee(email: str,current_user: str = Depends(verify_token)):
    result = delete_employee(email)
    return result

class LoginUser(BaseModel):
    email: str
    password: str

@app.post("/login")
def login_user(user: LoginUser):
    result = login(user.email, user.password)

    if result["success"] == True:
        token = create_access_token(data={"sub": user.email})

        return {
            "success": True,
            "message": "Login successful",
            "access_token": token,
            "token_type": "bearer"
        }

    return result

@app.get("/registered_users")
def get_registered_users(current_user: str = Depends(verify_token)):
    return view_registered_users()

# @app.get("/about")
# def about():
    # # return  {"message": "tHis is my second API "} #cury bracket because python dictionary 
# FastAPI auto converts python dictionaty - JSON 
