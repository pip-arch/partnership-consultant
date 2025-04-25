from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

# Initialize FastAPI application
app = FastAPI(
    title="Partnership Consultant AI Agent",
    description="API for Partnership Consultant AI Agent",
    version="0.1.0",
)

# Configure CORS
origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to the Partnership Consultant AI Agent API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# Import and include API routers here
# from src.backend.api.routers import conversation, knowledge, auth
# app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
# app.include_router(conversation.router, prefix="/conversation", tags=["Conversation"])
# app.include_router(knowledge.router, prefix="/knowledge", tags=["Knowledge"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True) 