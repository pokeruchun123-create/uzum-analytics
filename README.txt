UZUM ANALYTICS BACKEND - FIRST CONNECTION

1) Deploy this backend folder to a Python hosting service.
2) In the hosting dashboard, add environment variables:
   UZUM_API_BASE=https://api-seller.uzum.uz
   UZUM_SHOPS_PATH=/v1/shops
   UZUM_API_TOKEN=<your new API key>
   UZUM_AUTH_HEADER and UZUM_AUTH_PREFIX must match the exact authentication
   scheme that worked in Swagger. Do not guess these values.
3) Open https://YOUR-BACKEND/health. It should return {"status":"ok",...}
4) Open https://YOUR-BACKEND/api/shops. It should return your shop list.

IMPORTANT:
- Never put the API key in frontend files, Chrome, GitHub, or chat.
- This package includes a backend proxy starter for the shops endpoint only.
- Product/order/profit endpoints are NOT yet integrated.
- Before production, restrict CORS allow_origins in main.py to your frontend domain.
- If Swagger's successful request used a custom header or a non-Bearer token format,
  set UZUM_AUTH_HEADER and UZUM_AUTH_PREFIX to the same scheme.
