# API Contracts: UI/UX Design Implementation

**Feature**: UI/UX Design Implementation
**Date**: 2026-02-05
**Related Plan**: [plan.md](../plan.md)

## Overview

This document defines the API contracts for the Todo application based on the UI/UX design specifications. The contracts specify the endpoints, request/response formats, and authentication requirements that the frontend and backend must implement.

## Authentication

All API endpoints (except authentication endpoints) require JWT authentication using the Authorization header:

```
Authorization: Bearer <jwt-token>
```

The JWT token is obtained during the login process and must be included in all subsequent requests to protected endpoints.

## Base URL

All API endpoints are prefixed with `/api` and accessed relative to the backend server URL.

## Common Response Format

All API responses follow this structure:

```json
{
  "success": true,
  "data": {},
  "message": "Optional message"
}
```

For error responses:

```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": {}
  }
}
```

## Endpoints

### Authentication Endpoints

#### POST /api/auth/register

Register a new user account.

**Request Body:**
```json
{
  "name": "string (required, 1-100 chars)",
  "email": "string (required, valid email)",
  "password": "string (required, min 8 chars)"
}
```

**Successful Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "user": {
      "id": "string (UUID)",
      "name": "string",
      "email": "string",
      "created_at": "ISO 8601 datetime"
    },
    "token": "string (JWT token)"
  }
}
```

**Error Responses:**
- 400: Validation error
- 409: Email already exists

#### POST /api/auth/login

Authenticate a user and return a JWT token.

**Request Body:**
```json
{
  "email": "string (required)",
  "password": "string (required)"
}
```

**Successful Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "user": {
      "id": "string (UUID)",
      "name": "string",
      "email": "string"
    },
    "token": "string (JWT token)"
  }
}
```

**Error Responses:**
- 400: Invalid credentials
- 401: Authentication failed

#### POST /api/auth/logout

Logout the current user (invalidate session).

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Successful Response (200 OK):**
```json
{
  "success": true,
  "message": "Successfully logged out"
}
```

#### GET /api/auth/me

Get information about the currently authenticated user.

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Successful Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "id": "string (UUID)",
    "name": "string",
    "email": "string",
    "created_at": "ISO 8601 datetime",
    "updated_at": "ISO 8601 datetime"
  }
}
```

**Error Responses:**
- 401: Unauthorized (invalid/expired token)

### Task Management Endpoints

#### GET /api/tasks

Retrieve all tasks for the authenticated user.

**Query Parameters:**
- `status` (optional): Filter by status ('in_process', 'pending', 'completed', 'all') - default: 'all'
- `priority` (optional): Filter by priority ('high', 'medium', 'low') - default: all
- `limit` (optional): Number of tasks to return - default: 50, max: 100
- `offset` (optional): Number of tasks to skip - default: 0

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Successful Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "tasks": [
      {
        "id": "string (UUID)",
        "title": "string",
        "description": "string (nullable)",
        "status": "string (values: 'in_process', 'pending', 'completed')",
        "priority": "string (values: 'high', 'medium', 'low')",
        "due_date": "ISO 8601 datetime (nullable)",
        "completed_at": "ISO 8601 datetime (nullable)",
        "created_at": "ISO 8601 datetime",
        "updated_at": "ISO 8601 datetime"
      }
    ],
    "pagination": {
      "total": "integer",
      "limit": "integer",
      "offset": "integer",
      "has_more": "boolean"
    }
  }
}
```

#### POST /api/tasks

Create a new task for the authenticated user.

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Request Body:**
```json
{
  "title": "string (required, 1-200 chars)",
  "description": "string (optional, 1-1000 chars)",
  "priority": "string (optional, default: 'medium', values: 'high', 'medium', 'low')",
  "due_date": "ISO 8601 datetime (optional)"
}
```

