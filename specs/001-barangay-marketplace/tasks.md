---
description: "Implementation tasks for PAMABA Barangay Marketplace Platform"
---

# Tasks: PAMABA Barangay Marketplace Platform

**Input**: Design documents from `/specs/001-barangay-marketplace/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/
**Tests**: Tests are NOT included per feature specification (manual testing approach)
**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- Web app structure: `backend/` and `frontend/` at repository root
- Backend PHP: `backend/api/`, `backend/config/`, `backend/utils/`
- Frontend React: `frontend/src/components/`, `frontend/src/pages/`, `frontend/src/types/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project directory structure with backend/ and frontend/ folders per plan.md
- [ ] T002 [P] Initialize backend with .htaccess, .env.example, and PHP configuration in backend/
- [ ] T003 [P] Initialize React + TypeScript + Vite project with strict mode in frontend/
- [ ] T004 [P] Create database schema file backend/database/schema.sql with all 8 tables (users, products, categories, requests, messages, announcements, pickup_points, price_board)
- [ ] T005 [P] Configure Tailwind CSS with mobile-first breakpoints (360px minimum) in frontend/tailwind.config.js
- [ ] T006 [P] Setup Vite configuration for development server on port 5173 in frontend/vite.config.ts
- [ ] T007 [P] Create .gitignore for PHP (vendor/, .env) and Node (node_modules/, dist/)
- [ ] T008 [P] Install React Router DOM, Axios, Framer Motion, and Lucide React in frontend/package.json
- [ ] T009 [P] Install PHPMailer via Composer in backend/composer.json

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Database & Configuration

- [ ] T010 Create MySQL database connection utility in backend/config/db_connect.php
- [ ] T011 [P] Seed categories table with initial data (Vegetables, Seafood, Rice, Livestock, Other) in backend/database/seed_categories.sql
- [ ] T012 [P] Create environment configuration loader in backend/config/config.php

### Authentication & Security Foundation

- [ ] T013 Implement password hashing helper (bcrypt) in backend/utils/password.php
- [ ] T014 [P] Create SQL prepared statement wrapper utility in backend/utils/database.php
- [ ] T015 [P] Implement file upload validation (type, size, security) in backend/utils/validation.php
- [ ] T016 [P] Setup PHP session configuration with httpOnly and secure flags in backend/config/session.php
- [ ] T017 Implement CORS middleware allowing frontend port 5173 in backend/api/cors.php

### TypeScript Types & Interfaces (Constitution Compliance)

- [ ] T018 [P] Define User interface in frontend/src/types/User.ts
- [ ] T019 [P] Define Product interface in frontend/src/types/Product.ts
- [ ] T020 [P] Define Request interface in frontend/src/types/Request.ts
- [ ] T021 [P] Define Message interface in frontend/src/types/Message.ts
- [ ] T022 [P] Define Announcement interface in frontend/src/types/Announcement.ts
- [ ] T023 [P] Define PickupPoint interface in frontend/src/types/PickupPoint.ts
- [ ] T024 [P] Define Category interface in frontend/src/types/Category.ts
- [ ] T025 Configure TypeScript strict mode and prohibit `any` types in frontend/tsconfig.json

### Core Services & Utilities

- [ ] T026 Create Axios client with base URL and error handling in frontend/src/services/api.ts
- [ ] T027 [P] Implement useAuth custom hook for authentication state in frontend/src/hooks/useAuth.ts
- [ ] T028 [P] Implement useFetch custom hook for API calls in frontend/src/hooks/useFetch.ts
- [ ] T029 [P] Create formatPrice utility for PHP pesos in frontend/src/utils/formatPrice.ts
- [ ] T030 [P] Create validateEmail utility in frontend/src/utils/validateEmail.ts

### Reusable UI Components

- [ ] T031 [P] Create Button component with Tailwind styling (44x44px touch targets) in frontend/src/components/Button.tsx
- [ ] T032 [P] Create FormInput component with validation feedback in frontend/src/components/FormInput.tsx
- [ ] T033 [P] Create Modal component in frontend/src/components/Modal.tsx

### Email & Logging Infrastructure

- [ ] T034 [P] Setup PHPMailer SMTP configuration in backend/utils/email.php
- [ ] T035 [P] Create audit logging utility for user actions in backend/utils/logger.php

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Farmer Product Listings (Priority: P1) 🎯 MVP

