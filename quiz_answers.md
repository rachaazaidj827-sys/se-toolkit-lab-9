# SE Toolkit Hackathon - Task 1 Quiz Answers

## Question 1: Git Workflow
**Question:** Describe the Git workflow we followed during the labs from start to finish. Explain what happens at each stage.

**Answer:**
1. **Issue Creation**: Start with creating an issue on GitHub describing the feature/bug
2. **Branch Creation**: Create a feature branch from main (e.g., `feature/add-user-auth`)
3. **Code Changes**: Make commits with descriptive messages following conventional commits
4. **Pull Request**: Push branch and create PR with description
5. **Code Review**: Team reviews code, suggests changes
6. **Merge**: After approval, merge to main branch
7. **Deployment**: Changes are deployed automatically or manually

## Question 4: HTTP Request/Response
**Question:** Describe the main parts of an HTTP request and an HTTP response.

**Answer:**
**HTTP Request:**
- Method (GET, POST, PUT, DELETE)
- Path/URI (/api/users)
- Query parameters (?page=1&limit=10)
- Headers (Content-Type, Authorization)
- Body (JSON data for POST/PUT)

**HTTP Response:**
- Status code (200 OK, 404 Not Found, 500 Error)
- Headers (Content-Type, Cache-Control)
- Response body (HTML, JSON, etc.)

## Question 11: Docker vs Direct Installation
**Question:** What is Docker, and how is running an application with Docker different from running it directly with `uv` in a local Python environment?

**Answer:**
Docker is a containerization platform that packages applications with their dependencies into isolated containers.

**Differences:**
- **Isolation**: Docker containers isolate the app from host system
- **Dependencies**: Docker includes all dependencies in the container
- **Portability**: Same container runs identically on any system
- **Version Control**: Ensures consistent environment across dev/staging/production
- **Resource Management**: Containers can be limited in CPU/memory usage

Direct `uv` run uses host system's Python and dependencies, which may vary between machines.