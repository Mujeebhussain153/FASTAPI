from fastapi import FastAPI, HTTPException
from http import HTTPStatus
import uvicorn


app = FastAPI()


@app.get("/name/{first_name}/{last_name}")
def name_concatenation(first_name: str, last_name:str):
    try:
        if not first_name or not last_name:
            return HTTPException(HTTPStatus.BAD_REQUEST, detail="Please provide both First Name and Last Name")
        return {
            "full_name": first_name+" "+last_name
        }
    except Exception as e:
        print(e)
        return
    
if __name__ == "__main__":
    uvicorn.run("ex_two:app", reload=True)