from fastapi import FastAPI, status
from pydantic import BaseModel
from itertools import count

app = FastAPI()

site_ids = count(start=1, step=1)
sites = []


class SiteCreate(BaseModel):
    url: str
    name: str


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/sites", status_code=201)
async def create_site(site: SiteCreate):
    result = {"id": next(site_ids), **site.model_dump()}
    sites.append(result)
    return result


@app.get("/sites")
async def list_sites():
    return sites