**Goal**: Farmers can create product listings with photos, manage their inventory, and have products appear in the marketplace feed

**Independent Test**: A farmer registers, logs in, creates a product listing with photo, and the product appears in the marketplace within 5 seconds. Farmer can edit/delete their listing from "My Products" page.

### Backend Implementation for User Story 1

- [ ] T036 [P] [US1] Create POST /api/products endpoint for product creation in backend/api/products.php
- [ ] T037 [P] [US1] Create GET /api/products endpoint for product listing with filters in backend/api/products.php
- [ ] T038 [P] [US1] Create PUT /api/products/{id} endpoint for product updates in backend/api/products.php
- [ ] T039 [P] [US1] Create DELETE /api/products/{id} endpoint for soft delete in backend/api/products.php
- [ ] T040 [US1] Implement product image upload handling with validation in backend/utils/upload_product_image.php
- [ ] T041 [US1] Add product ownership verification middleware in backend/utils/verify_product_owner.php

### Frontend Implementation for User Story 1

- [ ] T042 [P] [US1] Create ProductCard component for marketplace feed in frontend/src/components/ProductCard.tsx
- [ ] T043 [P] [US1] Create productService with CRUD API calls in frontend/src/services/productService.ts
- [ ] T044 [US1] Implement Home page with product feed and category filters in frontend/src/pages/Home.tsx
- [ ] T045 [US1] Implement MyProducts page for farmer's product management in frontend/src/pages/MyProducts.tsx
- [ ] T046 [US1] Create product creation form with photo upload in frontend/src/pages/MyProducts.tsx
- [ ] T047 [US1] Implement product edit functionality in frontend/src/pages/MyProducts.tsx

### Security & Quality Review for User Story 1

- [ ] T048 [US1] Verify no `any` types used in US1 TypeScript files
- [ ] T049 [US1] Verify SQL prepared statements in products.php
- [ ] T050 [US1] Verify file upload validation (5MB limit, JPEG/PNG only)
- [ ] T051 [US1] Test mobile responsiveness on 360px width (product cards, forms)
- [ ] T052 [US1] Verify touch targets minimum 44x44 pixels (buttons, cards)
- [ ] T053 [US1] Verify API returns proper HTTP status codes (200, 400, 401, 404, 500)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 5 - Direct Messaging (Priority: P1) 🎯 MVP

**Goal**: Buyers and sellers can exchange messages within the platform to negotiate prices, arrange pickup times and locations, and coordinate transactions

**Independent Test**: A buyer clicks "Contact Seller" on a product, sends a message "Is this still available?", the farmer receives notification, replies "Yes, pickup at Barangay Hall", and the conversation continues in a threaded chat.

### Backend Implementation for User Story 5

- [ ] T054 [P] [US5] Create POST /api/messages endpoint for sending messages in backend/api/messages.php
- [ ] T055 [P] [US5] Create GET /api/messages/{conversationId} endpoint for retrieving conversation in backend/api/messages.php
- [ ] T056 [US5] Implement conversation_id generation from user IDs in backend/utils/conversation.php
- [ ] T057 [US5] Create GET /api/messages/conversations endpoint for listing all user conversations in backend/api/messages.php
- [ ] T058 [US5] Implement message read status update endpoint in backend/api/messages.php

### Frontend Implementation for User Story 5

- [ ] T059 [P] [US5] Create MessageBubble component for chat display in frontend/src/components/MessageBubble.tsx
- [ ] T060 [P] [US5] Create messageService with API calls in frontend/src/services/messageService.ts
- [ ] T061 [US5] Implement Messages page with conversation list and chat interface in frontend/src/pages/Messages.tsx
- [ ] T062 [US5] Add "Contact Seller" button to ProductCard and ProductDetail pages in frontend/src/components/ProductCard.tsx
- [ ] T063 [US5] Implement message polling (5 second intervals) in frontend/src/pages/Messages.tsx
- [ ] T064 [US5] Add notification badge for unread messages in navigation in frontend/src/components/Header.tsx

### Security & Quality Review for User Story 5

