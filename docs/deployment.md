# Deployment Guide

This guide covers deploying the templates to production environments.

## Pre-Deployment Checklist

- [ ] Update all secrets and environment variables
- [ ] Enable HTTPS/SSL
- [ ] Configure CORS properly
- [ ] Set up proper error handling
- [ ] Enable rate limiting
- [ ] Configure backups
- [ ] Set up monitoring
- [ ] Review security settings
- [ ] Test in staging environment
- [ ] Prepare rollback plan

## Environment Variables

Never commit secrets! Use environment variables:

```bash
# Production .env example
NODE_ENV=production
DATABASE_URL=postgresql://user:pass@host:5432/db
SECRET_KEY=<generated-secret>
ALLOWED_HOSTS=yourdomain.com
CORS_ORIGINS=https://yourdomain.com
```

## Deployment Options

### 1. Docker Deployment

#### Build Production Images

```bash
# Build
docker build -t myapp-backend ./backend
docker build -t myapp-frontend ./frontend

# Tag for registry
docker tag myapp-backend registry.example.com/myapp-backend:latest
docker tag myapp-frontend registry.example.com/myapp-frontend:latest

# Push
docker push registry.example.com/myapp-backend:latest
docker push registry.example.com/myapp-frontend:latest
```

#### Docker Compose Production

```yaml
# docker-compose.prod.yml
version: '3.8'
services:
  backend:
    image: registry.example.com/myapp-backend:latest
    restart: always
    environment:
      - NODE_ENV=production
    env_file:
      - .env.production

  frontend:
    image: registry.example.com/myapp-frontend:latest
    restart: always

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/ssl
```

### 2. Cloud Platforms

#### Heroku

```bash
# Login
heroku login

# Create app
heroku create myapp

# Add database
heroku addons:create heroku-postgresql:hobby-dev

# Deploy
git push heroku main

# Set environment variables
heroku config:set SECRET_KEY=xxx
```

#### AWS (EC2)

```bash
# Connect to instance
ssh -i keypair.pem ubuntu@ec2-xx-xx-xx-xx.compute.amazonaws.com

# Install Docker
sudo apt-get update
sudo apt-get install docker.io docker-compose

# Clone and deploy
git clone <repo>
cd <repo>
docker-compose -f docker-compose.prod.yml up -d
```

#### DigitalOcean

```bash
# Create droplet
doctl compute droplet create myapp \
  --size s-1vcpu-1gb \
  --image ubuntu-22-04-x64 \
  --region nyc1

# Deploy with Docker (same as AWS)
```

#### Vercel (Frontend Only)

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
cd frontend
vercel --prod
```

#### Netlify (Frontend Only)

```bash
# Install Netlify CLI
npm i -g netlify-cli

