# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/")
# def read_root():
#     return {"message": "Hello from the CI/CD Pipeline v1!"}

# @app.get("/status")
# def read_status():
#     return {"status": "Running smoothly"}




from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Deployed via VS Code & GitHub Actions!-trying prod pipeline"}

@app.get("/health")
def health_check():
    return {"status": "active", "service": "User API"}