- [ ] T065 [US5] Verify no `any` types used in US5 TypeScript files
- [ ] T066 [US5] Verify SQL prepared statements in messages.php
- [ ] T067 [US5] Verify XSS sanitization for message content display
- [ ] T068 [US5] Test mobile chat interface on 360px width
- [ ] T069 [US5] Verify touch targets minimum 44x44 pixels (send button, message input)
- [ ] T070 [US5] Verify conversation preservation when product is deleted (SET NULL)

**Checkpoint**: At this point, User Stories 1 AND 5 should both work independently (farmers list products, buyers contact sellers)

---

## Phase 5: User Story 2 - Buyer Marketplace Browsing (Priority: P1) 🎯 MVP

**Goal**: Buyers visit the platform, browse available products by category, view product photos and prices, and contact sellers to arrange pickup

**Independent Test**: A buyer visits the platform without registering, browses product categories, sees product listings with photos and prices, and clicks "Contact Seller" to send a message (after registering).

### Backend Implementation for User Story 2

- [ ] T071 [P] [US2] Add category filter parameter to GET /api/products endpoint in backend/api/products.php
- [ ] T072 [P] [US2] Add search keyword parameter to GET /api/products endpoint in backend/api/products.php
- [ ] T073 [US2] Create GET /api/categories endpoint for category list in backend/api/categories.php
- [ ] T074 [US2] Create GET /api/products/{id} endpoint for single product detail in backend/api/products.php

### Frontend Implementation for User Story 2

- [ ] T075 [P] [US2] Create ProductDetail page with full product information in frontend/src/pages/ProductDetail.tsx
- [ ] T076 [US2] Add category filter dropdown to Home page in frontend/src/pages/Home.tsx
- [ ] T077 [US2] Add search bar with keyword filtering to Home page in frontend/src/pages/Home.tsx
- [ ] T078 [US2] Implement lazy loading for product images in frontend/src/components/ProductCard.tsx
- [ ] T079 [US2] Add "Contact Seller" flow (redirect to login if not authenticated) in frontend/src/pages/ProductDetail.tsx

### Security & Quality Review for User Story 2

- [ ] T080 [US2] Verify no `any` types used in US2 TypeScript files
- [ ] T081 [US2] Test category filtering on low-bandwidth connection (3G simulation)
- [ ] T082 [US2] Test search functionality with various keywords
- [ ] T083 [US2] Verify lazy loading reduces initial page load time
- [ ] T084 [US2] Test mobile responsiveness for product detail page on 360px width

**Checkpoint**: At this point, User Stories 1, 2, AND 5 should work together for complete buyer-seller transaction flow (MVP complete!)

---

## Phase 6: Authentication & Registration (Foundational Extension for User Stories)

**Goal**: Complete user registration, login, and verification workflow to enable role-based access across all user stories

**Independent Test**: A new user registers as a farmer with ID upload, logs in to see "Pending Verification" status, and waits for admin approval.

### Backend Implementation for Authentication

- [ ] T085 [P] Create POST /api/auth/register endpoint with role selection and ID upload in backend/api/auth.php
- [ ] T086 [P] Create POST /api/auth/login endpoint with PHP session creation in backend/api/auth.php
- [ ] T087 [P] Create POST /api/auth/logout endpoint for session destruction in backend/api/auth.php
- [ ] T088 [P] Create GET /api/auth/me endpoint for current user info in backend/api/auth.php
- [ ] T089 Implement ID document upload handling in backend/utils/upload_id_document.php
- [ ] T090 Create authentication middleware to verify session in backend/utils/auth_middleware.php

### Frontend Implementation for Authentication

- [ ] T091 [P] Create authService with login/register/logout API calls in frontend/src/services/authService.ts
- [ ] T092 [P] Implement Login page with login and registration forms in frontend/src/pages/Login.tsx
- [ ] T093 Implement Dashboard page with role-specific views (farmer/buyer/admin) in frontend/src/pages/Dashboard.tsx
- [ ] T094 Add authentication routing protection in frontend/src/App.tsx
- [ ] T095 Add header/navigation with login/logout buttons in frontend/src/components/Header.tsx

### Security & Quality Review for Authentication

- [ ] T096 Verify password hashing with bcrypt in auth.php
- [ ] T097 Verify SQL prepared statements in auth.php
- [ ] T098 Verify session security settings (httpOnly, secure flags)
- [ ] T099 Test registration form on mobile (360px width)
- [ ] T100 Verify ID upload validation (file type, 5MB limit)

**Checkpoint**: Authentication complete - all user stories can now enforce role-based permissions

