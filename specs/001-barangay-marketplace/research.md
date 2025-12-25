# Technical Research: PAMABA Barangay Marketplace Platform

**Feature**: 001-barangay-marketplace  
**Date**: 2025-12-25  
**Purpose**: Research best practices for identified technical areas to inform implementation decisions

## Research Topic 1: Low-Bandwidth Image Optimization

### Context

Product images must load on 3G connections (<512kbps) within 10 seconds (SC-009). Target users in rural barangays with limited internet connectivity.

### Decision

**Use progressive JPEG with client-side lazy loading and server-side resizing**

### Rationale

- **WebP not chosen**: While WebP offers better compression, Safari support on older iOS devices (common in rural areas) is incomplete. JPEG has universal support.
- **Progressive JPEG chosen**: Loads in multiple passes (low-res preview first), provides perceived performance improvement matching Framer Motion animation goals.
- **Server-side resizing**: Generate 3 versions on upload (thumbnail 200px, medium 800px, full 1920px max). Serve appropriate size based on viewport.
- **Client-side lazy loading**: React Intersection Observer or native loading="lazy" prevents loading off-screen images.

### Alternatives Considered

- **WebP with JPEG fallback**: Added complexity for marginal gains. Universal JPEG simpler for XAMPP environment.
- **Cloud CDN (Cloudflare, Imgix)**: Out of scope for MVP per constitutional constraint (local hosting only).
- **Client-side compression before upload**: Shifts burden to user's device (slower on budget Android phones). Server-side more reliable.

### Implementation Notes

```php
// backend/utils/image_handler.php
function resizeAndOptimize($uploadedFile, $productId) {
    $sizes = [
        'thumb' => 200,
        'medium' => 800,
        'full' => 1920
    ];

    foreach ($sizes as $name => $maxWidth) {
        $img = imagecreatefromjpeg($uploadedFile);
        // Resize maintaining aspect ratio
        // Save as progressive JPEG with quality 85
        imagejpeg($img, "uploads/products/{$productId}_{$name}.jpg", 85, IMG_PROGRESSIVE);
    }
}
```

```typescript
// frontend/src/components/ProductCard.tsx
<img
  src={`/api/products/image/${product.id}_medium.jpg`}
  loading="lazy"
  alt={product.name}
  className="w-full h-48 object-cover"
/>
```

---

## Research Topic 2: PHP Session Security Best Practices

### Context

Session management chosen for authentication (clarification Q2). Must prevent session hijacking, fixation, and CSRF attacks in a public marketplace context.

### Decision

**Use PHP sessions with secure configuration, CSRF tokens, and 30-minute timeout**

### Rationale

- **Session timeout (30 min)**: Balances security with UX. Farmers may step away during listing creation. Auto-save drafts mitigate interruption.
- **HttpOnly + Secure flags**: Prevent JavaScript access (XSS protection) and require HTTPS in production.
- **SameSite=Strict**: Prevents CSRF attacks without additional token infrastructure for MVP.
- **Session regeneration**: On login and privilege escalation (e.g., buyer becoming verified seller).

### Alternatives Considered

- **JWT tokens**: Stateless but requires client-side storage (localStorage vulnerable to XSS, cookies have same issues as sessions). Session revocation (e.g., admin ban) harder with JWT.
- **15-minute timeout**: Too aggressive for farmers with slow typing/photo uploads.
- **Database-backed sessions**: Overkill for barangay scale (100 concurrent users). PHP file-based sessions sufficient.

### Implementation Notes

```php
// backend/config/session_config.php
ini_set('session.cookie_httponly', 1);
ini_set('session.cookie_secure', 1); // Production only (HTTPS)
ini_set('session.cookie_samesite', 'Strict');
ini_set('session.gc_maxlifetime', 1800); // 30 minutes
session_name('PAMABA_SESSION');
session_start();

// Regenerate on login
function loginUser($userId) {
    session_regenerate_id(true);
    $_SESSION['user_id'] = $userId;
    $_SESSION['created_at'] = time();
}

// Validate session age
function validateSession() {
    if (isset($_SESSION['created_at']) && (time() - $_SESSION['created_at'] > 1800)) {
        session_destroy();
        return false;
    }
    return true;
}
```

```typescript
// frontend/src/services/authService.ts
export const authService = {
  async login(username: string, password: string) {
    const response = await fetch("/api/auth/login", {
      method: "POST",
      credentials: "include", // Send cookies
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password }),
    });
    return response.json();
  },
};
```

---

## Research Topic 3: PHPMailer SMTP Configuration

