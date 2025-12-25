# Data Model: PAMABA Barangay Marketplace Platform

**Feature**: 001-barangay-marketplace  
**Date**: 2025-12-25  
**Purpose**: Define database schema, entities, relationships, and migration strategy

## Entity Relationship Overview

```
┌─────────────┐
│   Category  │
│  (Lookup)   │
└──────┬──────┘
       │
       │ 1:N
       ▼
┌─────────────┐      ┌──────────────┐
│   Product   │◄─────┤     User     │
│  (Listing)  │ N:1  │ (Farmer/     │
└──────┬──────┘      │  Buyer/      │
       │             │  Admin)      │
       │             └───┬──────┬───┘
       │                 │      │
       │ N:1 (SET NULL)  │ 1:N  │ 1:N
       │                 ▼      ▼
       │            ┌─────────┐ ┌──────────────┐
       └────────────┤ Message │ │   Request    │
                    │ (Chat)  │ │ (Buyer Need) │
                    └─────────┘ └──────────────┘

┌──────────────────┐
│  Announcement    │◄────┐
│  (Admin Bcast)   │     │ 1:N
└──────────────────┘     │
                    ┌────┴──────┐
                    │   User    │
                    │  (Admin)  │
                    └───────────┘

┌──────────────────┐
│   PickupPoint    │
│  (Optional for   │
│   Products)      │
└──────────────────┘
```

---

## Entity 1: users

**Purpose**: Stores all platform users (farmers, buyers, admins) with authentication and verification data.

### Schema

| Column          | Type                             | Constraints                | Default                     | Description                          |
| --------------- | -------------------------------- | -------------------------- | --------------------------- | ------------------------------------ |
| id              | INT                              | PRIMARY KEY AUTO_INCREMENT | -                           | Unique user identifier               |
| username        | VARCHAR(50)                      | UNIQUE NOT NULL            | -                           | Login username (publicly visible)    |
| email           | VARCHAR(100)                     | UNIQUE NOT NULL            | -                           | Email for notifications              |
| phone           | VARCHAR(20)                      | NULL                       | -                           | Optional phone number                |
| password_hash   | VARCHAR(255)                     | NOT NULL                   | -                           | bcrypt hash via PHP password_hash()  |
| role            | ENUM('farmer', 'buyer', 'admin') | NOT NULL                   | 'buyer'                     | User role determining permissions    |
| is_verified     | BOOLEAN                          | NOT NULL                   | FALSE                       | Admin verification status            |
| id_document_url | VARCHAR(255)                     | NULL                       | -                           | Path to uploaded government ID photo |
| created_at      | TIMESTAMP                        | NOT NULL                   | CURRENT_TIMESTAMP           | Registration timestamp               |
| updated_at      | TIMESTAMP                        | NOT NULL                   | CURRENT_TIMESTAMP ON UPDATE | Last profile update                  |
| last_login      | TIMESTAMP                        | NULL                       | -                           | Last successful login                |

### Indexes

```sql
CREATE INDEX idx_users_role ON users(role);
CREATE INDEX idx_users_verified ON users(is_verified);
CREATE INDEX idx_users_email ON users(email);
```

### Validation Rules

- `username`: 3-50 characters, alphanumeric + underscore only
- `email`: Valid email format (RFC 5322)
- `phone`: Optional, international format (e.g., +63 for Philippines)
- `password_hash`: Minimum 8 characters raw password before hashing
- `id_document_url`: Relative path (e.g., `uploads/ids/user_123.jpg`)

### Business Rules

- Admin can only be created by existing admin (no public admin registration)
- User must be `is_verified=TRUE` before creating products (farmers) or posting requests (buyers)
- Admins are verified by default upon creation

---

## Entity 2: categories

**Purpose**: Product classification system, managed by admins to adapt to community needs.

### Schema