---

## Phase 7: User Story 3 - Price Board Transparency (Priority: P2)

**Goal**: Buyers and farmers view a "Price Board" dashboard showing current average market prices for common products to ensure fair pricing

**Independent Test**: Any user (even unregistered) visits the Price Board page and sees average prices for the top 10 most-listed product categories, updated daily based on actual listings.

### Backend Implementation for User Story 3

- [ ] T101 [P] [US3] Create GET /api/price-board endpoint for average prices in backend/api/price_board.php
- [ ] T102 [US3] Implement price calculation logic (excluding outliers >3 std dev) in backend/utils/price_calculator.php
- [ ] T103 [US3] Create daily cron job script to update price_board table in backend/cron/update_price_board.php

### Frontend Implementation for User Story 3

- [ ] T104 [P] [US3] Create PriceBoard page with price display table/chart in frontend/src/pages/PriceBoard.tsx
- [ ] T105 [US3] Add price helper tooltip in product creation form showing current market price in frontend/src/pages/MyProducts.tsx
- [ ] T106 [US3] Add link to Price Board in navigation menu in frontend/src/components/Header.tsx

### Security & Quality Review for User Story 3

- [ ] T107 [US3] Verify no `any` types used in US3 TypeScript files
- [ ] T108 [US3] Test price calculation accuracy with sample data
- [ ] T109 [US3] Test mobile responsiveness of price table on 360px width
- [ ] T110 [US3] Verify outlier detection prevents price manipulation

**Checkpoint**: At this point, User Story 3 should be fully functional and testable independently

---

## Phase 8: User Story 4 - Buyer Requests (Priority: P2)

**Goal**: Buyers post "Buying Requests" (e.g., "Need 50kg of bangus by Saturday") that farmers can see and respond to, enabling demand-driven supply

**Independent Test**: A buyer creates a request "Need 20kg tilapia by Friday for a party", farmers see this request in their "Market Demand" feed, and farmers can click "I can supply this" to contact the buyer.

### Backend Implementation for User Story 4

- [ ] T111 [P] [US4] Create POST /api/requests endpoint for creating buyer requests in backend/api/requests.php
- [ ] T112 [P] [US4] Create GET /api/requests endpoint for listing active requests in backend/api/requests.php
- [ ] T113 [P] [US4] Create PUT /api/requests/{id} endpoint for updating request status in backend/api/requests.php
- [ ] T114 [US4] Implement request expiration check (past timeframe) in backend/api/requests.php

### Frontend Implementation for User Story 4

- [ ] T115 [P] [US4] Create RequestCard component for displaying buyer requests in frontend/src/components/RequestCard.tsx
- [ ] T116 [P] [US4] Create BuyerRequests page with request feed and creation form in frontend/src/pages/BuyerRequests.tsx
- [ ] T117 [US4] Add "I Can Supply" button linking to message creation in frontend/src/components/RequestCard.tsx
- [ ] T118 [US4] Add request management section to Dashboard for buyers in frontend/src/pages/Dashboard.tsx

### Security & Quality Review for User Story 4

- [ ] T119 [US4] Verify no `any` types used in US4 TypeScript files
- [ ] T120 [US4] Verify SQL prepared statements in requests.php
- [ ] T121 [US4] Test mobile responsiveness for request form on 360px width
- [ ] T122 [US4] Verify buyer-only access to request creation
- [ ] T123 [US4] Test request expiration logic with past timeframes

**Checkpoint**: At this point, User Story 4 should be fully functional and testable independently

---

## Phase 9: User Story 6 - Admin User Verification (Priority: P3)

**Goal**: Barangay administrators review new user registrations, verify users are legitimate residents, and approve or reject accounts to maintain platform trust

**Independent Test**: An admin logs in, sees a list of unverified users with registration details, clicks "Verify" to approve a farmer's account, and the farmer receives email confirmation.

### Backend Implementation for User Story 6

- [ ] T124 [P] [US6] Create GET /api/users/pending endpoint for unverified users (admin only) in backend/api/users.php
- [ ] T125 [P] [US6] Create POST /api/users/verify endpoint to approve user (admin only) in backend/api/users.php
- [ ] T126 [P] [US6] Create POST /api/users/reject endpoint to reject user (admin only) in backend/api/users.php
- [ ] T127 [US6] Implement email notification for verification status in backend/utils/email.php
- [ ] T128 [US6] Add admin role verification middleware in backend/utils/admin_middleware.php

