# Implementation Plan: PAMABA Barangay Marketplace Platform

**Branch**: `001-barangay-marketplace` | **Date**: 2025-12-25 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-barangay-marketplace/spec.md`

**Note**: This file was filled in by the `/speckit.plan` command.

## Summary

The PAMABA (Barangay Agro-Trade Hub) platform is a community-based web marketplace that connects local farmers and fisherfolk directly with buyers, eliminating middlemen to increase farmer income and provide price transparency. The platform features product listings with photos, buyer requests (reverse auction), direct messaging, price board for market transparency, and admin tools for user verification and announcements. Technical approach uses React 18 + TypeScript + Vite frontend (SPA on port 5173) with PHP + MySQL backend (RESTful JSON API on port 80), following decoupled headless architecture with mobile-first responsive design using Tailwind CSS.

## Technical Context

**Language/Version**:

- Frontend: React 18 with TypeScript 5.x (strict mode)
- Backend: PHP 8.x on Apache (via XAMPP)
- Database: MySQL 8.x

**Primary Dependencies**:

- Frontend: React Router DOM (navigation), Axios (HTTP client), Tailwind CSS (styling), Framer Motion (animations), Lucide React (icons)
- Backend: PHPMailer (SMTP email notifications), PHP native sessions (authentication)
- Build: Vite 5.x (dev server + bundler)

**Storage**:

- MySQL database for structured data (users, products, messages, announcements)
- Local filesystem (backend/uploads/) for product images and ID documents (max 1000 images, 5MB per file)
- PHP server-side sessions for authentication state

**Testing**:

- Manual testing with real users (farmers/buyers) during sprint reviews
- Integration testing via browser (manual API endpoint verification)
- Accessibility testing on 360px mobile screens (iPhone SE, Samsung Galaxy A series)

**Target Platform**:

- Web application (mobile-responsive, tested on Android primarily)
- Deployment: Linux/Windows server with Apache + PHP + MySQL
- Development: XAMPP (Windows/Mac) or LAMP stack (Linux)

**Project Type**: Web application (decoupled frontend + backend)

**Performance Goals**:

- Page load <3 seconds on 3G connection (512kbps)
- Support 100 concurrent users without degradation
- Product image upload <10 seconds on 3G
- Message delivery <5 seconds (polling-based real-time)

**Constraints**:

- Low-bandwidth optimization required (rural 3G connections)
- Mobile-first design (touch targets min 44x44px)
- Non-technical user interface (farmers/fisherfolk with limited digital literacy)
- Local filesystem storage only (no cloud services for MVP)
- Email notifications only (no SMS for MVP)

**Scale/Scope**:

- Single barangay (approx 2000 residents, expect 5% active users = 100 concurrent)
- Estimated 50-200 farmers/fisherfolk as sellers
- Estimated 500-1000 buyers
- Max 1000 product images in filesystem
- MVP focuses on 4 core features: listings, buyer requests, messaging, price board

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

**Technology Stack Compliance**:

- [x] Frontend: React 18 + TypeScript + Vite confirmed
- [x] Backend: PHP + MySQL confirmed
- [x] Styling: Tailwind CSS for mobile-first responsive design
- [x] Architecture: Decoupled SPA (frontend port 5173, backend port 80)

**User-Centric Accessibility**:

- [x] Mobile-first approach confirmed (target users primarily on smartphones)
- [x] Touch targets minimum 44x44 pixels (specified in user stories)
- [x] Forms optimized for non-technical users (farmers/fisherfolk with clear labels)
- [x] Clear labels and validation messages planned (error handling in requirements)

**Security-First Development**:

- [x] Password hashing strategy defined (PHP `password_hash()` with bcrypt - SR-001)
- [x] SQL prepared statements enforced (no string concatenation - SR-002)
- [x] TypeScript strict typing enabled (`any` prohibited without justification - TR-001)
- [x] File upload validation planned (file type, size, malicious content - SR-003)
- [x] User verification workflow defined (admin reviews government ID uploads - FR-007)

**Type Safety & Code Quality**:

- [x] TypeScript interfaces defined for all entities (User, Product, Request, Message, Announcement, PickupPoint - TR-001)
- [x] React components properly typed (prop interfaces for ProductCard, MessageBubble, etc. - TR-002)
- [x] API response structures documented (JSON with proper HTTP status codes - TR-003)
- [x] Custom hooks typed (useFetch, useAuth specified in constitution)

**Directory Structure Compliance**:

- [x] Follows prescribed `/backend` and `/frontend` structure (per constitution)
- [x] API endpoints in `/backend/api/` (auth.php, products.php, messages.php - TR-009)
- [x] React components in `/frontend/src/components/` (per constitution structure)
- [x] Types in `/frontend/src/types/` (per constitution structure)

## Project Structure

### Documentation (this feature)

```text
specs/001-barangay-marketplace/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
└── contracts/           # Phase 1 output (/speckit.plan command)
    ├── auth-api.yaml
    ├── products-api.yaml
    ├── requests-api.yaml
    ├── messages-api.yaml
    └── announcements-api.yaml
