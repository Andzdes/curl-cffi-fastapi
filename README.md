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

## Network Configuration

By default, `docker-compose.yml` uses an external network named `gateway-net`. 
- **If you use a reverse proxy or n8n**: Change `gateway-net` to the name of your shared Docker network.
- **If you run this standalone**: Remove the `networks` block from `docker-compose.yml` and uncomment the `ports` block to access it via `localhost:8000`.