### Frontend Implementation for User Story 6

- [ ] T129 [P] [US6] Create AdminPanel page with pending users list in frontend/src/pages/AdminPanel.tsx
- [ ] T130 [US6] Create user detail modal for reviewing ID documents in frontend/src/pages/AdminPanel.tsx
- [ ] T131 [US6] Add "Verify" and "Reject" action buttons with confirmation dialogs in frontend/src/pages/AdminPanel.tsx

### Security & Quality Review for User Story 6

- [ ] T132 [US6] Verify no `any` types used in US6 TypeScript files
- [ ] T133 [US6] Verify admin-only access to verification endpoints
- [ ] T134 [US6] Test email notification delivery for verification
- [ ] T135 [US6] Verify audit logging for admin actions (IP, timestamp)
- [ ] T136 [US6] Test desktop interface for admin panel

**Checkpoint**: At this point, User Story 6 should be fully functional and testable independently

---

## Phase 10: User Story 7 - Admin Announcements (Priority: P3)

**Goal**: Admins broadcast important announcements (e.g., "Market Day this Saturday") visible to all users or targeted to specific roles

**Independent Test**: An admin creates an announcement "Market Day - December 30, 8AM at Barangay Hall", marks it as "Important" and "Visible to All", and all users see a banner notification when they log in.

### Backend Implementation for User Story 7

- [ ] T137 [P] [US7] Create POST /api/announcements endpoint for creating announcements (admin only) in backend/api/announcements.php
- [ ] T138 [P] [US7] Create GET /api/announcements endpoint for listing active announcements in backend/api/announcements.php
- [ ] T139 [P] [US7] Create PUT /api/announcements/{id} endpoint for editing announcements (admin only) in backend/api/announcements.php
- [ ] T140 [P] [US7] Create DELETE /api/announcements/{id} endpoint for deleting announcements (admin only) in backend/api/announcements.php
- [ ] T141 [US7] Implement announcement expiration check in backend/api/announcements.php

### Frontend Implementation for User Story 7

- [ ] T142 [P] [US7] Create AnnouncementBanner component for displaying announcements in frontend/src/components/AnnouncementBanner.tsx
- [ ] T143 [US7] Add announcement modal for "Important" announcements on login in frontend/src/App.tsx
- [ ] T144 [US7] Add announcement management section to AdminPanel in frontend/src/pages/AdminPanel.tsx
- [ ] T145 [US7] Create announcement creation/editing form in frontend/src/pages/AdminPanel.tsx

### Security & Quality Review for User Story 7

- [ ] T146 [US7] Verify no `any` types used in US7 TypeScript files
- [ ] T147 [US7] Verify admin-only access to announcement creation/editing
- [ ] T148 [US7] Test mobile responsiveness for announcement banner on 360px width
- [ ] T149 [US7] Verify target audience filtering (all/farmers/buyers)
- [ ] T150 [US7] Test announcement expiration logic

**Checkpoint**: At this point, User Story 7 should be fully functional and testable independently

---

## Phase 11: User Story 8 - Pickup Points Management (Priority: P4)

**Goal**: Admins create and manage designated pickup locations (e.g., "Barangay Hall - Mon-Fri 8AM-5PM") where buyers and sellers can safely conduct transactions

**Independent Test**: An admin adds "Barangay Hall" as a pickup point with operating hours, sellers can select it when creating listings, and buyers see the pickup location on product details.

### Backend Implementation for User Story 8

- [ ] T151 [P] [US8] Create POST /api/pickup-points endpoint for creating pickup points (admin only) in backend/api/pickup_points.php
- [ ] T152 [P] [US8] Create GET /api/pickup-points endpoint for listing active pickup points in backend/api/pickup_points.php
- [ ] T153 [P] [US8] Create PUT /api/pickup-points/{id} endpoint for updating pickup points (admin only) in backend/api/pickup_points.php
- [ ] T154 [P] [US8] Create DELETE /api/pickup-points/{id} endpoint for deleting pickup points (admin only) in backend/api/pickup_points.php

### Frontend Implementation for User Story 8

