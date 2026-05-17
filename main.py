from fastapi import FastAPI, HTTPException, Request, Response
from pydantic import BaseModel
from typing import Optional, Dict, Union
from curl_cffi.requests import AsyncSession

app = FastAPI(title="curl-cffi-fastapi")

class ProxyRequest(BaseModel):
    url: str
    method: str = "GET"
    headers: Optional[Dict[str, str]] = None
    cookies: Optional[Dict[str, str]] = None
    data: Optional[Union[str, dict]] = None
    impersonate: str = "chrome120"
    timeout: int = 30
    proxy: Optional[str] = None  # e.g., http://user:pass@host:port

@app.post("/proxy")
async def proxy_endpoint(req: ProxyRequest):
    proxies = {"http": req.proxy, "https": req.proxy} if req.proxy else None
    
    try:
        async with AsyncSession(impersonate=req.impersonate, proxies=proxies, timeout=req.timeout) as session:
            # Send request using curl_cffi
            response = await session.request(
                method=req.method,
                url=req.url,
                headers=req.headers,
                cookies=req.cookies,
                data=req.data if isinstance(req.data, str) else None,
                json=req.data if isinstance(req.data, dict) else None,
            )
            
            # Filter hop-by-hop headers to prevent FastAPI/uvicorn errors
            excluded_headers = {"content-encoding", "content-length", "transfer-encoding", "connection"}
            headers = {
                k: v for k, v in response.headers.items()
                if k.lower() not in excluded_headers
            }
            
            return Response(
                content=response.content,
                status_code=response.status_code,
                headers=headers
            )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
