# Feature Specification: PAMABA Barangay Marketplace Platform

**Feature Branch**: `001-barangay-marketplace`  
**Created**: 2025-12-25  
**Status**: Draft  
**Input**: User description: "A community-based web platform designed to eliminate middlemen by connecting local farmers and fisherfolk directly with buyers, featuring product listings, buyer requests, price board, messaging, and admin announcements"

## Clarifications

### Session 2025-12-25

- Q: Notification delivery mechanism (SMS, Email, or both)? → A: Email only (via SMTP/PHPMailer)
- Q: Session management approach (PHP Sessions, JWT, or both)? → A: PHP Sessions (server-side sessions with cookies)
- Q: Image storage strategy (local filesystem, cloud, or local with backup)? → A: Local filesystem with size limits (backend/uploads/, max 1000 images)
- Q: Admin verification workflow (ID upload, profile review, in-person, or community vouching)? → A: ID document upload (farmers upload photo of government ID)
- Q: Product category management (fixed, admin adds, or user suggests/admin approves)? → A: Admin can add categories (admin interface to create new product categories)

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Farmer Product Listing (Priority: P1) 🎯 MVP

A farmer (producer) logs in, creates a new product listing with a photo, sets the price per kilogram, specifies available quantity, and publishes it to the marketplace where buyers can see it immediately.

**Why this priority**: This is the core value proposition - enabling farmers to sell directly without middlemen. Without this, the platform has no inventory and cannot function. This addresses the primary goal of increasing farmer income.

**Independent Test**: A farmer can register, log in, create a product listing with "Tilapia, ₱150/kg, 20kg available" with a photo, and see it appear on the public marketplace feed. A buyer visiting the platform sees this listing.

**Accessibility Check**:

- [x] Mobile-responsive (tested on 360px width)
- [x] Touch targets minimum 44x44 pixels
- [x] Clear labels ("Product Name", "Price per Kilo", "How many kilos available?")
- [x] Works for users with limited technical literacy (large buttons, simple form)

**Acceptance Scenarios**:

1. **Given** a farmer has registered and verified their account, **When** they click "Sell My Product" and fill in product details (name, category, price, unit, quantity) and upload a photo, **Then** the product appears in the marketplace feed within 5 seconds
2. **Given** a farmer has created a product listing, **When** they view their "My Products" page, **Then** they see their listing with edit and delete options
3. **Given** a farmer uploads a product photo over 5MB, **When** they submit the form, **Then** they see an error message "Photo must be under 5MB" and can retry
4. **Given** a buyer browses the marketplace, **When** they filter by category "Seafood", **Then** they see only seafood products including the farmer's tilapia listing

---

### User Story 2 - Buyer Marketplace Browsing (Priority: P1) 🎯 MVP

A buyer visits the platform, browses available products by category (vegetables, seafood, rice), views product photos and prices, and contacts a seller to arrange pickup.

**Why this priority**: Buyers are the demand side of the marketplace. Without buyers browsing and purchasing, farmers have no customers. This completes the basic marketplace transaction loop.

**Independent Test**: A buyer can visit the platform without registering, browse product categories, see product listings with photos and prices, and click "Contact Seller" to send a message (after registering).

**Accessibility Check**:

- [x] Mobile-responsive (tested on 360px width)
- [x] Touch targets minimum 44x44 pixels (product cards, filter buttons)
- [x] Clear labels and pricing (₱150/kg prominently displayed)
- [x] Simple navigation (category filters, search bar)

**Acceptance Scenarios**:

1. **Given** a buyer lands on the home page, **When** they scroll through the product feed, **Then** they see product cards with photo, name, price/kg, available quantity, and seller name
2. **Given** a buyer clicks on a product card, **When** the product detail page loads, **Then** they see full description, larger photo, seller location (barangay), and "Contact Seller" button
3. **Given** a buyer clicks "Contact Seller" while not logged in, **When** prompted to register/login, **Then** they complete registration and can send a message to the seller
4. **Given** multiple products are listed, **When** a buyer uses the search bar to type "tomato", **Then** only products matching "tomato" appear in the feed

---

### User Story 3 - Price Board Transparency (Priority: P2)