**Successful Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "id": "string (UUID)",
    "title": "string",
    "description": "string (nullable)",
    "status": "string (default: 'pending')",
    "priority": "string",
    "due_date": "ISO 8601 datetime (nullable)",
    "completed_at": "ISO 8601 datetime (nullable)",
    "created_at": "ISO 8601 datetime",
    "updated_at": "ISO 8601 datetime"
  }
}
```

**Error Responses:**
- 400: Validation error
- 401: Unauthorized

#### GET /api/tasks/{id}

Retrieve a specific task by ID.

**Path Parameters:**
- `id`: Task ID (required)

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Successful Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "id": "string (UUID)",
    "title": "string",
    "description": "string (nullable)",
    "status": "string",
    "priority": "string",
    "due_date": "ISO 8601 datetime (nullable)",
    "completed_at": "ISO 8601 datetime (nullable)",
    "created_at": "ISO 8601 datetime",
    "updated_at": "ISO 8601 datetime"
  }
}
```

**Error Responses:**
- 401: Unauthorized
- 403: Forbidden (task doesn't belong to user)
- 404: Task not found

#### PUT /api/tasks/{id}

Update a specific task by ID.

**Path Parameters:**
- `id`: Task ID (required)

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Request Body:**
```json
{
  "title": "string (optional, 1-200 chars)",
  "description": "string (optional, 1-1000 chars)",
  "status": "string (optional, values: 'in_process', 'pending', 'completed')",
  "priority": "string (optional, values: 'high', 'medium', 'low')",
  "due_date": "ISO 8601 datetime (optional)",
  "completed_at": "ISO 8601 datetime (optional)"
}
```

**Successful Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "id": "string (UUID)",
    "title": "string",
    "description": "string (nullable)",
    "status": "string",
    "priority": "string",
    "due_date": "ISO 8601 datetime (nullable)",
    "completed_at": "ISO 8601 datetime (nullable)",
    "created_at": "ISO 8601 datetime",
    "updated_at": "ISO 8601 datetime"
  }
}
```

**Error Responses:**
- 400: Validation error
- 401: Unauthorized
- 403: Forbidden (task doesn't belong to user)
- 404: Task not found

#### DELETE /api/tasks/{id}

Delete a specific task by ID.

**Path Parameters:**
- `id`: Task ID (required)

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Successful Response (200 OK):**
```json
{
  "success": true,
  "message": "Task deleted successfully"
}
```

**Error Responses:**
- 401: Unauthorized
- 403: Forbidden (task doesn't belong to user)
- 404: Task not found

#### PATCH /api/tasks/{id}/complete

Toggle the completion status of a specific task.

**Path Parameters:**
- `id`: Task ID (required)

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Request Body:**
```json
{
  "completed": "boolean (required)"
}
```

**Successful Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "id": "string (UUID)",
    "title": "string",
    "description": "string (nullable)",
    "status": "string",
    "priority": "string",
    "due_date": "ISO 8601 datetime (nullable)",
    "completed_at": "ISO 8601 datetime (nullable)",
    "created_at": "ISO 8601 datetime",
    "updated_at": "ISO 8601 datetime"
  }
}
```

**Error Responses:**
- 400: Validation error
- 401: Unauthorized
- 403: Forbidden (task doesn't belong to user)
- 404: Task not found

## Error Codes

Common error codes returned by the API:

- `AUTH_REQUIRED`: Authentication is required
- `INVALID_CREDENTIALS`: Provided credentials are invalid
- `TASK_NOT_FOUND`: Requested task does not exist
- `FORBIDDEN_ACCESS`: User does not have permission to access the resource
- `VALIDATION_ERROR`: Request data failed validation
- `INTERNAL_ERROR`: An unexpected error occurred

## Rate Limiting

All endpoints are subject to rate limiting to prevent abuse:

- Auth endpoints: 10 requests per minute per IP
- All other endpoints: 100 requests per minute per authenticated user

## CORS Policy

The API supports CORS for the following origins:
- `http://localhost:3000` (development)
- `http://localhost:3001` (alternative dev port)
- `https://yourdomain.com` (production)

## Security Headers

All API responses include security headers:
- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY`
- `X-XSS-Protection: 1; mode=block`