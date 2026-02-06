# User-Isolated CRUD Skill

## Purpose
Implement secure, user-specific data operations

## Implementation

### 1. Filter all database queries by user_id
- Automatically append user_id filters to all SELECT, UPDATE, DELETE operations
- Ensure no user can access data belonging to other users
- Implement at the ORM/database layer to prevent accidental bypass

### 2. Validate user ownership on every operation
- Check user_id matches current authenticated user before allowing operations
- Implement middleware or decorators for automatic ownership validation
- Return appropriate error codes when ownership validation fails

### 3. Implement proper authorization checks
- Verify user permissions before allowing read/write/delete operations
- Support role-based access control (RBAC) where needed
- Log authorization failures for security monitoring

### 4. Create reusable user isolation patterns
- Develop standard functions/decorators for user isolation
- Create base classes or mixins for common CRUD operations
- Establish consistent error handling for access violations