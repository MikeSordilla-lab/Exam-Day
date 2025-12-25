# Quickstart Guide: PAMABA Barangay Marketplace

**Feature Branch**: `001-barangay-marketplace`  
**Date**: 2025-12-25  
**Purpose**: Get the PAMABA platform running locally in under 15 minutes

## Prerequisites

Before starting, ensure you have:

- **XAMPP** (includes Apache, PHP 8+, MySQL) - [Download](https://www.apachefriends.org/)
- **Node.js 18+** and npm - [Download](https://nodejs.org/)
- **Git** - [Download](https://git-scm.com/)
- A code editor (VS Code recommended)

**System Requirements**:
- Windows 10/11, macOS, or Linux
- 4GB RAM minimum
- 2GB free disk space

---

## Step 1: Install XAMPP

1. Download XAMPP for your operating system
2. Run installer, accept defaults
3. **Windows**: Install to `C:\xampp\`
4. **Mac**: Install to `/Applications/XAMPP/`
5. Launch XAMPP Control Panel
6. Start **Apache** and **MySQL** services

**Verify**:
- Apache running on port 80
- MySQL running on port 3306
- Visit http://localhost/ → Should see XAMPP dashboard

---

## Step 2: Clone Repository

```bash
# Navigate to XAMPP htdocs directory
cd C:/xampp/htdocs/  # Windows
# OR
cd /Applications/XAMPP/htdocs/  # Mac

# Clone repository
git clone <repository-url> pamaba-app
cd pamaba-app

# Checkout feature branch
git checkout 001-barangay-marketplace
```

**Expected structure**:
```
C:/xampp/htdocs/pamaba-app/
├── backend/
├── frontend/
└── specs/
```

---

## Step 3: Setup Database

1. **Open phpMyAdmin**: http://localhost/phpmyadmin/
2. **Create database**:
   - Click "New" in left sidebar
   - Database name: `pamaba`
   - Collation: `utf8mb4_unicode_ci`
   - Click "Create"

3. **Import schema**:
   ```sql
   USE pamaba;
   SOURCE C:/xampp/htdocs/pamaba-app/backend/database/schema.sql;
   ```
   
   **Alternative** (via phpMyAdmin):
   - Select `pamaba` database
   - Click "Import" tab
   - Choose file: `backend/database/schema.sql`
   - Click "Go"

4. **Verify tables created**:
   - Should see 8 tables: users, products, categories, requests, messages, announcements, pickup_points, price_board
   - Categories table should have 5 seed rows

---

## Step 4: Configure Backend

1. **Copy environment file**:
   ```bash
   cd backend/
   cp .env.example .env
   ```

2. **Edit `.env` file** (backend/.env):
   ```ini
   # Database Configuration
   DB_HOST=localhost
   DB_USER=root
   DB_PASS=
   DB_NAME=pamaba

   # SMTP Configuration (Gmail example)
   SMTP_HOST=smtp.gmail.com
   SMTP_PORT=587
   SMTP_USER=your-email@gmail.com
   SMTP_PASS=your-app-password-here
   SMTP_FROM=noreply@pamaba.local

   # Environment
   APP_ENV=development
   APP_URL=http://localhost
   FRONTEND_URL=http://localhost:5173

   # Session Configuration
   SESSION_TIMEOUT=1800  # 30 minutes
   ```

3. **SMTP Setup (Gmail)**:
   - Go to Google Account settings → Security
   - Enable 2-Step Verification
   - Create App Password: https://myaccount.google.com/apppasswords
   - Copy 16-character password to `SMTP_PASS`

4. **Verify Apache configuration**:
   - Ensure `backend/` directory is accessible
   - Check `.htaccess` file exists in `backend/api/`
   - Test: http://localhost/pamaba-app/backend/api/health.php → Should return JSON

---

## Step 5: Setup Frontend

1. **Navigate to frontend**:
   ```bash
   cd ../frontend/  # From backend/
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```
   
   **Expected packages**:
   - React 18, React Router DOM
   - TypeScript
   - Vite
   - Tailwind CSS
   - Axios
   - Framer Motion
   - Lucide React

3. **Copy environment file**:
   ```bash
   cp .env.example .env
   ```

4. **Edit `.env` file** (frontend/.env):
   ```ini
   VITE_API_URL=http://localhost/pamaba-app/backend/api
   VITE_UPLOADS_URL=http://localhost/pamaba-app/backend/uploads
   ```

5. **Start development server**:
   ```bash
   npm run dev
   ```
   
   **Expected output**:
   ```
   VITE v5.x ready in 300 ms
   ➜  Local:   http://localhost:5173/
   ➜  Network: use --host to expose
   ```

---

## Step 6: Create Test Users

1. **Create admin user** (via SQL):
   ```sql
   INSERT INTO users (username, email, password_hash, role, is_verified) 
   VALUES (
     'admin', 
     'admin@pamaba.local', 
     '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi',  -- password: "password"
     'admin', 
     TRUE
   );
   ```

2. **Create test farmer** (via registration UI):
   - Visit http://localhost:5173/register
   - Username: `test_farmer`
   - Email: `farmer@example.com`
   - Password: `password123`
   - Role: Farmer
   - Upload sample ID photo (any JPEG <5MB)
   - Submit → Account pending verification

3. **Verify farmer** (admin action):
   - Login as admin (username: `admin`, password: `password`)
   - Navigate to Admin Panel
   - Find `test_farmer` in pending users
   - Click "Verify" → Farmer can now list products

---

## Step 7: Verify Installation

**Test Checklist**:

- [ ] Backend health check: http://localhost/pamaba-app/backend/api/health.php returns `{"status":"ok"}`
- [ ] Frontend loads: http://localhost:5173/ shows homepage with product feed
- [ ] Admin login works: http://localhost:5173/login with admin/password
- [ ] Database connection: Admin panel shows pending users
- [ ] Image uploads: Create test product with photo (farmer account)
- [ ] Messaging: Send message from buyer to farmer
- [ ] Email (optional): Check SMTP logs for verification email

**Common Issues**:

1. **"Access Denied" on phpMyAdmin**:
   - Reset MySQL root password via XAMPP Security settings
   - Update `DB_PASS` in backend/.env

2. **"CORS Error" in browser console**:
   - Check `FRONTEND_URL` in backend/.env matches Vite URL (http://localhost:5173)
   - Verify CORS headers in backend/api/cors.php

3. **"Image upload failed"**:
   - Check `backend/uploads/` directory exists
   - Set permissions: `chmod 755 backend/uploads/` (Mac/Linux)
   - Windows: Right-click → Properties → Security → Allow write access

4. **"Session not found" on API calls**:
   - Verify cookies enabled in browser
   - Check session files in `C:/xampp/tmp/` (Windows) or `/tmp/` (Mac/Linux)
   - Ensure `session.cookie_samesite = "Strict"` in php.ini

---

## Step 8: Sample Data (Optional)

To test with realistic data:

```bash
# Import sample products, requests, messages
mysql -u root -p pamaba < backend/database/sample_data.sql
```

**Sample data includes**:
- 5 farmers with verified accounts
- 20 products (vegetables, seafood, rice)
- 5 buyer requests
- 10 message conversations
- 3 announcements

**Admin credentials**:
- Username: `admin`
- Password: `password` (change in production!)

**Test farmer**:
- Username: `maria_santos`
- Password: `password123`

**Test buyer**:
- Username: `juan_cruz`
- Password: `password123`

---

## Daily Development Workflow

1. **Start services**:
   ```bash
   # Start XAMPP (Apache + MySQL) via Control Panel
   # Start frontend dev server
   cd frontend/
   npm run dev
   ```

2. **Access application**:
   - Frontend: http://localhost:5173/
   - Backend API: http://localhost/pamaba-app/backend/api/
   - phpMyAdmin: http://localhost/phpmyadmin/

3. **Check logs**:
   - Backend errors: `backend/logs/error.log`
   - Apache errors: `C:/xampp/apache/logs/error.log`
   - MySQL errors: `C:/xampp/mysql/data/*.err`
   - Frontend console: Browser DevTools (F12)

4. **Database backups** (before major changes):
   ```bash
   mysqldump -u root -p pamaba > backups/pamaba_$(date +%Y%m%d).sql
   ```

---

## Production Deployment (Future)

**Backend** (Shared Hosting):
1. Upload `backend/` directory via FTP
2. Create MySQL database on hosting cPanel
3. Import schema.sql
4. Update `.env` with production credentials
5. Enable HTTPS (Let's Encrypt)
6. Set `APP_ENV=production` in .env

**Frontend** (Netlify/Vercel):
1. Connect GitHub repository
2. Build command: `npm run build`
3. Publish directory: `dist`
4. Environment variables: `VITE_API_URL` pointing to production backend
5. Deploy → Frontend served via CDN

**Security checklist**:
- [ ] Change default admin password
- [ ] Enable HTTPS (both frontend and backend)
- [ ] Update CORS to allow only production frontend domain
- [ ] Set `session.cookie_secure = true` in php.ini
- [ ] Configure SMTP credentials (production Gmail or Mailgun)
- [ ] Set up daily database backups (cron job)

---

## Troubleshooting

### Backend Issues

**Symptom**: "Cannot connect to database"  
**Solution**:
```bash
# Verify MySQL running
mysql -u root -p -e "SELECT 1;"

# Check credentials in backend/.env
# Recreate database if needed
```

**Symptom**: "File upload failed"  
**Solution**:
```bash
# Check directory permissions
ls -la backend/uploads/

# Create missing directories
mkdir -p backend/uploads/products backend/uploads/ids

# Set permissions (Mac/Linux)
chmod -R 755 backend/uploads/
```

### Frontend Issues

**Symptom**: "Module not found" errors  
**Solution**:
```bash
# Clear node_modules and reinstall
rm -rf node_modules/ package-lock.json
npm install
```

**Symptom**: "API request failed with status 0"  
**Solution**:
- CORS issue or backend not running
- Check backend health: http://localhost/pamaba-app/backend/api/health.php
- Verify `VITE_API_URL` in frontend/.env

### Database Issues

**Symptom**: "Table doesn't exist"  
**Solution**:
```sql
-- Verify tables
SHOW TABLES FROM pamaba;

-- Re-import schema if needed
USE pamaba;
SOURCE C:/xampp/htdocs/pamaba-app/backend/database/schema.sql;
```

---

## Next Steps

After setup is complete:

1. **Read the specification**: `specs/001-barangay-marketplace/spec.md`
2. **Review data model**: `specs/001-barangay-marketplace/data-model.md`
3. **Explore API contracts**: `specs/001-barangay-marketplace/contracts/`
4. **Start implementing tasks**: `specs/001-barangay-marketplace/tasks.md` (Phase 2)

---

## Support

- **Constitution**: `.specify/memory/constitution.md` (project rules)
- **Research decisions**: `specs/001-barangay-marketplace/research.md`
- **API docs**: `specs/001-barangay-marketplace/contracts/README.md`
- **GitHub Issues**: Report bugs and request features

**Happy coding!** ���
