from fastapi import FastAPI,Header,HTTPException,Request,Response
from typing import Annotated
from pydantic import BaseModel
import httpx


api = FastAPI()

class User(BaseModel):
    username : str
    password : str


SERVICES = {
    "auth": "http://127.0.0.1:5001",
    "inventory": "http://127.0.0.1:5000"
}

@api.post("/api/auth/login")
async def auth(user : User):
    if user.username == "admin" and user.password == "adminsecret":
        return {"access_token":"GoodToGo","token_type":"bearer"}
    raise HTTPException(status_code=401,detail="Ahh Ya La'em")





@api.api_route("/proxy/{path:path}", methods=["GET","POST","PUT","DELETE"])
async def revers_proxy(request : Request , path : str):

    body = await request.body()
    
    prefix = path.split('/')[0] if '/' in path else path

    base = SERVICES[prefix]

    target_url = f"{base}/{path}"

    async with httpx.AsyncClient() as client :


        headers = dict(request.headers)
        if 'host' in headers:
            del headers['host']

        response = await client.request(
            method=request.method,
            url=target_url,
            content=body,
            params=request.query_params,
            headers=headers,
            timeout=10.0
        )

    return Response(
        content=response.content,
        status_code=response.status_code,
        headers=dict(response.headers)
    )
