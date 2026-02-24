from fastapi import FastAPI

app = FastAPI(title='HealthAgent API')

@app.get('/extract')
def extract_parameters():
    return {'status': 'extracting medical parameters'}