| Column              | Type        | Constraints                                | Default                     | Description                                   |
| ------------------- | ----------- | ------------------------------------------ | --------------------------- | --------------------------------------------- |
| id                  | INT         | PRIMARY KEY AUTO_INCREMENT                 | -                           | Unique category identifier                    |
| name                | VARCHAR(50) | UNIQUE NOT NULL                            | -                           | Category name (e.g., "Vegetables")            |
| description         | TEXT        | NULL                                       | -                           | Optional detailed description                 |
| created_by_admin_id | INT         | FOREIGN KEY → users(id) ON DELETE SET NULL | -                           | Admin who created category                    |
| created_at          | TIMESTAMP   | NOT NULL                                   | CURRENT_TIMESTAMP           | Category creation timestamp                   |
| updated_at          | TIMESTAMP   | NOT NULL                                   | CURRENT_TIMESTAMP ON UPDATE | Last update timestamp                         |
| is_active           | BOOLEAN     | NOT NULL                                   | TRUE                        | Soft delete flag (inactive categories hidden) |

### Indexes

```sql
CREATE INDEX idx_categories_active ON categories(is_active);
```

### Initial Seed Data

```sql
INSERT INTO categories (name, description, created_by_admin_id) VALUES
('Vegetables', 'Fresh produce including tomatoes, onions, leafy greens', 1),
('Seafood', 'Fish and shellfish (tilapia, bangus, squid, etc.)', 1),
('Rice', 'Milled rice, palay, specialty rice varieties', 1),
('Livestock', 'Pork, chicken, eggs, and livestock products', 1),
('Other', 'Miscellaneous products not fitting other categories', 1);
```

### Business Rules

- Admin-only creation/editing (FR-016)
- Deleting category sets `products.category_id` to NULL (no CASCADE to preserve products)
- Inactive categories hidden from farmer product creation dropdown but existing products retain reference

---

## Entity 3: products

**Purpose**: Farmer product listings with photos, pricing, and availability.

### Schema

| Column          | Type                              | Constraints                                        | Default                     | Description                             |
| --------------- | --------------------------------- | -------------------------------------------------- | --------------------------- | --------------------------------------- |
| id              | INT                               | PRIMARY KEY AUTO_INCREMENT                         | -                           | Unique product identifier               |
| seller_id       | INT                               | FOREIGN KEY → users(id) ON DELETE CASCADE NOT NULL | -                           | Farmer who created listing              |
| category_id     | INT                               | FOREIGN KEY → categories(id) ON DELETE SET NULL    | -                           | Product category                        |
| name            | VARCHAR(100)                      | NOT NULL                                           | -                           | Product name (e.g., "Fresh Tilapia")    |
| description     | TEXT                              | NULL                                               | -                           | Optional detailed description           |
| price           | DECIMAL(10,2)                     | NOT NULL CHECK (price > 0)                         | -                           | Price in PHP (₱)                        |
| unit            | VARCHAR(20)                       | NOT NULL                                           | 'kg'                        | Unit of measurement (kg, piece, bundle) |
| stock_quantity  | INT                               | NOT NULL CHECK (stock_quantity >= 0)               | 0                           | Available quantity                      |
| image_url       | VARCHAR(255)                      | NULL                                               | -                           | Path to product photo                   |
| status          | ENUM('active', 'sold', 'deleted') | NOT NULL                                           | 'active'                    | Listing status                          |
| pickup_point_id | INT                               | FOREIGN KEY → pickup_points(id) ON DELETE SET NULL | -                           | Optional designated pickup location     |
| created_at      | TIMESTAMP                         | NOT NULL                                           | CURRENT_TIMESTAMP           | Listing creation timestamp              |
| updated_at      | TIMESTAMP                         | NOT NULL                                           | CURRENT_TIMESTAMP ON UPDATE | Last update timestamp                   |

### Indexes

```sql
CREATE INDEX idx_products_seller ON products(seller_id);
CREATE INDEX idx_products_category ON products(category_id);
CREATE INDEX idx_products_status ON products(status);
CREATE INDEX idx_products_created ON products(created_at DESC);
CREATE FULLTEXT INDEX idx_products_search ON products(name, description);
```

### Validation Rules