- [ ] T155 [P] [US8] Add pickup point dropdown to product creation form in frontend/src/pages/MyProducts.tsx
- [ ] T156 [US8] Display pickup point details on ProductDetail page in frontend/src/pages/ProductDetail.tsx
- [ ] T157 [US8] Add pickup point management section to AdminPanel in frontend/src/pages/AdminPanel.tsx
- [ ] T158 [US8] Create pickup point creation/editing form in frontend/src/pages/AdminPanel.tsx

### Security & Quality Review for User Story 8

- [ ] T159 [US8] Verify no `any` types used in US8 TypeScript files
- [ ] T160 [US8] Verify admin-only access to pickup point management
- [ ] T161 [US8] Test mobile display of pickup point information on 360px width
- [ ] T162 [US8] Verify pickup point closure disables selection in product form

**Checkpoint**: At this point, User Story 8 should be fully functional and testable independently

---

## Phase 12: User Story 9 - Assisted Posting (Priority: P4)

**Goal**: Admins create product listings on behalf of elderly or non-technical farmers who visit the barangay office, ensuring inclusivity

**Independent Test**: An elderly farmer visits the barangay office, provides product details verbally to the admin, the admin creates the listing under the farmer's account (with permission), and the listing appears with the farmer as the seller.

### Backend Implementation for User Story 9

- [ ] T163 [US9] Add "assisted_by_admin_id" field to products table in backend/database/schema.sql
- [ ] T164 [US9] Extend POST /api/products to accept "on_behalf_of_user_id" parameter (admin only) in backend/api/products.php
- [ ] T165 [US9] Implement consent logging for assisted posting in backend/utils/logger.php

### Frontend Implementation for User Story 9

- [ ] T166 [US9] Add "Assisted Posting" section to AdminPanel with user search in frontend/src/pages/AdminPanel.tsx
- [ ] T167 [US9] Create assisted posting form with farmer selection in frontend/src/pages/AdminPanel.tsx
- [ ] T168 [US9] Send notification to farmer when assisted listing is created in frontend/src/services/productService.ts

### Security & Quality Review for User Story 9

- [ ] T169 [US9] Verify no `any` types used in US9 TypeScript files
- [ ] T170 [US9] Verify admin-only access to assisted posting
- [ ] T171 [US9] Verify product ownership correctly attributes to farmer (not admin)
- [ ] T172 [US9] Test farmer's ability to edit/delete assisted listings
- [ ] T173 [US9] Verify consent logging captures admin action with timestamp

**Checkpoint**: At this point, User Story 9 should be fully functional and testable independently

---

## Phase 13: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T174 [P] Add loading spinners to all API calls in frontend/src/components/LoadingSpinner.tsx
- [ ] T175 [P] Add error boundary component for graceful error handling in frontend/src/components/ErrorBoundary.tsx
- [ ] T176 [P] Optimize product image sizes (compress and create thumbnails) in backend/utils/image_optimizer.php
- [ ] T177 [P] Add pagination to product feed for performance in frontend/src/pages/Home.tsx
- [ ] T178 [P] Add pagination to buyer requests feed in frontend/src/pages/BuyerRequests.tsx
- [ ] T179 [P] Implement rate limiting for API endpoints to prevent abuse in backend/utils/rate_limiter.php
- [ ] T180 [P] Create comprehensive README.md with setup instructions at repository root
- [ ] T181 [P] Create API documentation in docs/api-documentation.md
- [ ] T182 Code cleanup and refactoring (remove console.logs, unused imports)
- [ ] T183 Verify all 44x44px touch target requirements across all pages
- [ ] T184 Verify all mobile responsiveness on 360px width across all pages
- [ ] T185 Run quickstart.md validation (test all steps work as documented)
- [ ] T186 Security audit: verify all SQL uses prepared statements
- [ ] T187 Security audit: verify all file uploads use validation
- [ ] T188 Security audit: verify all admin endpoints check role
- [ ] T189 Performance test: verify page load <3 seconds on 3G (512kbps)
- [ ] T190 Performance test: verify 100 concurrent users without degradation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-5)**: Core MVP stories (US1, US2, US5) depend on Foundational phase completion
- **Authentication (Phase 6)**: Should be completed early as it enables role-based features
- **User Stories (Phase 7-12)**: P2-P4 priority stories can proceed after Authentication + MVP stories complete
- **Polish (Phase 13)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P1)**: Can start after Foundational (Phase 2) - Integrates with US1 (messages about products)
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - Integrates with US1 and US5 for complete buyer flow
- **Authentication (Phase 6)**: Required before US6, US7, US8, US9 (admin features)
- **User Story 3 (P2)**: Can start after US1 complete (requires product listings for price calculation)
- **User Story 4 (P2)**: Can start after US5 complete (farmers respond via messages)
- **User Story 6 (P3)**: Requires Authentication complete (admin verification)
- **User Story 7 (P3)**: Requires Authentication complete (admin announcements)
- **User Story 8 (P4)**: Can run in parallel with other P3/P4 stories
- **User Story 9 (P4)**: Requires US1 complete (assisted product posting)

