# Data Model: Todo Application

## Overview
This document defines the data models for the Todo application, including user management, task tracking, and authentication entities.

## Entity: User

### Fields
- `id` (string/UUID, primary key): Unique identifier for the user
- `email` (string, unique, required): User's email address for authentication
- `name` (string, required): User's display name
- `password_hash` (string, required): BCrypt hash of the user's password
- `created_at` (datetime, required): Timestamp when the account was created
- `updated_at` (datetime, required): Timestamp when the account was last updated
- `last_login` (datetime, optional): Timestamp of the last successful login
- `is_active` (boolean, default: true): Whether the account is active

### Relationships
- One-to-many with Task (user has many tasks)

### Validation Rules
- Email must be a valid email format
- Name must be 1-100 characters
- Email must be unique across all users

## Entity: Task

### Fields
- `id` (string/UUID, primary key): Unique identifier for the task
- `user_id` (string/UUID, foreign key): Reference to the owning user
- `title` (string, required): Task title (max 200 characters)
- `description` (string, optional): Detailed task description (max 1000 characters)
- `status` (string, default: "pending"): Task status (values: "pending", "in_process", "completed")
- `priority` (string, default: "medium"): Task priority (values: "high", "medium", "low")
- `due_date` (datetime, optional): Deadline for the task completion
- `completed_at` (datetime, optional): Timestamp when the task was marked as completed
- `created_at` (datetime, required): Timestamp when the task was created
- `updated_at` (datetime, required): Timestamp when the task was last updated

### Relationships
- Many-to-one with User (task belongs to one user)

### Validation Rules
- Title must be 1-200 characters
- Description, if provided, must be ≤ 1000 characters
- Status must be one of the allowed values
- Priority must be one of the allowed values
- Due date, if provided, must be in the future

### State Transitions
- `pending` → `in_process`: When user starts working on the task
- `in_process` → `completed`: When user marks task as complete
- `completed` → `in_process`: When user undoes completion
- `in_process` → `pending`: When user stops working on the task

## Entity: Session (Authentication)

### Fields
- `id` (string/UUID, primary key): Unique identifier for the session
- `user_id` (string/UUID, foreign key): Reference to the user
- `token` (string, unique, required): JWT token string
- `expires_at` (datetime, required): Expiration timestamp for the token
- `created_at` (datetime, required): Timestamp when the session was created
- `last_accessed` (datetime, required): Timestamp of the last activity
- `device_info` (string, optional): Information about the device used
- `ip_address` (string, optional): IP address of the client

### Relationships
- Many-to-one with User (session belongs to one user)

### Validation Rules
- Token must be unique across all sessions
- Expires_at must be in the future

## Database Indexes

### Required Indexes
1. `idx_tasks_user_id`: Index on `tasks.user_id` for efficient user-based queries
2. `idx_tasks_status`: Index on `tasks.status` for efficient status-based filtering
3. `idx_users_email`: Index on `users.email` for efficient authentication lookups
4. `idx_sessions_token`: Index on `sessions.token` for efficient session validation

### Additional Recommended Indexes
1. `idx_tasks_due_date`: Index on `tasks.due_date` for deadline-based queries
2. `idx_tasks_created_at`: Index on `tasks.created_at` for chronological ordering

## Data Integrity Constraints

### Referential Integrity
- `tasks.user_id` references `users.id` with cascade delete
- If a user is deleted, all their tasks are automatically removed

### Business Rules
1. Users can only access their own tasks
2. Task titles must be unique within a user's task list (optional constraint)
3. Completed tasks cannot have a due date in the future
4. Users cannot have more than 1000 active tasks (optional limit)

## API Contract Considerations

### Request/Response Models

#### User Models
- `UserCreate`: email, name, password (excludes sensitive fields)
- `UserUpdate`: name, email (partial updates allowed)
- `UserResponse`: id, email, name, created_at, updated_at (excludes sensitive fields)

#### Task Models
- `TaskCreate`: title, description, priority, due_date (status defaults to "pending")
- `TaskUpdate`: title, description, status, priority, due_date (partial updates allowed)
- `TaskResponse`: all fields including computed fields like days_until_due

#### Authentication Models
- `LoginRequest`: email, password
- `LoginResponse`: user object, access token, refresh token
- `RegisterRequest`: name, email, password
- `RegisterResponse`: user object, access token

## Security Considerations

### Data Protection
- Passwords are never stored in plain text
- JWT tokens have limited lifespan
- Session data is encrypted at rest
- Sensitive fields are excluded from API responses

### Access Control
- All data access is filtered by user_id
- Authentication required for all data operations
- Role-based access control (RBAC) considerations for future expansion
- Rate limiting to prevent abuse

## Performance Considerations

### Query Optimization
- Use eager loading for related entities when needed
- Implement pagination for large result sets
- Cache frequently accessed data
- Optimize queries with proper indexing

### Storage Efficiency
- Use appropriate data types to minimize storage
- Compress large text fields if needed
- Archive old data to separate tables if needed
- Implement soft deletes for audit trails