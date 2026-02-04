from fastapi import FastAPI,HTTPException,Depends
from fastapi.security import APIKeyHeader
from fastapi.middleware.cors import CORSMiddleware
from src.helpers.config import APP_NAME,VERSION,SECRET_API_KEY
from src.controllers.NLPTrainer import NLPTrainer
from src.models.request import  TrainingData,TesstingData,QueryText
from src.models.response import StatusObject,PredictionObject,PredictionsObject



# Intialize an app and Trainer 
trainer = NLPTrainer()
app = FastAPI(title=APP_NAME,version=VERSION)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Authorization
api_key_header= APIKeyHeader(name='X-API-Key')
async def verify_api_key(api_key:str=Depends(api_key_header)):
    if api_key_header !=SECRET_API_KEY:
        raise HTTPException(status_code=403,detail="You are not authorized to use this API")
    return api_key

# Healthy
@app.get('/',tags=['Healthy'],description="Healthy Check")
async def home(api_key:str=Depends(verify_api_key)):
    return{
        "app name":APP_NAME,
        "version":VERSION
    }
    
# Status
@app.get("/status",tags=["Status"],description="Get current status of the system")
def get_status(api_key:str=Depends(verify_api_key)):
    status = trainer.get_Status()
    return StatusObject(**status)

# Training 
@app.post("/train",tags=["Training"],description="Training a new model")
def train(training_data: TrainingData,api_key:str=Depends(verify_api_key)):
    try:
        trainer.train(texts=training_data.texts,labels=training_data.labels)
        status=trainer.get_status()
        return StatusObject(**status)
    except Exception as e:
        raise HTTPException(status_code=503,detail=str(e))
    
# Prediction 
@app.post("/predict",tags=["Prediction"],description="Predict a single input")
def predict(query_text: TrainingData,api_key:str=Depends(verify_api_key)):
    try:
        prediction=trainer.predict(texts=[query_text.text])[0]
        return PredictionObject(**prediction)
    except Exception as e:
        raise HTTPException(status_code=503,detail=str(e))