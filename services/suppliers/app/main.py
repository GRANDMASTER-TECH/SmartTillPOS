from fastapi import FastAPI# Service: Suppliers Service
# Date: 29 November 2026

app = FastAPI(
    title="Suppliers Service",
    description="API for managing suppliers, purchase orders, goods receipts and supplier invoices",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to the Suppliers Service",
        "service": "Suppliers Service",
        "status": "running"
    }