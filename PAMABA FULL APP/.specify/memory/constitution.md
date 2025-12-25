# <!--

# SYNC IMPACT REPORT - Constitution Update

Version Change: 0.0.0 → 1.0.0
Change Type: MAJOR (Initial ratification with comprehensive governance)

Modified/Added Principles:
✅ I. User-Centric Accessibility - NEW (Prioritize farmers/fisherfolk experience)
✅ II. Technology Stack Mandate - NEW (React/PHP/MySQL enforced)
✅ III. Decoupled Architecture - NEW (Headless SPA architecture)
✅ IV. Security-First Development - NEW (Authentication & data protection)
✅ V. Agile Transparency - NEW (Sprint-based with stakeholder feedback)
✅ VI. Type Safety & Code Quality - NEW (TypeScript strict typing)
✅ VII. Mobile-First Responsive Design - NEW (Tailwind CSS for accessibility)

New Sections:
✅ System Architecture Requirements
✅ Database Schema Standards
✅ Functional Bill of Rights
✅ Project Directory Structure
✅ Development Standards

Templates Requiring Updates:
✅ plan-template.md - Constitution Check section updated with PAMABA-specific gates
✅ spec-template.md - Added accessibility checks and constitution requirements
✅ tasks-template.md - Added security/type-safety task categories

Follow-up TODOs:
None - all dependent templates have been synchronized

============================================================================
-->

# PAMABA Development Constitution

## Preamble

We, the developers and architects of the PAMABA platform (Barangay Agro-Trade Hub), in order to empower local farmers and fisherfolk, eliminate predatory middlemen, and foster a transparent, sustainable community economy, do ordain and establish this Constitution to guide the construction of our digital ecosystem.

## Core Principles

### I. User-Centric Accessibility

The platform MUST prioritize accessibility for non-technical users, specifically farmers and fisherfolk with limited digital literacy.

**Rationale**: The primary users may have minimal technical experience. All UI/UX decisions must reduce friction, use clear language, and provide visual feedback. Success is measured by adoption rates among the target demographic.

**Non-negotiable requirements**:

- All forms must have clear labels and validation messages
- Mobile-first design mandatory (majority of users access via smartphones)
- Product listings must support image upload with preview
- Navigation must be intuitive with no more than 3 clicks to core functions

### II. Technology Stack Mandate

The application MUST adhere to the following technology stack without deviation unless approved through amendment process.

**Frontend Stack**:

- React 18 with TypeScript (type safety and component modularity)
- Vite (rapid development and optimized builds)
- React Router DOM (SPA navigation)
- Tailwind CSS (responsive, utility-first design)
- Framer Motion (smooth transitions and perceived performance)
- Lucide React (consistent iconography)

**Backend Stack**:

- PHP on Apache (via XAMPP)
- MySQL database (managed via phpMyAdmin)
- RESTful JSON API architecture
- Axios/Fetch API for async communication

**Rationale**: This stack balances modern frontend capabilities with accessible backend technology that can be maintained by local developers and deployed on common hosting infrastructure.

### III. Decoupled Architecture (Headless SPA)

The system MUST operate as a fully decoupled headless architecture with strict separation of concerns.

**Non-negotiable requirements**:

- Frontend (React) on port 5173 during development (Vite default)
- Backend (PHP) on port 80 (Apache) serving ONLY JSON data, never HTML
- CORS policy must explicitly allow frontend development server
- API endpoints must return proper HTTP status codes (200, 400, 401, 500)
- All responses must be valid JSON with consistent error structure

**Rationale**: Decoupling enables independent scaling, easier testing, and future flexibility (e.g., mobile app using same API).

### IV. Security-First Development

All authentication, data access, and user interactions MUST implement security best practices without exception.

**Non-negotiable requirements**:

- Passwords MUST be hashed using PHP's `password_hash()`
- All SQL queries MUST use prepared statements (no string concatenation)
- TypeScript `any` type is PROHIBITED unless explicitly justified
- User verification required before listing products or making purchases
- File uploads must validate file type and size
- Session management with proper timeout and regeneration

**Rationale**: The platform handles sensitive user data and financial transactions. Security breaches would destroy community trust and platform viability.

### V. Agile Transparency

Development MUST follow Agile methodology with transparent progress tracking and stakeholder feedback loops.

**Non-negotiable requirements**:

- Sprint Reviews must include feedback from barangay officials and test users
- Constitution may be amended during Sprint Reviews based on real-world testing
- All changes must be documented and versioned
- User stories must be independently testable and prioritized by community value

**Rationale**: The platform serves a real community with evolving needs. Rigid planning would fail to address emergent requirements and user feedback.

### VI. Type Safety & Code Quality

All code MUST be strongly typed, self-documenting, and follow consistent conventions.

**Non-negotiable requirements**:

- TypeScript `any` type PROHIBITED except where explicitly necessary and documented
- All React components must have TypeScript interfaces
- PHP API responses must return valid JSON with proper status codes
- Custom hooks must be typed (e.g., `useFetch`, `useAuth`)
- Reusable components must be properly abstracted and documented

**Rationale**: Type safety catches errors early, improves IDE support, and makes the codebase maintainable by future developers.

### VII. Mobile-First Responsive Design

All UI components MUST be designed for mobile devices first, then scaled to desktop.

**Non-negotiable requirements**:

- Tailwind CSS responsive utilities required for all layouts
- Touch targets minimum 44x44 pixels
- Forms must be usable on 360px width screens
- Images must be optimized and lazy-loaded
- Framer Motion animations must respect `prefers-reduced-motion`

**Rationale**: Target users primarily access the platform via mobile devices. Desktop experience is secondary.