### Context

Email notifications required (clarification Q1) for new messages, account verification, and announcements using SMTP/PHPMailer.

### Decision

**Use Gmail SMTP with app-specific password for development, provide fallback queue for production**

### Rationale

- **Gmail SMTP for dev**: Free, reliable, 500 emails/day sufficient for barangay scale (~50-100 notifications/day). App-specific password works with XAMPP.
- **Error handling**: Log failed emails to database table, admin dashboard shows failed notifications for manual follow-up.
- **No email queue in MVP**: Immediate send acceptable for barangay scale. Queue can be added post-deployment if performance issues arise.
- **Production migration path**: Document migration to SendGrid/Mailgun or barangay's own SMTP server in quickstart.md.

### Alternatives Considered

- **SendGrid free tier**: 100 emails/day too limiting if platform succeeds. Gmail 500/day more forgiving.
- **Local SMTP server (Postfix)**: Complex setup, likely blocked by ISP port 25 restrictions in rural areas.
- **Email queue (database-backed)**: Over-engineering for MVP. Barangay officials can manually resend failed verifications.

### Implementation Notes

```php
// backend/utils/email.php
use PHPMailer\PHPMailer\PHPMailer;

function sendEmail($to, $subject, $body) {
    $mail = new PHPMailer(true);

    try {
        // SMTP settings from .env
        $mail->isSMTP();
        $mail->Host = $_ENV['SMTP_HOST']; // smtp.gmail.com
        $mail->SMTPAuth = true;
        $mail->Username = $_ENV['SMTP_USER'];
        $mail->Password = $_ENV['SMTP_PASS']; // App-specific password
        $mail->SMTPSecure = PHPMailer::ENCRYPTION_STARTTLS;
        $mail->Port = 587;

        $mail->setFrom('noreply@pamaba.local', 'PAMABA Marketplace');
        $mail->addAddress($to);
        $mail->Subject = $subject;
        $mail->Body = $body;

        $mail->send();
        return true;
    } catch (Exception $e) {
        // Log to database for admin review
        logFailedEmail($to, $subject, $mail->ErrorInfo);
        return false;
    }
}
```

**.env.example**:

```
SMTP_HOST=smtp.gmail.com
SMTP_USER=pamaba.notifications@gmail.com
SMTP_PASS=your_app_specific_password_here
```

---

## Research Topic 4: MySQL Foreign Key CASCADE Rules

### Context

Spec requires data integrity (TR-008) with cascading deletes. Need to preserve conversations when product deleted (FR-014 edge case).

### Decision

**Use selective CASCADE: User deletion cascades, Product/Request deletion uses SET NULL for messages**

### Rationale

- **User deletion → CASCADE**: When admin bans a user, their products, requests, and sent messages should be removed (spam cleanup).
- **Product deletion → SET NULL**: Preserve message history per FR-014. `related_product_id` becomes NULL, UI shows "Product no longer available".
- **Request deletion → SET NULL**: Same logic as products. Buyers can delete fulfilled requests without losing negotiation history.
- **Announcement deletion → CASCADE**: Old announcements have no archival value. Clean deletion acceptable.

### Alternatives Considered

