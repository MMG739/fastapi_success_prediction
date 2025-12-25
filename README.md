# FastAPI Success Prediction

Simple FastAPI app that predicts student success from study hours and motivation.

Formula: score = 0.6 × heures_etude + 2 × motivation; success if score > 12.

## Files
- main.py — FastAPI app (endpoints: /, /predict, /upload-csv)
- templates/index.html — homepage served by GET /
- dataset_etudiant - Sheet1.csv — sample CSV to test `/upload-csv`

## Requirements
- Python 3.10+
- Install dependencies:
  ```bash
  pip install fastapi uvicorn pydantic python-multipart
  ```

## Run
Start the server from the terminal:
```bash
uvicorn main:app --reload
```
Open http://localhost:8000/ (serves templates/index.html).

## API

### POST /predict
JSON body:
```json
{
  "id": 1,
  "age": 20,
  "heures_etude": 10,
  "motivation": 5
}
```
Response example:
```json
{
  "id": 1,
  "score": 16.0,
  "success": "Success",
  "advice": "Keep up the good work!"
}
```

### POST /upload-csv
Multipart form file with headers: id, age, heures_etude, motivation

Example cURL:
```bash
curl -F "file=@dataset_etudiant - Sheet1.csv" http://localhost:8000/upload-csv
```

## Notes
- The CSV upload endpoint strips wrapping quotes and computes per-row scores.
- Success threshold: score > 12.