## System Architecture Requirements

### Database Schema (MySQL)

The database MUST support the following entities with proper relationships and constraints:

- **Users**: ID, role (Farmer/Buyer/Admin), verified status, credentials, contact info
- **Products**: seller ID, name, price, unit, stock, category, image URL, created/updated timestamps
- **Requests**: buyer ID, item needed, quantity, timeframe, status
- **Announcements**: title, content, target audience (Farmers/Buyers/All), created date, author
- **Messages**: sender ID, receiver ID, conversation thread, message content, timestamp, read status
- **Pickup Points**: location name, address, capacity, operating hours, admin manager

All foreign keys must enforce referential integrity with proper CASCADE rules.

### API Contract Standards

All API endpoints MUST follow RESTful conventions:

- **Authentication**: `POST /api/auth/login`, `POST /api/auth/register`
- **Products**: `GET /api/products`, `POST /api/products`, `PUT /api/products/{id}`, `DELETE /api/products/{id}`
- **Requests**: `GET /api/requests`, `POST /api/requests`
- **Messages**: `GET /api/messages/{conversationId}`, `POST /api/messages`
- **Announcements**: `GET /api/announcements`, `POST /api/announcements` (admin only)

## Functional Bill of Rights

### The Farmer's Rights

Farmers SHALL have the unalienable right to:

- Create product listings with photos and prices
- View buyer requests to gauge market demand
- Receive direct messages from interested buyers
- Update stock levels and product information in real-time

### The Buyer's Rights

Buyers SHALL have the unalienable right to:

- Browse the "Price Board" for real-time price transparency
- Post "Buying Requests" (reverse auction) for specific needs
- Message sellers directly without platform interference
- View verified seller information and ratings

### The Administrator's Duties

Administrators MUST:

- Verify user accounts to maintain platform trust
- Broadcast announcements regarding market days and subsidies
- Manage pickup points for physical exchange
- Monitor platform for fraudulent activity
- Respond to user disputes fairly and transparently

## Project Directory Structure

The repository SHALL follow this unified structure without deviation:

```
/pamaba-app
│
├── /backend (PHP/Apache on port 80)
│   ├── /config              # Database connection (db_connect.php)
│   ├── /api                 # REST Endpoints
│   │   ├── auth.php         # Login/Register
│   │   ├── products.php     # Product CRUD
│   │   ├── requests.php     # Buyer requests
│   │   ├── messages.php     # Direct messaging
│   │   └── announcements.php
│   └── /uploads             # Product images (validated)
│
└── /frontend (React/Vite on port 5173)
    ├── /src
    │   ├── /components      # Reusable UI (Buttons, Cards, Modals)
    │   ├── /pages           # Route Views (Home, Login, Dashboard, PriceBoard)
    │   ├── /hooks           # Custom hooks (useFetch, useAuth, useCart)
    │   ├── /types           # TypeScript interfaces (Product, User, Request)
    │   ├── /services        # API client functions
    │   └── /utils           # Helper functions
    ├── tailwind.config.js
    ├── tsconfig.json
    └── vite.config.ts
```

## Development Standards

### Coding Conventions

**TypeScript**:

- All components MUST be typed with interfaces/types
- `any` type PROHIBITED unless necessity is documented
- Use proper React.FC typing or explicit prop interfaces
- Hooks must return typed values

**PHP**:

- All API responses MUST return valid JSON
- HTTP status codes MUST be semantically correct
- Passwords MUST use `password_hash()` with default algorithm
- SQL MUST use prepared statements exclusively

**CSS/Styling**:

- Tailwind utility classes preferred over custom CSS
- Custom CSS only when Tailwind insufficient (must be justified)
- Consistent spacing scale (Tailwind's default: 4, 8, 16, 24, 32...)

### File Naming Conventions

- React components: PascalCase (`ProductCard.tsx`, `LoginPage.tsx`)
- Hooks: camelCase with `use` prefix (`useAuth.ts`, `useFetch.ts`)
- TypeScript types: PascalCase (`User.ts`, `Product.ts`)
- PHP endpoints: lowercase with underscores (`auth.php`, `product_upload.php`)
- Utility functions: camelCase (`formatPrice.ts`, `validateEmail.ts`)

### Git Commit Standards

Commits MUST follow conventional commits format:

- `feat: add product image upload`
- `fix: resolve CORS issue in auth endpoint`
- `docs: update constitution with security principles`
- `refactor: extract price formatting to utility`
- `test: add integration tests for buyer requests`

## Governance

This Constitution supersedes all other practices and guidelines. All development work, code reviews, and architectural decisions MUST comply with the principles outlined herein.

### Amendment Process

1. Proposed amendments must be documented with rationale
2. Sprint Review approval required from stakeholder representatives
3. Version must be incremented according to semantic versioning:
   - **MAJOR**: Backward incompatible governance changes, principle removals
   - **MINOR**: New principles added, section expansions
   - **PATCH**: Clarifications, wording improvements, non-semantic fixes
4. All dependent templates and documentation must be updated within same sprint

### Compliance Review

- All pull requests MUST include Constitution compliance verification
- Any deviation from prescribed technology stack requires amendment approval
- Security violations result in immediate PR rejection
- Type safety violations (`any` usage) require explicit justification in PR description

### Living Document Philosophy

This Constitution embraces Agile principles and recognizes that community needs evolve. Regular review and amendment is expected, not exceptional. However, core principles (User-Centric Accessibility, Security-First, Decoupled Architecture) should remain stable unless fundamental project direction changes.

**Version**: 1.0.0 | **Ratified**: 2025-12-25 | **Last Amended**: 2025-12-25
