from fastapi import FastAPI
from datetime import datetime, UTC
import uvicorn

app = FastAPI()


@app.get("/health")
def health():
    try:
        return {"errors": "db Involved"}
    except Exception as e:
        print(e)
        return
    
@app.get("/info")
def health():
    try:
        return {
            "version": "1.0.1",
            "time": datetime.now(tz=UTC),
            "user": "Mujeeb Hussain"
        }
    except Exception as e:
        print(e)
        return
    
if __name__ == "__main__":
    uvicorn.run("ex_one:app", reload=True)