- **RESTRICT everywhere**: Prevents deletion if references exist. Frustrating UX (can't delete product with messages).
- **CASCADE everywhere**: Violates FR-014 requirement to preserve conversations.
- **Soft deletes**: Add `deleted_at` column. More complex queries (`WHERE deleted_at IS NULL`), eventual storage bloat. Overkill for barangay scale.

### Implementation Notes

```sql
-- User table (referenced by multiple tables)
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    -- ... other fields
) ENGINE=InnoDB;

-- Products table
CREATE TABLE products (
    id INT PRIMARY KEY AUTO_INCREMENT,
    seller_id INT NOT NULL,
    category_id INT,
    -- ... other fields
    FOREIGN KEY (seller_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE SET NULL
) ENGINE=InnoDB;

-- Messages table
CREATE TABLE messages (
    id INT PRIMARY KEY AUTO_INCREMENT,
    sender_id INT NOT NULL,
    receiver_id INT NOT NULL,
    related_product_id INT,
    related_request_id INT,
    -- ... other fields
    FOREIGN KEY (sender_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (receiver_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (related_product_id) REFERENCES products(id) ON DELETE SET NULL,
    FOREIGN KEY (related_request_id) REFERENCES requests(id) ON DELETE SET NULL
) ENGINE=InnoDB;
```

**Cascade Summary Table**:

| Parent → Child             | Cascade Rule | Rationale                                             |
| -------------------------- | ------------ | ----------------------------------------------------- |
| User → Products            | CASCADE      | User ban removes their listings                       |
| User → Messages (sender)   | CASCADE      | User ban removes their sent messages                  |
| User → Messages (receiver) | CASCADE      | User ban removes messages to them                     |
| User → Requests            | CASCADE      | User ban removes their requests                       |
| Product → Messages         | SET NULL     | Preserve chat history per FR-014                      |
| Request → Messages         | SET NULL     | Preserve negotiation history                          |
| Category → Products        | SET NULL     | Allow category deletion without removing products     |
| Admin → Announcements      | CASCADE      | Announcements are admin-owned, no preservation needed |

---

## Research Topic 5: React Context vs Redux for State Management

### Context

Constitution mandates React Hooks/Context API. Need to validate this scales to 100 concurrent users with real-time messaging (polling every 5 seconds).

### Decision

**Use React Context for auth, custom hooks for data fetching, no global state library**

### Rationale

- **Auth Context only**: User session, role, verification status. Updated infrequently (login/logout).
- **Component-level state**: Product listings, messages, requests fetched per page. No need for global cache.
- **Polling in useMessages hook**: Each conversation polls independently. 5-second interval acceptable for 100 users (20 requests/second to server, well within MySQL capacity).
- **Future WebSocket path**: Easy migration. Replace polling logic in useMessages hook, keep component interfaces unchanged.

### Alternatives Considered

- **Redux**: Overkill for PAMABA's simple data flow. Adds 50KB bundle size, learning curve for future barangay developers.
- **Zustand/Jotai**: Lightweight state libraries. Nice-to-have but unnecessary given Context + hooks suffice.
- **TanStack Query (React Query)**: Excellent caching/polling library. Adds 40KB, may over-complicate for farmers' slow connections. Consider post-MVP if performance issues emerge.

### Implementation Notes

```typescript
// frontend/src/context/AuthContext.tsx
interface AuthContextType {
  user: User | null;
  login: (username: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
  isAuthenticated: boolean;
}

export const AuthProvider = ({ children }: { children: ReactNode }) => {
  const [user, setUser] = useState<User | null>(null);

  useEffect(() => {
    // Check session on mount
    authService.checkSession().then(setUser);
  }, []);

  // ... login/logout logic

  return (
    <AuthContext.Provider
      value={{ user, login, logout, isAuthenticated: !!user }}
    >
      {children}
    </AuthContext.Provider>
  );
};
```

```typescript
// frontend/src/hooks/useMessages.ts
export function useMessages(conversationId: string | null) {
  const [messages, setMessages] = useState<Message[]>([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!conversationId) return;

    const fetchMessages = () => {
      messageService.getConversation(conversationId).then(setMessages);
    };

    fetchMessages(); // Initial load
    const interval = setInterval(fetchMessages, 5000); // Poll every 5s

    return () => clearInterval(interval);
  }, [conversationId]);

  return { messages, loading, sendMessage: messageService.send };
}
```

**Performance Validation**:

- 100 concurrent users, ~20 active conversations
- 20 conversations × 1 request/5s = 4 requests/second
- MySQL can handle 1000+ queries/second
- No performance bottleneck at barangay scale

---

## Summary of Decisions

| Topic              | Decision                         | Key Configuration                                             |
| ------------------ | -------------------------------- | ------------------------------------------------------------- |
| Image Optimization | Progressive JPEG + server resize | 3 sizes (200px, 800px, 1920px), quality 85, lazy loading      |
| Session Security   | PHP sessions, 30min timeout      | HttpOnly, Secure (prod), SameSite=Strict, regenerate on login |
| Email (SMTP)       | Gmail SMTP for dev               | 500 emails/day, app-specific password, error logging          |
| Foreign Keys       | Selective CASCADE                | User CASCADE, Product/Request SET NULL for messages           |
| State Management   | React Context + hooks            | Auth Context only, component-level state, polling in hooks    |

## Open Questions (for Implementation Phase)

1. **Image compression quality**: 85 chosen as baseline. May need adjustment based on real farmer photos (field testing needed).
2. **Session timeout UX**: Should platform show "Session expiring in 5 minutes" warning? Or silent re-login?
3. **Email retry logic**: Should failed emails retry automatically (e.g., 3 attempts with exponential backoff)?
4. **Price Board calculation**: Simple median chosen initially. May need weighted average if high-volume sellers dominate.

These questions don't block planning phase but should be addressed during Phase 2 (tasks) and implementation.
