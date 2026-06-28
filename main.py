from fastapi import FastAPI

app = FastAPI()

students = [
    {
        "id": 1,
        "name": "Binh",
        "course": "Python"
    },
    {
        "id": 2,
        "name": "An",
        "course": "Java"
    },
    {
        "id": 3,
        "name": "Cuong",
        "course": "FastAPI"
    }
]

@app.get("/students")
def get_students():
    return students