# Deploy
cd frontend
npm run build
netlify deploy --prod --dir=dist
```

### 3. Traditional Server

#### Nginx Configuration

```nginx
# /etc/nginx/sites-available/myapp
server {
    listen 80;
    server_name yourdomain.com;

    # Redirect to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com;

    ssl_certificate /etc/ssl/certs/cert.pem;
    ssl_certificate_key /etc/ssl/private/key.pem;

    # Frontend
    location / {
        root /var/www/frontend/dist;
        try_files $uri $uri/ /index.html;
    }

    # Backend API
    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

#### Systemd Service

```ini
# /etc/systemd/system/myapp-backend.service
[Unit]
Description=MyApp Backend
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/var/www/myapp/backend
Environment="PATH=/var/www/myapp/backend/venv/bin"
ExecStart=/var/www/myapp/backend/venv/bin/uvicorn main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start
sudo systemctl enable myapp-backend
sudo systemctl start myapp-backend
sudo systemctl status myapp-backend
```

## Database Deployment

### PostgreSQL

```bash
# Production setup
sudo apt-get install postgresql

# Create database
sudo -u postgres psql
CREATE DATABASE myapp_production;
CREATE USER myapp WITH PASSWORD 'secure_password';
GRANT ALL PRIVILEGES ON DATABASE myapp_production TO myapp;

# Run migrations
python manage.py migrate
# or
php artisan migrate --force
```

### Database Backups

```bash
# PostgreSQL backup
pg_dump -U myapp myapp_production > backup.sql

# Automated daily backups
0 2 * * * pg_dump -U myapp myapp_production > /backups/$(date +\%Y\%m\%d).sql

# MySQL backup
mysqldump -u root -p myapp_production > backup.sql
```

## SSL/TLS Setup

### Let's Encrypt (Free)

```bash
# Install Certbot
sudo apt-get install certbot python3-certbot-nginx

# Get certificate
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# Auto-renewal
sudo certbot renew --dry-run
```

## Monitoring and Logging

### Application Monitoring

```bash
# PM2 for Node.js
npm install -g pm2
pm2 start app.js --name myapp
pm2 save
pm2 startup

# Monitor
pm2 monit
pm2 logs
```

### Logging

```python
# Python logging to file
import logging

logging.basicConfig(
    filename='/var/log/myapp/app.log',
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

### Monitoring Services

- **Datadog**: Application performance monitoring
- **Sentry**: Error tracking
- **New Relic**: Full-stack monitoring
- **UptimeRobot**: Uptime monitoring

## Performance Optimization

### Caching

```nginx
# Nginx caching
location /static/ {
    expires 1y;
    add_header Cache-Control "public, immutable";
}
```

### CDN Setup

Use services like:
- Cloudflare
- AWS CloudFront
- Fastly

### Database Optimization

```sql
-- Add indexes
CREATE INDEX idx_users_email ON users(email);

-- Analyze query performance
EXPLAIN ANALYZE SELECT * FROM users WHERE email = 'test@example.com';
```

## Security Hardening

### Firewall

```bash
# UFW (Ubuntu)
sudo ufw allow 22    # SSH
sudo ufw allow 80    # HTTP
sudo ufw allow 443   # HTTPS
sudo ufw enable
```

### Rate Limiting

```nginx
# Nginx rate limiting
limit_req_zone $binary_remote_addr zone=api:10m rate=10r/s;

location /api {
    limit_req zone=api burst=20 nodelay;
    proxy_pass http://backend;
}
```

### Security Headers

```nginx
add_header X-Frame-Options "SAMEORIGIN" always;
add_header X-Content-Type-Options "nosniff" always;
add_header X-XSS-Protection "1; mode=block" always;
add_header Strict-Transport-Security "max-age=31536000" always;
```

## Continuous Deployment

### GitHub Actions

```yaml
# .github/workflows/deploy.yml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2

      - name: Deploy to server
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.HOST }}
          username: ${{ secrets.USERNAME }}
          key: ${{ secrets.SSH_KEY }}
          script: |
            cd /var/www/myapp
            git pull
            docker-compose -f docker-compose.prod.yml up -d --build
```

## Rollback Strategy

### Docker

```bash
# Tag previous version
docker tag myapp:latest myapp:previous

# Rollback
docker-compose down
docker-compose up -d myapp:previous
```

### Git

```bash
# Revert to previous commit
git revert HEAD
git push

# Or reset (dangerous)
git reset --hard <commit-hash>
git push --force
```

## Health Checks

```python
# FastAPI
@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

```bash
# Check endpoint
curl https://yourdomain.com/health
```

## Scaling

### Horizontal Scaling

```yaml
# Docker Swarm
version: '3.8'
services:
  backend:
    image: myapp-backend
    deploy:
      replicas: 3
      update_config:
        parallelism: 1
        delay: 10s
```

### Load Balancing

```nginx
upstream backend {
    server backend1:8000;
    server backend2:8000;
    server backend3:8000;
}
```

## Troubleshooting

### View Logs

```bash
# Docker
docker-compose logs -f backend

# Systemd
sudo journalctl -u myapp-backend -f

# Nginx
sudo tail -f /var/log/nginx/error.log
```

### Debug Mode

Never enable in production:
```python
# Bad in production
DEBUG = True

# Good
DEBUG = os.getenv('DEBUG', 'False') == 'True'
```

## Resources

- [Docker Documentation](https://docs.docker.com/)
- [Nginx Documentation](https://nginx.org/en/docs/)
- [AWS Documentation](https://docs.aws.amazon.com/)
- [DigitalOcean Tutorials](https://www.digitalocean.com/community/tutorials)

---

Good luck with your deployment! 🚀
