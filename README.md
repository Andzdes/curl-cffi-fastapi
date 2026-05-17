# curl-cffi-fastapi

FastAPI microservice wrapping `curl_cffi` for TLS/JA3 fingerprint spoofing. 
Designed for internal use in n8n or similar orchestrators.

## Deploy

```bash
docker compose up -d --build
```

## Usage

```json
POST /proxy
{
  "url": "https://example.com/api",
  "method": "GET",
  "impersonate": "chrome120"
}
```

*Note: The endpoint lacks built-in authentication. Use within a secure internal Docker network.*
