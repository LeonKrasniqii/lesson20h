from fastapi import FastAPI

app = FastAPI()

# Example route returning JSON
@app.get("/")
def home():
    return {
        "name": "Alice",
        "age": 25,
        "is_student": False,
        "skills": ["Python", "FastAPI", "SQL"]
    }

# Route with a path parameter
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {
        "id": user_id,
        "name": "Alice",
        "age": 25
    }