Buyers and farmers can view a "Price Board" dashboard showing current average market prices for common products (e.g., "Tomatoes: ₱80-120/kg today") to ensure fair pricing and eliminate information asymmetry.

**Why this priority**: Transparency is a key differentiator from traditional middleman systems. Farmers can set competitive prices, and buyers can verify they're getting fair deals. This builds trust in the platform.

**Independent Test**: Any user (even unregistered) can visit the Price Board page and see average prices for the top 10 most-listed product categories, updated daily based on actual listings.

**Accessibility Check**:

- [x] Mobile-responsive (chart/table optimized for small screens)
- [x] Touch targets minimum 44x44 pixels
- [x] Clear visual presentation (color-coded price ranges)
- [x] Simple interpretation (no technical jargon)

**Acceptance Scenarios**:

1. **Given** multiple farmers have listed tomatoes at various prices, **When** a user visits the Price Board, **Then** they see "Tomatoes: ₱80-120/kg (avg ₱95)" based on active listings
2. **Given** the Price Board is displayed, **When** a user views the data, **Then** they see the last updated timestamp (e.g., "Updated 2 hours ago")
3. **Given** a farmer is creating a new product listing, **When** they select category "Vegetables > Tomatoes", **Then** they see a helper tooltip: "Current market price: ₱80-120/kg"
4. **Given** no products of a certain category are listed, **When** viewing the Price Board, **Then** that category shows "No data available" instead of misleading prices

---

### User Story 4 - Buyer Requests (Reverse Auction) (Priority: P2)

A buyer posts a "Buying Request" (e.g., "Need 50kg of bangus by Saturday") that farmers can see and respond to, enabling demand-driven supply.

**Why this priority**: This feature addresses unmet demand - when buyers need something not currently listed. It gives farmers market intelligence and helps them plan production. This is unique value beyond simple listings.

**Independent Test**: A buyer creates a request "Need 20kg tilapia by Friday for a party", farmers see this request in their "Market Demand" feed, and farmers can click "I can supply this" to contact the buyer.

**Accessibility Check**:

- [x] Mobile-responsive (tested on 360px width)
- [x] Touch targets minimum 44x44 pixels
- [x] Clear form labels ("What do you need?", "How much?", "By when?")
- [x] Simple submission process (3 fields maximum)

**Acceptance Scenarios**:

1. **Given** a buyer is logged in, **When** they click "Post a Request" and fill in item name, quantity, and timeframe, **Then** the request appears in the public "Buyer Requests" feed
2. **Given** a farmer views the "Buyer Requests" page, **When** they see a request matching their products, **Then** they can click "I Can Supply" to send the buyer a message
3. **Given** a buyer posts a request, **When** 3 farmers respond, **Then** the buyer sees all 3 responses in their messages and can choose the best offer
4. **Given** a request is fulfilled, **When** the buyer marks it "Completed", **Then** it moves to an "Archive" section and no longer appears in active requests

---

### User Story 5 - Direct Messaging Between Buyers and Sellers (Priority: P1) 🎯 MVP

Buyers and sellers can exchange messages within the platform to negotiate prices, arrange pickup times and locations, and coordinate transactions.

**Why this priority**: Messaging completes the transaction flow. Without it, users must exchange phone numbers (privacy concern) or use external apps (friction). In-app messaging keeps users engaged and allows platform monitoring for disputes.

**Independent Test**: A buyer clicks "Contact Seller" on a product, sends a message "Is this still available?", the farmer receives a notification, replies "Yes, pickup at Barangay Hall", and the conversation continues in a threaded chat.

**Accessibility Check**:

- [x] Mobile-responsive (chat interface optimized for mobile)
- [x] Touch targets minimum 44x44 pixels (send button, message input)
- [x] Clear visual distinction between sent and received messages
- [x] Simple interface (mimics SMS/Facebook Messenger familiarity)

**Acceptance Scenarios**:

1. **Given** a buyer clicks "Contact Seller" on a product, **When** they type and send a message, **Then** the message appears in the conversation thread immediately
2. **Given** a farmer receives a message, **When** they log in, **Then** they see a notification badge on the Messages icon and can read the new message
3. **Given** a conversation has 20 messages, **When** either party scrolls up, **Then** older messages load smoothly without page refresh
4. **Given** a seller is online, **When** a buyer sends a message, **Then** the seller sees the message appear in real-time without refreshing (websockets or polling)

