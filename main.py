
from fastapi import FastAPI, HTTPException
from models import SignupRequest, SignupResponse, Data, LoginRequest, LoginResponse
from database import users_collection
from utils.security import hash_password, verify_password
from utils.jwt import create_access_token

#API name is app and it is an instance of FastAPI class
app=FastAPI()

@app.post("/api/v1/signup", response_model=SignupResponse, status_code=201)
def SignUp(request : SignupRequest):
     
     #check email already exists
     existing_user = users_collection.find_one({"email": request.email})
     existing_user = users_collection.find_one({"mobile": request.mobile})

     if existing_user:
         raise HTTPException(status_code=400, detail="Email or mobile already exists") 
     try :
         users_data = request.model_dump()
         users_data["password"] = hash_password(request.password)
         users_collection.insert_one(users_data)
    
         return SignupResponse (message="User created successfully" ,data = {
            "Name": request.name,
            "email": request.email,
            "Mobile": request.mobile})
    
     except Exception as e:
         raise HTTPException (status_code=500, detail="Something went wrong")
     
@app.post("/api/v1/login", response_model=LoginResponse)
def Login(request : LoginRequest):
    existing_user = users_collection.find_one({"email": request.email})
    if not existing_user:
        raise HTTPException(status_code=400, detail="Invalid Email ")
    
    #verify password
    if not verify_password(request.password, existing_user["password"]):
        raise HTTPException(status_code=400, detail="Invalid Password")
    
    # Create access token
    access_token = create_access_token(data=Data(email=existing_user["email"] , mobile=existing_user["mobile"] , name=existing_user["name"]))
    
    return LoginResponse(message="Login successful", access_token=access_token)
     
