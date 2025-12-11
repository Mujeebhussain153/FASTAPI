from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from http import HTTPStatus

class Name(BaseModel):
    first_name: str
    last_name: str

app = FastAPI()

@app.post("/name")
def concatenate_name(name:Name):
    try:
        if not name.first_name or not name.last_name:
            return HTTPException(HTTPStatus.BAD_REQUEST, detail="Provide Both First and Last Names")
        return {
            "full_name": name.first_name+ " "+name.last_name
        }
    except Exception as e:
        return HTTPException(HTTPStatus.INTERNAL_SERVER_ERROR, detail="Unable to concatenate the Name")
