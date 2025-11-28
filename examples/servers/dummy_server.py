import os, random, json
from datetime import datetime
from time import sleep

from pydantic import BaseModel
from fastapi import FastAPI, APIRouter, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.websockets import WebSocket, WebSocketDisconnect

# Define the input data model
class DummyInput(BaseModel):
    dummy_text: str
    dummy_request_id: int
    dummy_request_timestamp: str

# Define the out response model
class DummyResponse(BaseModel):
    dummy_text: str
    dummy_response_timestamp: str
    dummy_response_id: int

# Create the FastAPI app and router
app = FastAPI()
router = APIRouter()

app.add_middleware(CORSMiddleware, 
                   allow_origins=["*"])


@router.post("/chat/", response_model=DummyResponse)
def chat(input: DummyInput):
    
    input_data = [[
        input.dummy_text, 
        input.dummy_request_id,
        input.dummy_request_timestamp,
    ]]
    random_time = random.randint(1, 20)
    sleep(random_time)

    response = DummyResponse(
        dummy_text=f"Random time: {random_time}", 
        dummy_response_timestamp=datetime.now().isoformat(), 
        dummy_response_id=random.randint(1, 1000)
        )

    return response

app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    host = "0.0.0.0"
    port = 8000
    uvicorn.run(app, host=host, port=port)