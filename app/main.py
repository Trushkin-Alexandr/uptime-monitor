from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Site
from app.schemas import SiteCreate, SiteRead


Base.metadata.create_all(engine)
app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/sites", status_code=201, response_model=SiteRead)
def create_site(site: SiteCreate, db: Session = Depends(get_db)):
    new_site = Site(**site.model_dump())
    db.add(new_site)
    db.commit()
    db.refresh(new_site)
    return new_site


@app.get("/sites", response_model=list[SiteRead])
def list_sites(db: Session = Depends(get_db)):
    return db.scalars(select(Site)).all()


@app.delete("/sites/{site_id}", status_code=204)
def delete_site(site_id: int, db: Session = Depends(get_db)):
    site = db.get(Site, site_id)
    if not site:
        raise HTTPException(status_code=404, detail="Такой сайт не найден")
    db.delete(site)
    db.commit()