---

### User Story 6 - Admin User Verification (Priority: P3)

Barangay administrators can review new user registrations, verify that users are legitimate residents (farmers or buyers in the community), and approve or reject accounts to maintain platform trust.

**Why this priority**: Trust is critical for a community marketplace. Verification prevents fake accounts, scammers, and non-residents from exploiting farmers. This is essential for long-term viability but not required for initial testing with known users.

**Independent Test**: An admin logs in, sees a list of unverified users with their registration details, clicks "Verify" to approve a farmer's account, and the farmer receives email/SMS confirmation and can now list products.

**Accessibility Check**:

- [x] Desktop-optimized (admins primarily work from barangay office computers)
- [x] Clear action buttons ("Verify", "Reject")
- [x] User details displayed (name, contact, role requested)
- [x] Batch operations (verify multiple users at once)

**Acceptance Scenarios**:

1. **Given** a new user registers as a "Farmer", **When** they submit their registration, **Then** their account is in "Pending Verification" status and they see a message "Awaiting admin approval"
2. **Given** an admin views the "Pending Users" list, **When** they click on a user, **Then** they see registration details (name, contact, role, registration date)
3. **Given** an admin clicks "Verify" for a user, **When** the action completes, **Then** the user receives a notification and can now access full platform features
4. **Given** an admin clicks "Reject" and provides a reason, **When** the action completes, **Then** the user receives a notification with the rejection reason and cannot access seller/buyer features

---

### User Story 7 - Admin Announcements (Priority: P3)

Admins can broadcast important announcements (e.g., "Market Day this Saturday at Barangay Hall", "Rice subsidy available for registered farmers") visible to all users or targeted to specific roles (farmers only, buyers only).

**Why this priority**: Centralized communication keeps the community informed about events, programs, and policies. This enhances admin control and community engagement. Not critical for basic transactions but important for community building.

**Independent Test**: An admin creates an announcement "Market Day - December 30, 8AM at Barangay Hall", marks it as "Important" and "Visible to All", and all users see a banner notification when they log in.

**Accessibility Check**:

- [x] Mobile-responsive (announcements readable on mobile)
- [x] Touch targets minimum 44x44 pixels (dismiss button)
- [x] Clear visual hierarchy (important announcements highlighted)
- [x] Simple language (no technical jargon)

**Acceptance Scenarios**:

1. **Given** an admin creates an announcement, **When** they select "Target: Farmers Only", **Then** only users with role "Farmer" see the announcement on their dashboard
2. **Given** an announcement is marked "Important", **When** users log in, **Then** they see a modal popup with the announcement before accessing other features
3. **Given** multiple announcements exist, **When** a user views the Announcements page, **Then** they see announcements sorted by date (newest first) with "Important" tags
4. **Given** an announcement has expired, **When** the admin sets an expiration date, **Then** the announcement automatically archives and no longer displays to users

---

### User Story 8 - Pickup Points Management (Priority: P4)

Admins can create and manage designated pickup locations (e.g., "Barangay Hall - Mon-Fri 8AM-5PM", "Community Center - Saturdays only") where buyers and sellers can safely conduct transactions.

**Why this priority**: Organized pickup points improve logistics and safety. However, users can arrange their own meetups initially, so this is a convenience feature that can be added later once the platform has traction.

**Independent Test**: An admin adds "Barangay Hall" as a pickup point with operating hours, sellers can select it when creating listings, and buyers see the pickup location on product details.

**Accessibility Check**:

- [x] Mobile-responsive (map view if available, or text description)
- [x] Clear location details (address, operating hours, contact person)
- [x] Simple selection (dropdown menu for sellers)

**Acceptance Scenarios**:

1. **Given** an admin has created pickup points, **When** a farmer creates a product listing, **Then** they can optionally select a pickup location from a dropdown (or specify custom location)
2. **Given** a product has a designated pickup point, **When** a buyer views the product details, **Then** they see the pickup location with address and operating hours
3. **Given** a pickup point is full or unavailable, **When** an admin updates its status to "Closed", **Then** it no longer appears in seller dropdown options
4. **Given** buyers and sellers coordinate pickup, **When** they reference the pickup point in messages, **Then** the system displays the full details (address, hours, contact)

