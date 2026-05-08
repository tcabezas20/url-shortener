from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel

from database import SessionLocal, engine, Base
from models import URL

# crea tablas en RDS si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI()

# esquema JSON
class URLRequest(BaseModel):
    url: str


# -------------------------
# POST: acortar URL
# -------------------------
@app.post("/shorten")
def shorten_url(data: URLRequest):

    db = SessionLocal()

    new_url = URL(url=data.url)

    db.add(new_url)
    db.commit()
    db.refresh(new_url)

    short_url = f"http://creacion:8000/{new_url.id}"

    return {
        "id": new_url.id,
        "short_url": short_url
    }


# -------------------------
# GET: redirección
# -------------------------
@app.get("/all")
def get_all():
    db = SessionLocal()
    return db.query(URL).all()


@app.get("/{id}")
def redirect_url(id: int):
    db = SessionLocal()

    url_data = db.query(URL).filter(URL.id == id).first()

    if not url_data:
        raise HTTPException(status_code=404, detail="URL no encontrada")

    return RedirectResponse(url=url_data.url)