### Within Each User Story

- Backend endpoints before frontend services
- Frontend services before page components
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- **Setup Phase**: Tasks T002-T009 can all run in parallel (different files)
- **Foundational Phase**:
  - T011-T012 in parallel (database setup)
  - T014-T017 in parallel (security utilities)
  - T018-T024 in parallel (TypeScript interfaces)
  - T029-T030 in parallel (frontend utilities)
  - T031-T033 in parallel (UI components)
  - T034-T035 in parallel (email and logging)
- **User Story 1**: T036-T039 in parallel (backend endpoints), T042-T043 in parallel (frontend components)
- **User Story 5**: T054-T055 in parallel (backend endpoints), T059-T060 in parallel (frontend components)
- **Once Foundational complete**: User Stories 1, 2, and 5 can start in parallel (if team capacity allows)
- **Once MVP complete**: User Stories 3, 4 can proceed in parallel
- **Once Authentication complete**: User Stories 6, 7, 8, 9 can proceed in parallel
- **Polish Phase**: Most tasks T174-T181 can run in parallel (different files)

---

## Parallel Example: User Story 1

```bash
# Launch backend endpoints together:
Task T036: "POST /api/products endpoint for product creation"
Task T037: "GET /api/products endpoint for product listing"
Task T038: "PUT /api/products/{id} endpoint for product updates"
Task T039: "DELETE /api/products/{id} endpoint for soft delete"

# Launch frontend components together:
Task T042: "ProductCard component for marketplace feed"
Task T043: "productService with CRUD API calls"
```

---

## Implementation Strategy

### MVP First (User Stories 1, 2, 5 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 6: Authentication (required for login/registration)
4. Complete Phase 3: User Story 1 (farmer listings)
5. Complete Phase 4: User Story 5 (messaging)
6. Complete Phase 5: User Story 2 (buyer browsing)
7. **STOP and VALIDATE**: Test complete buyer-seller transaction flow independently
8. Deploy/demo if ready

**MVP Scope**: User Stories 1, 2, 5 provide complete value - farmers list products, buyers browse and contact sellers, transactions coordinated via messaging.

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add Authentication → Users can register and login
3. Add User Story 1 → Farmers can list products
4. Add User Story 5 → Communication enabled
5. Add User Story 2 → Complete MVP! (Test independently → Deploy/Demo)
6. Add User Story 3 (Price Board) → Test independently → Deploy/Demo
7. Add User Story 4 (Buyer Requests) → Test independently → Deploy/Demo
8. Add User Story 6 (Admin Verification) → Test independently → Deploy/Demo
9. Add User Story 7 (Announcements) → Test independently → Deploy/Demo
10. Add User Stories 8-9 (Pickup Points, Assisted Posting) → Test independently → Deploy/Demo
11. Add Polish → Final production-ready release

Each story adds value without breaking previous stories.

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Team completes Authentication together
3. Once Authentication is done:
   - Developer A: User Story 1 (Product Listings)
   - Developer B: User Story 5 (Messaging)
   - Developer C: User Story 2 (Buyer Browsing)
4. After MVP:
   - Developer A: User Story 3 (Price Board)
   - Developer B: User Story 4 (Buyer Requests)
   - Developer C: User Story 6 (Admin Verification)
5. Continue with P3/P4 stories in parallel
6. Converge for Polish phase

Stories complete and integrate independently.

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Tests are NOT included per feature specification (manual testing approach)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- Mobile-first: Always test on 360px width minimum
- Security-first: All SQL must use prepared statements, all passwords must be hashed
- Type-safe: No `any` types in TypeScript without justification
- Constitution compliance verified in each user story's security review tasks
