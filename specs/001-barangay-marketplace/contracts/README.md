# API Contracts: PAMABA Barangay Marketplace

**Feature**: 001-barangay-marketplace  
**Format**: OpenAPI 3.0.3  
**Base URL**: `http://localhost/api` (development)

## Contract Files

1. **auth.openapi.yaml** - Authentication (register, login, logout, session check)
2. **products.openapi.yaml** - Product listings (CRUD operations, search, filtering)
3. **requests.openapi.yaml** - Buyer requests (create, list, respond)
4. **messages.openapi.yaml** - Direct messaging (conversations, send, read status)
5. **announcements.openapi.yaml** - Admin broadcasts (create, list, target audiences)
6. **categories.openapi.yaml** - Category management (admin CRUD)

## Common Patterns

### Authentication

All endpoints except `/auth/register`, `/auth/login`, and public browse endpoints require session authentication via `PAMABA_SESSION` cookie.

```http
Cookie: PAMABA_SESSION=abc123xyz
```

### Response Format

All responses follow consistent structure:

**Success** (2xx):

```json
{
  "success": true,
  "data": {
    /* resource */
  },
  "message": "Operation successful"
}
```

**Error** (4xx, 5xx):

```json
{
  "success": false,
  "error": "Error message description"
}
```

### HTTP Status Codes

- `200 OK`: Successful GET, PUT, DELETE
- `201 Created`: Successful POST (resource created)
- `400 Bad Request`: Validation errors, malformed input
- `401 Unauthorized`: Missing/invalid session, not authenticated
- `403 Forbidden`: Authenticated but insufficient permissions
- `404 Not Found`: Resource doesn't exist
- `409 Conflict`: Duplicate resource (username, email taken)
- `500 Internal Server Error`: Server-side error (log and report)

### Pagination

List endpoints support pagination via query parameters:

```http
GET /api/products?page=1&limit=20
```

Response includes metadata:

```json
{
  "success": true,
  "data": [
    /* items */
  ],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 150,
    "totalPages": 8
  }
}
```

### Filtering & Search

Endpoints support filtering via query params:

```http
GET /api/products?category=2&status=active&search=tilapia
```

### File Uploads

Use `multipart/form-data` for file uploads (product images, ID documents):

```http
POST /api/products
Content-Type: multipart/form-data

name=Tilapia&price=150&unit=kg&quantity=20&image=@photo.jpg
```

**Validation**:

- Max size: 5MB
- Allowed types: JPEG, PNG
- Server generates 3 sizes (thumbnail, medium, full) per research.md

### CORS Configuration

Development server (Vite port 5173) allowed:

```php
header('Access-Control-Allow-Origin: http://localhost:5173');
header('Access-Control-Allow-Credentials: true');
header('Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');
```

## Testing Contracts

### Using Swagger UI

1. Install Swagger UI locally or use online editor: https://editor.swagger.io/
2. Load contract YAML file
3. Configure server URL to `http://localhost/api`
4. Test endpoints with "Try it out" feature

### Using cURL

```bash
# Register new user
curl -X POST http://localhost/api/auth/register \
  -F "username=test_farmer" \
  -F "email=test@example.com" \
  -F "password=password123" \
  -F "role=farmer" \
  -F "id_document=@id.jpg"

# Login (captures cookie)
curl -X POST http://localhost/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"test_farmer","password":"password123"}' \
  -c cookies.txt

# Create product (uses saved cookie)
curl -X POST http://localhost/api/products \
  -b cookies.txt \
  -F "name=Fresh Tilapia" \
  -F "category_id=2" \
  -F "price=150" \
  -F "unit=kg" \
  -F "stock_quantity=20" \
  -F "image=@tilapia.jpg"
```

### Using Postman

1. Import OpenAPI YAML files as Postman collections
2. Set environment variable `baseUrl` to `http://localhost/api`
3. Enable "Automatically follow redirects" and "Send cookies"
4. Test authentication flow, then use session for subsequent requests

## Validation Rules Summary

| Field           | Rules                                 | Example                    |
| --------------- | ------------------------------------- | -------------------------- |
| username        | 3-50 chars, alphanumeric + underscore | `juan_farmer`              |
| email           | Valid RFC 5322 format                 | `juan@example.com`         |
| password        | Min 8 characters                      | `SecurePass123!`           |
| product name    | 3-100 chars                           | `Fresh Tilapia`            |
| price           | Positive decimal, max 999999.99       | `150.50`                   |
| image file      | JPEG/PNG, max 5MB                     | `product.jpg`              |
| message content | 1-1000 chars                          | `Is this still available?` |

## Security Considerations

1. **Session Security**: HttpOnly, Secure (production), SameSite=Strict
2. **Password Hashing**: PHP `password_hash()` with bcrypt (cost 10)
3. **SQL Injection Prevention**: PDO prepared statements for all queries
4. **XSS Prevention**: Sanitize message content, HTML entity encoding
5. **File Upload Validation**: Check MIME type, file extension, magic bytes
6. **Rate Limiting**: Consider implementing for login (5 attempts/15min)
7. **CSRF Protection**: SameSite=Strict cookies provide baseline protection

## Next Steps

1. **Implementation**: PHP backend files in `/backend/api/` implement these contracts
2. **Frontend Integration**: TypeScript services in `/frontend/src/services/` consume these APIs
3. **Testing**: Manual testing with Postman/cURL, optional PHPUnit integration tests
4. **Documentation**: Generate HTML docs from OpenAPI using Redoc or Stoplight

## Contract Maintenance

- **Version**: Increment version in `info.version` for breaking changes
- **Breaking Changes**: Require new endpoint paths (e.g., `/api/v2/products`)
- **Non-Breaking Changes**: Add optional fields, new endpoints (backward compatible)
- **Deprecation**: Mark deprecated endpoints with `deprecated: true` in OpenAPI
