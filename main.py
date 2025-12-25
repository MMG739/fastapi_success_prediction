from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from pydantic import BaseModel
import csv
import io

app = FastAPI()

class StudentData(BaseModel):
    id: int
    age: int
    heures_etude: int
    motivation: int

@app.get("/")
def home():
    return FileResponse("templates/index.html")

@app.post("/predict")
def predict(data: StudentData):
    score = (data.heures_etude * 0.6) + (data.motivation * 2)
    success = score > 12
    return {
        "id": data.id,
        "score": round(score, 2),
        "success": "Success" if success else "At Risk",
        "advice": "Keep up the good work!" if success else "Try to increase study hours and motivation"

    }

@app.post("/upload-csv")
async def upload_csv(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        text = contents.decode('utf-8')
        lines = [line.strip('"') for line in text.strip().split('\n')]
        
        reader = csv.DictReader(io.StringIO('\n'.join(lines)))
        
        results = []
        for row in reader:
            score = (int(row['heures_etude']) * 0.6) + (int(row['motivation']) * 2)
            success = score > 12
            results.append({
                "id": int(row['id']),
                "score": round(score, 2),
                "success": "Success" if success else "At Risk"
            })
        
        success_count = sum(1 for r in results if r['success'] == "Success")
        
        return {
            "results": results,
            "total": len(results),
            "success": success_count,
            "failed": len(results) - success_count
        }
    except Exception as e:
        return {"error": str(e)}