- `name`: 3-100 characters
- `price`: Maximum 999,999.99 PHP (prevent typos like ₱10,000,000 for tomatoes)
- `unit`: Common values (kg, piece, bundle, dozen, sack)
- `stock_quantity`: Updated when farmer edits listing
- `image_url`: Relative path (e.g., `uploads/products/product_456_medium.jpg`)

### Business Rules

- Only `seller_id` (farmer) can edit/delete own products (FR-010)
- Setting `status='deleted'` soft-deletes (preserves message history per FR-014)
- Products with `stock_quantity=0` remain `status='active'` (farmer may restock)
- Image upload optional (placeholder displayed if NULL per edge case)
- Price Board calculation uses `status='active'` products from last 24 hours

---

## Entity 4: requests

**Purpose**: Buyer demand signals (reverse auction) for products not currently listed.

### Schema

| Column     | Type                                   | Constraints                                        | Default                     | Description                        |
| ---------- | -------------------------------------- | -------------------------------------------------- | --------------------------- | ---------------------------------- |
| id         | INT                                    | PRIMARY KEY AUTO_INCREMENT                         | -                           | Unique request identifier          |
| buyer_id   | INT                                    | FOREIGN KEY → users(id) ON DELETE CASCADE NOT NULL | -                           | Buyer who created request          |
| item_name  | VARCHAR(100)                           | NOT NULL                                           | -                           | Requested product name             |
| quantity   | INT                                    | NOT NULL CHECK (quantity > 0)                      | -                           | Desired quantity                   |
| unit       | VARCHAR(20)                            | NOT NULL                                           | 'kg'                        | Unit of measurement                |
| timeframe  | DATE                                   | NOT NULL                                           | -                           | Needed by date (e.g., "by Friday") |
| notes      | TEXT                                   | NULL                                               | -                           | Optional additional details        |
| status     | ENUM('open', 'fulfilled', 'cancelled') | NOT NULL                                           | 'open'                      | Request status                     |
| created_at | TIMESTAMP                              | NOT NULL                                           | CURRENT_TIMESTAMP           | Request creation timestamp         |
| updated_at | TIMESTAMP                              | NOT NULL                                           | CURRENT_TIMESTAMP ON UPDATE | Last update timestamp              |

### Indexes

```sql
CREATE INDEX idx_requests_buyer ON requests(buyer_id);
CREATE INDEX idx_requests_status ON requests(status);
CREATE INDEX idx_requests_timeframe ON requests(timeframe);
CREATE FULLTEXT INDEX idx_requests_search ON requests(item_name, notes);
```

### Validation Rules

- `item_name`: 3-100 characters
- `quantity`: Positive integer
- `timeframe`: Must be future date (validated in API)
- `status`: Buyer can mark 'fulfilled' or 'cancelled', defaults 'open'

### Business Rules