```

### Source Code (repository root)

```text
# Web application (frontend + backend)
backend/
├── config/
│   └── db_connect.php        # MySQL connection configuration
├── api/
│   ├── auth.php              # POST /api/auth/login, /api/auth/register
│   ├── products.php          # GET/POST/PUT/DELETE /api/products
│   ├── requests.php          # GET/POST /api/requests (buyer requests)
│   ├── messages.php          # GET/POST /api/messages
│   ├── announcements.php     # GET/POST /api/announcements (admin only)
│   ├── categories.php        # GET/POST /api/categories (admin can add)
│   └── users.php             # GET/POST /api/users/verify (admin verification)
├── uploads/
│   ├── products/             # Product images (validated, max 1000)
│   └── ids/                  # Government ID documents for verification
└── utils/
    ├── validation.php        # File upload validation, input sanitization
    └── email.php             # PHPMailer SMTP email sending

frontend/
├── src/
│   ├── components/
│   │   ├── ProductCard.tsx           # Product listing card
│   │   ├── MessageBubble.tsx         # Chat message display
│   │   ├── AnnouncementBanner.tsx    # Admin announcement display
│   │   ├── RequestCard.tsx           # Buyer request card
│   │   ├── Button.tsx                # Reusable button component
│   │   ├── FormInput.tsx             # Form input with validation
│   │   └── Modal.tsx                 # Reusable modal component
│   ├── pages/
│   │   ├── Home.tsx                  # Landing page with product feed
│   │   ├── Login.tsx                 # Login/register page
│   │   ├── Dashboard.tsx             # User dashboard (role-specific)
│   │   ├── PriceBoard.tsx            # Market price transparency page
│   │   ├── ProductDetail.tsx         # Single product view
│   │   ├── Messages.tsx              # Messaging interface
│   │   ├── BuyerRequests.tsx         # Buyer requests feed
│   │   ├── MyProducts.tsx            # Farmer's product management
│   │   └── AdminPanel.tsx            # Admin verification/announcements
│   ├── hooks/
│   │   ├── useAuth.ts                # Authentication state management
│   │   ├── useFetch.ts               # Generic API fetching hook
│   │   └── useWebSocket.ts           # Real-time messaging (future)
│   ├── types/
│   │   ├── User.ts                   # User entity interface
│   │   ├── Product.ts                # Product entity interface
│   │   ├── Request.ts                # Buyer request interface
│   │   ├── Message.ts                # Message entity interface
│   │   ├── Announcement.ts           # Announcement interface
│   │   ├── PickupPoint.ts            # PickupPoint interface
│   │   └── Category.ts               # Category interface
│   ├── services/
│   │   ├── api.ts                    # Axios client configuration
│   │   ├── authService.ts            # Login/register API calls
│   │   ├── productService.ts         # Product CRUD API calls
│   │   └── messageService.ts         # Messaging API calls
│   └── utils/
│       ├── formatPrice.ts            # Currency formatting (PHP pesos)
│       └── validateEmail.ts          # Client-side email validation
├── tailwind.config.js
├── tsconfig.json
└── vite.config.ts
```

**Structure Decision**: Chose web application structure (Option 2) because the feature requires a decoupled headless architecture with React SPA frontend consuming PHP JSON API backend. This matches the constitution's mandate for separation of concerns and enables independent scaling. Frontend serves UI logic and state management, backend handles data persistence and business logic. All directories align with prescribed structure in constitution section "Project Directory Structure".

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

_No violations detected. All constitution requirements are satisfied by the feature specification._