---

### User Story 9 - Assisted Posting for Non-Tech-Savvy Farmers (Priority: P4)

Admins can create product listings on behalf of elderly or non-technical farmers who visit the barangay office, ensuring inclusivity for all community members.

**Why this priority**: Accessibility is core to the mission, but direct admin posting can wait until after basic platform functionality is proven. Initially, admins can guide farmers through the process on their phones.

**Independent Test**: An elderly farmer visits the barangay office, provides product details verbally to the admin, the admin creates the listing under the farmer's account (with permission), and the listing appears with the farmer as the seller.

**Accessibility Check**:

- [x] Admin interface clear and efficient
- [x] Farmer consent mechanism (verbal + logged)
- [x] Accurate attribution (listing shows farmer as seller, not admin)

**Acceptance Scenarios**:

1. **Given** an admin has "Assisted Posting" permission, **When** they access a farmer's account (with consent), **Then** they can create a listing that attributes to the farmer
2. **Given** an admin creates an assisted listing, **When** the listing is published, **Then** the farmer receives a notification (SMS/email) confirming the listing details
3. **Given** buyers view the listing, **When** they contact the seller, **Then** messages go to the farmer's account (not the admin)
4. **Given** a farmer later learns to use the app, **When** they log in, **Then** they can edit or delete the admin-created listings

---

### Edge Cases

- **What happens when a farmer deletes a listing while a buyer has an active conversation about it?**  
  The conversation remains accessible with a notice "This product is no longer available", allowing users to acknowledge the situation.

- **How does the system handle duplicate listings (same farmer lists the same product twice)?**  
  System warns farmer "You already have an active listing for Tilapia. Update existing listing or create new?" with options to prevent confusion.

- **What if a buyer requests a product that doesn't exist in the system's category list?**  
  Buyer can select "Other" category and type freely. System logs the request and notifies admin with a suggestion to create a new category based on demand patterns.