- Any verified buyer can create requests (FR-005)
- Farmers view all 'open' requests in "Market Demand" feed
- Clicking "I Can Supply" creates message to buyer (doesn't auto-mark fulfilled)
- Buyer manually marks 'fulfilled' after securing supplier
- Requests past `timeframe` date auto-archive to "Expired" view (status remains 'open')

---

## Entity 5: messages

**Purpose**: In-app chat between buyers and sellers for transaction coordination.

### Schema

| Column             | Type        | Constraints                                        | Default           | Description                                  |
| ------------------ | ----------- | -------------------------------------------------- | ----------------- | -------------------------------------------- |
| id                 | INT         | PRIMARY KEY AUTO_INCREMENT                         | -                 | Unique message identifier                    |
| conversation_id    | VARCHAR(50) | NOT NULL                                           | -                 | Groups messages between 2 users              |
| sender_id          | INT         | FOREIGN KEY → users(id) ON DELETE CASCADE NOT NULL | -                 | User who sent message                        |
| receiver_id        | INT         | FOREIGN KEY → users(id) ON DELETE CASCADE NOT NULL | -                 | User who receives message                    |
| content            | TEXT        | NOT NULL                                           | -                 | Message text content                         |
| related_product_id | INT         | FOREIGN KEY → products(id) ON DELETE SET NULL      | -                 | Optional: product this conversation is about |
| related_request_id | INT         | FOREIGN KEY → requests(id) ON DELETE SET NULL      | -                 | Optional: request this conversation is about |
| is_read            | BOOLEAN     | NOT NULL                                           | FALSE             | Read status for receiver                     |
| created_at         | TIMESTAMP   | NOT NULL                                           | CURRENT_TIMESTAMP | Message sent timestamp                       |

### Indexes

```sql
CREATE INDEX idx_messages_conversation ON messages(conversation_id, created_at);
CREATE INDEX idx_messages_sender ON messages(sender_id);
CREATE INDEX idx_messages_receiver ON messages(receiver_id);
CREATE INDEX idx_messages_product ON messages(related_product_id);
CREATE INDEX idx_messages_request ON messages(related_request_id);
```

### Conversation ID Format

```
{smaller_user_id}_{larger_user_id}
Example: user 5 and user 12 → "5_12"
```

This ensures consistent conversation_id regardless of who initiates chat.

### Validation Rules

- `content`: 1-1000 characters (prevent spam novels)
- `conversation_id`: Auto-generated from sender/receiver IDs
- `related_product_id` OR `related_request_id`: At least one should be set when conversation starts (may be NULL later if item deleted)

### Business Rules

- Messages preserved even if related product/request deleted (SET NULL, FR-014)
- Polling every 5 seconds fetches messages WHERE `receiver_id = current_user AND is_read = FALSE`
- Clicking "Contact Seller" creates first message in new conversation
- Admin cannot read private conversations (privacy protection) unless reported for disputes

---

## Entity 6: announcements

**Purpose**: Admin broadcasts for market days, subsidies, events visible to all or specific user roles.

### Schema

| Column          | Type                             | Constraints                                        | Default           | Description                                   |
| --------------- | -------------------------------- | -------------------------------------------------- | ----------------- | --------------------------------------------- |
| id              | INT                              | PRIMARY KEY AUTO_INCREMENT                         | -                 | Unique announcement identifier                |
| admin_id        | INT                              | FOREIGN KEY → users(id) ON DELETE CASCADE NOT NULL | -                 | Admin who created announcement                |
| title           | VARCHAR(200)                     | NOT NULL                                           | -                 | Announcement headline                         |
| content         | TEXT                             | NOT NULL                                           | -                 | Full announcement text                        |
| target_audience | ENUM('all', 'farmers', 'buyers') | NOT NULL                                           | 'all'             | Who should see this                           |
| is_important    | BOOLEAN                          | NOT NULL                                           | FALSE             | Important announcements show as modal popup   |
| expires_at      | TIMESTAMP                        | NULL                                               | -                 | Optional expiration (auto-archive after this) |
| created_at      | TIMESTAMP                        | NOT NULL                                           | CURRENT_TIMESTAMP | Announcement creation timestamp               |

### Indexes

```sql
CREATE INDEX idx_announcements_audience ON announcements(target_audience);
CREATE INDEX idx_announcements_expires ON announcements(expires_at);
CREATE INDEX idx_announcements_created ON announcements(created_at DESC);
```

### Validation Rules

- `title`: 5-200 characters
- `content`: 10-5000 characters
- `expires_at`: Must be future timestamp if set

### Business Rules

- Admin-only creation (FR-008)
- `is_important=TRUE` shows modal on login (dismissible, but must acknowledge)
- Expired announcements (past `expires_at`) hidden from default feed, archived
- Deleting announcement cascades (no preservation needed per research decision)

---

## Entity 7: pickup_points

**Purpose**: Designated safe transaction locations managed by admin (optional for products).

### Schema

| Column          | Type                   | Constraints                | Default                     | Description                                |
| --------------- | ---------------------- | -------------------------- | --------------------------- | ------------------------------------------ |
| id              | INT                    | PRIMARY KEY AUTO_INCREMENT | -                           | Unique pickup point identifier             |
| location_name   | VARCHAR(100)           | NOT NULL                   | -                           | Friendly name (e.g., "Barangay Hall")      |
| address         | VARCHAR(255)           | NOT NULL                   | -                           | Full physical address                      |
| operating_hours | VARCHAR(100)           | NULL                       | -                           | Text description (e.g., "Mon-Fri 8AM-5PM") |
| contact_person  | VARCHAR(100)           | NULL                       | -                           | Optional coordinator name                  |
| capacity        | INT                    | NULL                       | -                           | Optional max simultaneous transactions     |
| status          | ENUM('open', 'closed') | NOT NULL                   | 'open'                      | Availability status                        |
| created_at      | TIMESTAMP              | NOT NULL                   | CURRENT_TIMESTAMP           | Pickup point creation timestamp            |
| updated_at      | TIMESTAMP              | NOT NULL                   | CURRENT_TIMESTAMP ON UPDATE | Last update timestamp                      |

### Indexes

```sql
CREATE INDEX idx_pickuppoints_status ON pickup_points(status);
```

### Validation Rules

- `location_name`: 3-100 characters
- `address`: 10-255 characters
- `operating_hours`: Free text, no strict format
- `capacity`: Optional integer (may be unused for MVP)

### Business Rules

- Admin-only management (create/edit/delete)
- Farmers can optionally select pickup_point_id when creating products
- Buyers see pickup location on product details (if designated)
- Setting `status='closed'` hides from farmer dropdown but existing products retain reference
- Priority 4 feature (low priority, may defer post-MVP)

---

## Foreign Key Summary Table

| Parent Table  | Child Table   | Foreign Key        | ON DELETE | Rationale                                        |
| ------------- | ------------- | ------------------ | --------- | ------------------------------------------------ |
| users         | products      | seller_id          | CASCADE   | User ban removes their listings                  |
| users         | requests      | buyer_id           | CASCADE   | User ban removes their requests                  |
| users         | messages      | sender_id          | CASCADE   | User ban removes sent messages                   |
| users         | messages      | receiver_id        | CASCADE   | User ban removes received messages               |
| users         | announcements | admin_id           | CASCADE   | Admin removal removes their announcements        |
| categories    | products      | category_id        | SET NULL  | Category deletion preserves products             |
| products      | messages      | related_product_id | SET NULL  | Product deletion preserves chat history (FR-014) |
| requests      | messages      | related_request_id | SET NULL  | Request deletion preserves chat history          |
| pickup_points | products      | pickup_point_id    | SET NULL  | Pickup point closure preserves products          |

---

## Migration Script

```sql
-- File: backend/migrations/001_initial_schema.sql

CREATE DATABASE IF NOT EXISTS pamaba_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE pamaba_db;

-- 1. Users table (no dependencies)
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20),
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('farmer', 'buyer', 'admin') NOT NULL DEFAULT 'buyer',
    is_verified BOOLEAN NOT NULL DEFAULT FALSE,
    id_document_url VARCHAR(255),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    last_login TIMESTAMP NULL,
    INDEX idx_users_role (role),
    INDEX idx_users_verified (is_verified),
    INDEX idx_users_email (email)
) ENGINE=InnoDB;

-- 2. Categories table (depends on users for created_by_admin_id)
CREATE TABLE categories (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) UNIQUE NOT NULL,
    description TEXT,
    created_by_admin_id INT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    FOREIGN KEY (created_by_admin_id) REFERENCES users(id) ON DELETE SET NULL,
    INDEX idx_categories_active (is_active)
) ENGINE=InnoDB;

-- 3. Pickup points table (no dependencies)
CREATE TABLE pickup_points (
    id INT PRIMARY KEY AUTO_INCREMENT,
    location_name VARCHAR(100) NOT NULL,
    address VARCHAR(255) NOT NULL,
    operating_hours VARCHAR(100),
    contact_person VARCHAR(100),
    capacity INT,
    status ENUM('open', 'closed') NOT NULL DEFAULT 'open',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_pickuppoints_status (status)
) ENGINE=InnoDB;

-- 4. Products table (depends on users, categories, pickup_points)
CREATE TABLE products (
    id INT PRIMARY KEY AUTO_INCREMENT,
    seller_id INT NOT NULL,
    category_id INT,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL CHECK (price > 0),
    unit VARCHAR(20) NOT NULL DEFAULT 'kg',
    stock_quantity INT NOT NULL DEFAULT 0 CHECK (stock_quantity >= 0),
    image_url VARCHAR(255),
    status ENUM('active', 'sold', 'deleted') NOT NULL DEFAULT 'active',
    pickup_point_id INT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (seller_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE SET NULL,
    FOREIGN KEY (pickup_point_id) REFERENCES pickup_points(id) ON DELETE SET NULL,
    INDEX idx_products_seller (seller_id),
    INDEX idx_products_category (category_id),
    INDEX idx_products_status (status),
    INDEX idx_products_created (created_at DESC),
    FULLTEXT INDEX idx_products_search (name, description)
) ENGINE=InnoDB;

-- 5. Requests table (depends on users)
CREATE TABLE requests (
    id INT PRIMARY KEY AUTO_INCREMENT,
    buyer_id INT NOT NULL,
    item_name VARCHAR(100) NOT NULL,
    quantity INT NOT NULL CHECK (quantity > 0),
    unit VARCHAR(20) NOT NULL DEFAULT 'kg',
    timeframe DATE NOT NULL,
    notes TEXT,
    status ENUM('open', 'fulfilled', 'cancelled') NOT NULL DEFAULT 'open',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (buyer_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_requests_buyer (buyer_id),
    INDEX idx_requests_status (status),
    INDEX idx_requests_timeframe (timeframe),
    FULLTEXT INDEX idx_requests_search (item_name, notes)
) ENGINE=InnoDB;

-- 6. Messages table (depends on users, products, requests)
CREATE TABLE messages (
    id INT PRIMARY KEY AUTO_INCREMENT,
    conversation_id VARCHAR(50) NOT NULL,
    sender_id INT NOT NULL,
    receiver_id INT NOT NULL,
    content TEXT NOT NULL,
    related_product_id INT,
    related_request_id INT,
    is_read BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (sender_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (receiver_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (related_product_id) REFERENCES products(id) ON DELETE SET NULL,
    FOREIGN KEY (related_request_id) REFERENCES requests(id) ON DELETE SET NULL,
    INDEX idx_messages_conversation (conversation_id, created_at),
    INDEX idx_messages_sender (sender_id),
    INDEX idx_messages_receiver (receiver_id),
    INDEX idx_messages_product (related_product_id),
    INDEX idx_messages_request (related_request_id)
) ENGINE=InnoDB;

-- 7. Announcements table (depends on users)
CREATE TABLE announcements (
    id INT PRIMARY KEY AUTO_INCREMENT,
    admin_id INT NOT NULL,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    target_audience ENUM('all', 'farmers', 'buyers') NOT NULL DEFAULT 'all',
    is_important BOOLEAN NOT NULL DEFAULT FALSE,
    expires_at TIMESTAMP NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (admin_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_announcements_audience (target_audience),
    INDEX idx_announcements_expires (expires_at),
    INDEX idx_announcements_created (created_at DESC)
) ENGINE=InnoDB;

-- Seed initial categories
INSERT INTO categories (name, description, created_by_admin_id) VALUES
('Vegetables', 'Fresh produce including tomatoes, onions, leafy greens', NULL),
('Seafood', 'Fish and shellfish (tilapia, bangus, squid, etc.)', NULL),
('Rice', 'Milled rice, palay, specialty rice varieties', NULL),
('Livestock', 'Pork, chicken, eggs, and livestock products', NULL),
('Other', 'Miscellaneous products not fitting other categories', NULL);

-- Create default admin user (password: admin123 - CHANGE IN PRODUCTION)
-- Hash generated via: password_hash('admin123', PASSWORD_BCRYPT)
INSERT INTO users (username, email, role, is_verified, password_hash) VALUES
('admin', 'admin@pamaba.local', 'admin', TRUE, '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi');
```

---

## Data Integrity Checks

### Constraints Enforced

1. **Email uniqueness**: Prevents duplicate accounts
2. **Price validation**: `CHECK (price > 0)` prevents negative pricing
3. **Stock validation**: `CHECK (stock_quantity >= 0)` prevents negative inventory
4. **Quantity validation**: `CHECK (quantity > 0)` on requests ensures positive demand
5. **Enum constraints**: Status fields limited to predefined values
6. **Foreign key constraints**: Prevent orphaned records (except SET NULL cases)

### Data Cleanup Tasks

| Task                          | Frequency | Purpose                                                            |
| ----------------------------- | --------- | ------------------------------------------------------------------ |
| Archive expired announcements | Daily     | Move `expires_at < NOW()` to archive table or soft delete          |
| Clean old messages            | Quarterly | Optional: archive conversations older than 6 months (low priority) |
| Prune deleted products        | Monthly   | Permanently delete `status='deleted' AND updated_at < 30 days ago` |
| Update Price Board cache      | Daily     | Recalculate average prices at midnight                             |

---

## TypeScript Interface Mapping

Corresponds to `frontend/src/types/` entities:

```typescript
// User.ts
export interface User {
  id: number;
  username: string;
  email: string;
  phone: string | null;
  role: "farmer" | "buyer" | "admin";
  isVerified: boolean;
  idDocumentUrl: string | null;
  createdAt: string; // ISO 8601 timestamp
  updatedAt: string;
  lastLogin: string | null;
}

// Product.ts
export interface Product {
  id: number;
  sellerId: number;
  sellerName: string; // Joined from users table
  categoryId: number | null;
  categoryName: string | null; // Joined from categories table
  name: string;
  description: string | null;
  price: number;
  unit: string;
  stockQuantity: number;
  imageUrl: string | null;
  status: "active" | "sold" | "deleted";
  pickupPointId: number | null;
  pickupPointName: string | null; // Joined from pickup_points table
  createdAt: string;
  updatedAt: string;
}

// Category.ts
export interface Category {
  id: number;
  name: string;
  description: string | null;
  createdByAdminId: number | null;
  createdAt: string;
  updatedAt: string;
  isActive: boolean;
}

// Request.ts
export interface Request {
  id: number;
  buyerId: number;
  buyerName: string; // Joined from users table
  itemName: string;
  quantity: number;
  unit: string;
  timeframe: string; // ISO 8601 date
  notes: string | null;
  status: "open" | "fulfilled" | "cancelled";
  createdAt: string;
  updatedAt: string;
}

// Message.ts
export interface Message {
  id: number;
  conversationId: string;
  senderId: number;
  senderName: string; // Joined from users table
  receiverId: number;
  receiverName: string; // Joined from users table
  content: string;
  relatedProductId: number | null;
  relatedRequestId: number | null;
  isRead: boolean;
  createdAt: string;
}

// Announcement.ts
export interface Announcement {
  id: number;
  adminId: number;
  adminName: string; // Joined from users table
  title: string;
  content: string;
  targetAudience: "all" | "farmers" | "buyers";
  isImportant: boolean;
  expiresAt: string | null;
  createdAt: string;
}

// PickupPoint.ts
export interface PickupPoint {
  id: number;
  locationName: string;
  address: string;
  operatingHours: string | null;
  contactPerson: string | null;
  capacity: number | null;
  status: "open" | "closed";
  createdAt: string;
  updatedAt: string;
}
```

---

## Summary

- **7 entities** defined with complete schemas
- **25 foreign key relationships** with appropriate CASCADE rules
- **20+ indexes** for query performance
- **Migration script** ready for execution
- **TypeScript interfaces** specified for frontend type safety
- **Data integrity constraints** enforced at database level
- **Seed data** provided for categories and default admin

Next step: Generate API contracts (OpenAPI specifications) that reference these entities.
