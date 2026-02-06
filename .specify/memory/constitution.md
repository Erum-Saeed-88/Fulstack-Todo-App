<!--
Sync Impact Report:
- Version change: 1.0.0 → 1.1.0
- Modified principles: Added 6 specific principles for the Todo app
- Added sections: Security Requirements, Development Workflow
- Removed sections: None
- Templates requiring updates: ✅ Updated
- Follow-up TODOs: None
-->
# Todo Application Constitution

## Core Principles

### I. Specs First, Code Second
All development begins with a detailed specification document. Features must be fully planned and documented in the specs/ directory before any implementation work begins. This ensures clear requirements, reduces rework, and maintains project direction.

### II. Secure by Default
Security is built into every component from the ground up. All APIs require authentication, user data is isolated, and security best practices are followed without exception. No feature is considered complete without proper security implementation.

### III. User-Isolated Data
Every data operation must be filtered by the authenticated user's ID. Users can only access, modify, or delete their own data. This principle is enforced at both the application and database layers with no exceptions.

### IV. Type Safety Across Stacks
All data contracts between frontend and backend must be strictly typed. TypeScript interfaces must match backend models exactly, with runtime validation implemented to catch discrepancies early in the development cycle.

### V. Responsive Design Priority
All user interfaces must work seamlessly across mobile, tablet, and desktop devices. Mobile-first approach is mandatory, with responsive design patterns implemented from the initial development phase.

### VI. Test-Driven Development
Features must be developed using TDD methodology. Unit tests, integration tests, and end-to-end tests must be written before or alongside implementation code. All tests must pass before merging to main branch.

## Security Requirements

### Authentication & Authorization
- JWT tokens must be used for all API authentication
- Frontend and backend must share the same secret for token validation
- All API endpoints must validate user identity from token, not URL parameters
- Session management follows industry best practices

### Data Protection
- User data must be encrypted in transit using HTTPS
- Database connections must use SSL encryption
- Sensitive information must never be logged
- Passwords must be hashed using bcrypt or similar

## Development Workflow

### Tech Stack Mandates
- Frontend: Next.js 16+ with TypeScript and Tailwind CSS
- Backend: FastAPI with Python 3.9+
- Database: Neon PostgreSQL with SQLModel ORM
- Authentication: Better Auth with JWT implementation
- Package Manager: Use appropriate manager for each stack (npm/pip)

### Code Quality Standards
- All code must pass linting and formatting checks
- Type checking must pass without errors
- All new features require corresponding tests
- Code reviews are mandatory for all pull requests

### Branching Strategy
- Main branch is protected and only accepts PRs
- Feature branches must be created for all new work
- PRs must have at least one approval before merging
- Squash and merge strategy is preferred

## Governance

This constitution governs all development activities for the Todo application. All team members must adhere to these principles and guidelines. Amendments to this constitution require:

1. Proposal with clear rationale
2. Team discussion and feedback period
3. Approval from project lead
4. Update to all dependent documents

Changes to this constitution follow semantic versioning:
- MAJOR: Fundamental changes to development approach or tech stack
- MINOR: Addition of new principles or requirements
- PATCH: Clarifications, corrections, or minor adjustments

All specifications, plans, and tasks must align with these constitutional principles. Any deviation must be documented and approved through the amendment process.

**Version**: 1.1.0 | **Ratified**: 2026-02-05 | **Last Amended**: 2026-02-05