- **How are disputes handled (e.g., buyer claims farmer didn't deliver promised quantity)?**  
  Messaging history is preserved. Admin can review conversation and mediate. Future enhancement: formal dispute resolution workflow.

- **What happens when image upload fails due to poor connectivity?**  
  System allows product listing without image (placeholder displayed) and offers retry option. Farmer can edit later to add photo.

- **How does the system prevent price manipulation (e.g., farmer lists at ₱1/kg to game the Price Board)?**  
  Price Board calculation excludes outliers (listings >3 standard deviations from mean). Admin can flag suspicious listings for review.

- **What if a farmer's account is compromised and unauthorized listings are created?**  
  Farmers can report suspicious activity. Admin can suspend account, revert unauthorized listings, and reset credentials.

---

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: System MUST allow users to register with role selection (Farmer, Buyer, Admin) and government-issued ID photo upload for verification
- **FR-002**: System MUST authenticate users via username/password with PHP session management (server-side sessions)
- **FR-003**: Farmers MUST be able to create product listings with name, category, price, unit, quantity, and image
- **FR-004**: Buyers MUST be able to browse product listings with filtering by category and search by keyword
- **FR-005**: Buyers MUST be able to post buying requests with item name, quantity, and timeframe
- **FR-006**: Users MUST be able to send and receive in-app messages to coordinate transactions
- **FR-007**: Admins MUST be able to verify/reject user registrations by reviewing uploaded ID documents (government-issued photo ID) along with profile information
- **FR-008**: Admins MUST be able to create announcements visible to all users or specific roles
- **FR-009**: System MUST display a Price Board showing average market prices calculated from active listings
- **FR-010**: Farmers MUST be able to edit or delete their own product listings
- **FR-011**: System MUST display pickup point information (if designated) on product listings
- **FR-012**: System MUST send email notifications for new messages, account verification, and important announcements using SMTP/PHPMailer
- **FR-013**: Product images MUST be validated for file type (JPEG, PNG) and size (<5MB), stored in local filesystem (backend/uploads/), with maximum 1000 images capacity
- **FR-014**: Conversations MUST be preserved even if related product listing is deleted
- **FR-015**: System MUST log all user actions (listings created, messages sent, verifications) for audit purposes
- **FR-016**: Admins MUST be able to create, edit, and delete product categories to adapt to evolving community needs

### Security Requirements

- **SR-001**: Passwords MUST be hashed using PHP `password_hash()` with bcrypt algorithm
- **SR-002**: All SQL queries MUST use prepared statements to prevent SQL injection
- **SR-003**: File uploads (product images and ID documents) MUST validate file type, size, and scan for malicious content
- **SR-004**: API endpoints MUST verify user authentication via PHP session cookies
- **SR-005**: User roles MUST be verified on the server side before allowing role-specific actions (e.g., admin verification)
- **SR-006**: CORS policy MUST explicitly allow only the frontend development server (port 5173) and production domain
- **SR-007**: Admin actions (verify user, create announcement) MUST log IP address and timestamp for accountability
- **SR-008**: Messaging system MUST prevent XSS attacks by sanitizing message content before display

### Technical Requirements

- **TR-001**: TypeScript interfaces defined for User, Product, Request, Message, Announcement, and PickupPoint entities (no `any` types)
- **TR-002**: React components properly typed with prop interfaces (ProductCard, MessageBubble, AnnouncementBanner, etc.)
- **TR-003**: API responses return valid JSON with proper HTTP status codes (200 OK, 400 Bad Request, 401 Unauthorized, 404 Not Found, 500 Internal Server Error)
- **TR-004**: Mobile-responsive layout tested on 360px width minimum (iPhone SE, Samsung Galaxy A series)
- **TR-005**: Touch targets minimum 44x44 pixels for all interactive elements (buttons, links, form inputs)
- **TR-006**: Frontend runs on Vite dev server (port 5173), backend on Apache (port 80), with CORS properly configured
- **TR-007**: Product images optimized and lazy-loaded to support low-bandwidth rural connections (<512kbps)
- **TR-008**: Database schema uses foreign keys with CASCADE rules for data integrity (e.g., deleting user cascades to their products)
- **TR-009**: API endpoints follow RESTful conventions:
  - `POST /api/auth/login`, `POST /api/auth/register`
  - `GET /api/products`, `POST /api/products`, `PUT /api/products/{id}`, `DELETE /api/products/{id}`
  - `GET /api/requests`, `POST /api/requests`
  - `GET /api/messages/{conversationId}`, `POST /api/messages`
  - `GET /api/announcements`, `POST /api/announcements` (admin only)
- **TR-010**: Messaging supports real-time updates via polling (every 5 seconds when chat is open) or WebSocket upgrade for future optimization
- **TR-011**: Price Board updates daily at midnight (cron job or scheduled task) based on previous 24-hour listings
- **TR-012**: Forms use Tailwind CSS styling with clear visual feedback (validation errors in red, success in green)
- **TR-013**: Email notifications sent via SMTP using PHPMailer library with configured SMTP server credentials
- **TR-014**: PHP sessions configured with secure settings (httponly, secure flags for production, session timeout)
- **TR-015**: Product images stored in backend/uploads/ directory with unique filenames (hash-based), served via Apache with proper MIME types, max 1000 images enforced

### Key Entities

- **User**: Represents farmers, buyers, and admins. Attributes: id, username, password_hash, role (enum: farmer/buyer/admin), is_verified (boolean), id_document_url (string, path to uploaded government ID photo), contact_info (phone/email), created_at, updated_at. Relationships: has many Products (if farmer), has many Messages (as sender/receiver), has many Requests (if buyer).

- **Product**: Represents items listed by farmers. Attributes: id, seller_id (FK to User), name, category_id (FK to Category), price (decimal), unit (e.g., "kg", "piece"), stock_quantity, image_url, status (enum: active/sold/deleted), created_at, updated_at. Relationships: belongs to User (seller), belongs to Category, has many Messages (conversations about this product).

- **Request**: Represents buyer demand (reverse auction). Attributes: id, buyer_id (FK to User), item_name, quantity, unit, timeframe (datetime), notes (optional), status (enum: open/fulfilled/cancelled), created_at. Relationships: belongs to User (buyer), has many responses (farmers who clicked "I can supply").

- **Message**: Represents in-app chat. Attributes: id, conversation_id (group messages between 2 users), sender_id (FK to User), receiver_id (FK to User), content (text), timestamp, is_read (boolean), related_product_id (FK to Product, optional), related_request_id (FK to Request, optional). Relationships: belongs to User (sender and receiver), optionally linked to Product or Request.

- **Announcement**: Represents admin broadcasts. Attributes: id, admin_id (FK to User), title, content (text/html), target_audience (enum: all/farmers/buyers), is_important (boolean), expires_at (datetime, optional), created_at. Relationships: belongs to User (admin who created it).

- **PickupPoint**: Represents designated transaction locations. Attributes: id, location_name, address, operating_hours (text), contact_person, capacity (optional), status (enum: open/closed), created_at, updated_at. Relationships: referenced by Products (optional pickup_point_id FK).

- **Category**: Represents product classification. Attributes: id, name (string, e.g., "Vegetables", "Seafood", "Rice"), description (optional), created_by_admin_id (FK to User), created_at, updated_at. Relationships: has many Products. Initial categories: Vegetables, Seafood, Rice, Livestock, Other.

---

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: Farmers can create a complete product listing (with photo) in under 3 minutes on a mobile device
- **SC-002**: Buyers can browse products, find a specific item using search, and contact the seller in under 2 minutes
- **SC-003**: 90% of farmers (target: elderly with low digital literacy) successfully create their first listing with minimal guidance (≤5 prompts)
- **SC-004**: Price Board displays accurate average prices within 5% margin of manually calculated market averages
- **SC-005**: System supports 100 concurrent users (realistic for barangay of ~2000 residents with 5% active users) without performance degradation (<3 second page load)
- **SC-006**: 80% of buyer-seller conversations result in a coordinated transaction (pickup arranged) within first 5 messages
- **SC-007**: Zero security incidents (SQL injection, XSS, unauthorized access) in 3-month beta period
- **SC-008**: Admin can verify 10 user registrations in under 5 minutes
- **SC-009**: Product images load successfully on 3G connections (512kbps) within 10 seconds
- **SC-010**: Farmer income increases by 20% on average compared to pre-platform middleman prices (requires post-deployment survey)
- **SC-011**: Platform achieves 60% adoption among eligible farmers (those actively selling produce) within 6 months
- **SC-012**: Buyer satisfaction score ≥4/5 for "ease of finding products" and "trustworthiness of sellers"

---

## Assumptions

1. **User Access**: Target users (farmers/fisherfolk) own smartphones (Android primarily) with internet access, even if slow
2. **Barangay Support**: Barangay officials actively promote the platform and assist with initial user onboarding
3. **Verification Process**: Admins verify users by reviewing uploaded government-issued ID documents along with profile information (name, contact, role)
4. **Payment**: Transactions occur offline (cash on delivery/pickup). No digital payment integration in MVP
5. **Language**: Application uses English with Filipino/Visayan interface option planned for future (MVP starts with English)
6. **Internet Connectivity**: While optimized for low-bandwidth, users need at least intermittent 3G access to upload photos and browse
7. **Pickup Logistics**: Users handle their own transportation to pickup points or arrange delivery independently
8. **Dispute Resolution**: Admin mediates disputes manually via message history review (no automated arbitration)
9. **Market Scope**: Platform initially serves single barangay (Molave). Multi-barangay support is future enhancement
10. **Data Retention**: Product listings archived after 30 days of inactivity, conversations preserved indefinitely unless user requests deletion

---

## Out of Scope (Future Enhancements)

- **Payment Integration**: Digital payment (GCash, PayMaya) or escrow services
- **Rating System**: Buyer/seller ratings and reviews
- **Delivery Tracking**: GPS tracking or courier integration
- **Multi-Barangay Support**: Expanding beyond single barangay to regional marketplace
- **Mobile Apps**: Native iOS/Android apps (MVP is mobile-responsive web app)
- **Advanced Analytics**: Dashboards showing sales trends, popular products, seasonal patterns
- **Subscription Tiers**: Premium features for high-volume sellers
- **Internationalization**: Multi-language support (Tagalog, Cebuano, etc.)
- **API for Third Parties**: Allowing external apps to integrate with PAMABA data
- **Automated Verification**: SMS-based or biometric verification instead of manual admin ID review
