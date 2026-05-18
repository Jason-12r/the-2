class BackendAgent:
                def run(self, architecture):
                    print("[BackendAgent] 自动生成后端代码...")
                    return '''
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "running"}
'''