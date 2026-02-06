# NextJS Development Skill

## Overview
NextJS is a popular React-based framework that enables functionality such as server-side rendering and generating static websites. This skill covers best practices for NextJS development including project setup, routing, API routes, styling, and deployment.

## Key Concepts

### 1. Project Structure
- Pages directory for routing
- Components for reusable UI elements
- Public folder for static assets
- Styles directory for global CSS

### 2. Routing
- File-based routing system
- Dynamic routes using brackets [param]
- Nested routes with folder structure
- Catch-all routes with [...param]

### 3. Data Fetching
- getStaticProps for static generation
- getServerSideProps for server-side rendering
- getStaticPaths for dynamic static generation
- SWR or React Query for client-side fetching

### 4. API Routes
- Serverless functions in the API directory
- Request and response handling
- Database connection best practices
- Middleware implementation

### 5. Styling
- CSS Modules for scoped styles
- Styled-jsx for component-scoped CSS
- Integration with Tailwind CSS
- Custom App and Document components

## Best Practices

### Performance Optimization
- Code splitting and lazy loading
- Image optimization with next/image
- Font optimization with next/font
- Bundle analysis and reduction

### SEO and Accessibility
- Meta tags and structured data
- Semantic HTML elements
- Proper heading hierarchy
- Accessibility attributes

### Deployment
- Static export vs server deployment
- Environment variable management
- CDN and asset optimization
- Continuous integration setup

## Common Patterns

### Layout Pattern
Using a layout wrapper to share UI across pages without re-rendering the entire page.

### HOC Pattern
Higher-order components for cross-cutting concerns like authentication.

### Custom Hooks
Encapsulating logic in reusable hooks for state management and side effects.

### Server Components (App Router)
Newer pattern for server-first rendering with React Server Components.