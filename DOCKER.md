# Docker Setup Guide

## Building the Docker Image
```bash
# Build the image
docker build -t langchain-app .

# View your images
docker images
```

## Running the Container

### Method 1: Using docker run

**Step 1: Create .env file**

**Windows PowerShell:**
```powershell
"OPENAI_API_KEY=your_key_here" | Out-File -FilePath .env -Encoding utf8
```

**Linux/Mac/Git Bash:**
```bash
echo "OPENAI_API_KEY=your_key_here" > .env
```

**Step 2: Run the container**

**Windows PowerShell:**
```powershell
docker run -d `
  --name langchain-app `
  -p 5000:5000 `
  --env-file .env `
  langchain-app
```

**Linux/Mac/Git Bash:**
```bash
docker run -d \
  --name langchain-app \
  -p 5000:5000 \
  --env-file .env \
  langchain-app
```

**View running containers:**
```bash
docker ps
```

### Method 2: Using docker-compose (Recommended - Works on All Platforms)
```bash
# Start the container
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the container
docker-compose down
```

## Testing Your Container

**Windows PowerShell:**
```powershell
# Health check
Invoke-WebRequest http://localhost:5000/health

# Ask a question
Invoke-RestMethod -Method Post -Uri http://localhost:5000/ask `
  -ContentType "application/json" `
  -Body '{"question": "What is Docker?"}'
```

**Linux/Mac (curl):**
```bash
# Health check
curl http://localhost:5000/health

# Ask a question
curl -X POST http://localhost:5000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is Docker?"}'
```

## Useful Docker Commands (Work on All Platforms)
```bash
# View logs
docker logs langchain-app

# Access container shell
docker exec -it langchain-app /bin/sh

# Stop container
docker stop langchain-app

# Remove container
docker rm langchain-app

# Remove image
docker rmi langchain-app
```

## Pushing to Docker Hub (Works on All Platforms)
```bash
# Login to Docker Hub
docker login

# Tag your image (replace 'your-username' with your Docker Hub username)
docker tag langchain-app your-username/langchain-app:latest

# Push to Docker Hub
docker push your-username/langchain-app:latest
```

## Platform-Specific Notes

### Windows Users:
- Use PowerShell (not CMD) for best compatibility
- Line continuation: use backtick `` ` `` instead of `\`
- Use `Invoke-WebRequest` or `Invoke-RestMethod` instead of `curl`

### Linux/Mac Users:
- Line continuation: use `\`
- `curl` is usually pre-installed
- Use bash or zsh

### All Platforms:
- `docker-compose` commands work identically
- Docker commands (build, run, ps, etc.) work the same
