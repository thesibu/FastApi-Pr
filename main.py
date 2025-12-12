from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from auth.database import users_collection
from auth.hashing import hash_password, verify_password
from auth.jwt_handler import create_token, verify_token

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


# ----------- HTML ROUTES ------------

@app.get("/", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


@app.get("/signup", response_class=HTMLResponse)
def signup_page(request: Request):
    return templates.TemplateResponse("signup.html", {"request": request})


# ----------- API ROUTES ------------

@app.post("/api/signup")
def signup(email: str = Form(...), password: str = Form(...)):
    if users_collection.find_one({"email": email}):
        return JSONResponse({"message": "User already exists"}, status_code=400)

    hashed = hash_password(password)
    users_collection.insert_one({"email": email, "password": hashed})
    return {"message": "Signup successful"}


@app.post("/api/login")
def login(email: str = Form(...), password: str = Form(...)):
    user = users_collection.find_one({"email": email})
    if not user or not verify_password(password, user["password"]):
        return JSONResponse({"message": "Invalid credentials"}, status_code=400)

    token = create_token(email)
    return {"message": "Login successful", "token": token}


@app.get("/api/protected")
def protected(token: str):
    data = verify_token(token)
    if not data:
        return JSONResponse({"message": "Invalid or expired token"}, status_code=401)
    return {"message": f"Hello {data['email']}, you are logged in!"}


@app.get("/api/logout")
def logout():
    return {"message": "Logged out successfully"}
