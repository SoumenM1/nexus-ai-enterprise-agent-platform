# API guide
All endpoints are prefixed `/api/v1`. Auth endpoints register/login return JWT. Use `Authorization: Bearer TOKEN` on protected endpoints. Upload uses multipart field `file`. Chat JSON: `{ "message":"...", "conversation_id":null, "use_knowledge":true }`. See `/docs` for interactive OpenAPI.
