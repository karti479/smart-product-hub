# Smart Product Knowledge Hub - Deployment Guide

## Local Development

### Prerequisites
- Python 3.10+
- Node.js 18+
- Anthropic API Key

### Quick Start (5 minutes)

```bash
# 1. Clone and enter directory
git clone https://github.com/yourusername/smart-product-hub.git
cd smart-product-hub

# 2. Setup Backend
cd backend
cp .env.example .env
# Edit .env with your ANTHROPIC_API_KEY

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

python -m uvicorn main:app --reload
# Server runs on http://localhost:8000

# 3. Setup Frontend (in new terminal)
cd ../frontend
npm install
npm start
# App runs on http://localhost:3000

# 4. Setup MCP (optional, in new terminal)
cd ../mcp-servers
python setup_mcp_servers.py
```

Visit `http://localhost:3000` and try a search!

---

## Sample Data

The backend comes with sample documents in `backend/data/`:
- `SAMPLE_STRATEGY.md` - Product strategy
- `USER_RESEARCH.md` - User research findings

These are automatically indexed on first backend start.

---

## Production Deployment

### Option 1: AWS (Recommended)

#### Backend (Lambda + RDS)
```bash
# Install AWS CLI
aws configure

# Create Lambda function
serverless deploy

# Create RDS PostgreSQL for persistence
aws rds create-db-instance --db-instance-identifier smart-hub-db
```

#### Frontend (CloudFront + S3)
```bash
# Build frontend
cd frontend
npm run build

# Deploy to S3
aws s3 cp build/ s3://smart-hub-frontend/ --recursive

# Create CloudFront distribution
# - Origin: S3 bucket
# - Cache: 24 hours
```

### Option 2: Docker + Kubernetes

```dockerfile
# Dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY backend/requirements.txt .
RUN pip install -r requirements.txt

COPY backend/ .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Deploy:
```bash
docker build -t smart-hub-backend .
docker push gcr.io/your-project/smart-hub-backend

kubectl apply -f k8s/deployment.yaml
```

### Option 3: Heroku

```bash
# Create app
heroku create smart-hub

# Set environment
heroku config:set ANTHROPIC_API_KEY=your-key
heroku config:set DATABASE_URL=postgres://...

# Deploy
git push heroku main

# View logs
heroku logs --tail
```

---

## Environment Setup

### Backend Environment
```bash
# .env file
ANTHROPIC_API_KEY=sk-ant-...
ENVIRONMENT=production
DEBUG=False

# Database (Production)
DATABASE_URL=postgresql://user:pass@host/db

# Vector Database
CHROMA_DB_PATH=/mnt/shared/chroma_db

# Monitoring
SENTRY_DSN=https://...@sentry.io/...
DATADOG_API_KEY=...
```

### Frontend Environment
```bash
# .env file
REACT_APP_API_URL=https://api.smarthub.com
REACT_APP_ENVIRONMENT=production
```

---

## Database Migration

### PostgreSQL Setup
```sql
-- Create database
CREATE DATABASE smart_hub;

-- Create tables
CREATE TABLE documents (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    content TEXT,
    embedding_id VARCHAR(255),
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE searches (
    id SERIAL PRIMARY KEY,
    query TEXT,
    results_count INT,
    response_time_ms INT,
    created_at TIMESTAMP DEFAULT NOW()
);
```

---

## Scaling Strategy

### Horizontal Scaling
1. **Multiple Backend Instances**: Use load balancer (ALB, NGINX)
2. **Vector DB Scaling**: Move to Pinecone or Weaviate
3. **Frontend CDN**: CloudFront, Cloudflare
4. **LLM**: Use Anthropic's rate-limited API tier

### Vertical Scaling
1. Increase instance size
2. More GPU for embeddings
3. Increase vector DB memory

### Performance Optimization
1. **Caching**: Add Redis for search results
2. **Indexing**: Add database indexes
3. **Async**: Use task queues for slow operations
4. **Compression**: Enable gzip compression

---

## Monitoring & Logging

### Application Monitoring
```python
# Using Sentry
import sentry_sdk
sentry_sdk.init("your-sentry-dsn")

# Custom metrics
from prometheus_client import Counter, Histogram

search_counter = Counter('searches_total', 'Total searches')
search_duration = Histogram('search_duration_seconds', 'Search duration')
```

### Log Aggregation
```bash
# Using ELK Stack or CloudWatch
# All logs go to central repository
# Monitor errors, response times, user behavior
```

### Health Checks
```bash
# Endpoint for monitoring
GET /health
GET /api/status
```

---

## Backup & Recovery

### Database Backups
```bash
# Daily automated backups
# Retention: 30 days
# Test restores weekly
```

### Vector DB Backups
```bash
# Backup Chroma DB
tar -czf chroma_backup.tar.gz chroma_db/

# Store on S3
aws s3 cp chroma_backup.tar.gz s3://backups/
```

---

## Security

### API Security
- [ ] HTTPS/TLS for all traffic
- [ ] API key authentication
- [ ] Rate limiting (100 req/min)
- [ ] Input validation
- [ ] CORS properly configured

### Data Security
- [ ] Encrypt data at rest
- [ ] Encrypt data in transit
- [ ] Secure API key storage
- [ ] Access logging
- [ ] Regular security audits

### Infrastructure Security
- [ ] VPC isolation
- [ ] WAF rules
- [ ] DDoS protection
- [ ] Regular patching
- [ ] Security groups

---

## CI/CD Pipeline

### GitHub Actions
```yaml
# .github/workflows/deploy.yml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run tests
        run: pytest backend/tests/

  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to production
        run: |
          aws s3 sync frontend/build/ s3://bucket/
          serverless deploy --stage prod
```

---

## Troubleshooting

### Common Issues

**"ANTHROPIC_API_KEY not found"**
```bash
# Set environment variable
export ANTHROPIC_API_KEY="your-key"
# Or add to .env file
```

**"Vector DB connection failed"**
```bash
# Check Chroma is running and accessible
# Reset with: rm -rf chroma_db/
```

**"Frontend can't reach backend"**
```bash
# Check CORS is configured
# Verify backend is running on 8000
# Check firewall rules
```

---

## Support

- **Documentation**: [docs/](docs/)
- **Issues**: [GitHub Issues](https://github.com/yourusername/smart-product-hub/issues)
- **Discussion**: [GitHub Discussions](https://github.com/yourusername/smart-product-hub/discussions)

