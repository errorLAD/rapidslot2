# Koyeb Deployment Guide for BookingSaaS

This guide will help you deploy your Django BookingSaaS application to Koyeb with optimal performance and configuration.

## 🚀 Quick Start

### 1. Prerequisites
- Koyeb account (free tier available)
- GitHub repository with your code
- Cloudinary account (for media storage)
- PostgreSQL database (Koyeb managed)

### 2. Database Setup
1. In Koyeb dashboard, create a new PostgreSQL service
2. Note the connection details (Koyeb will provide `DATABASE_URL`)
3. Add the PostgreSQL service to your app

### 3. Environment Variables
Copy the variables from `.env.koyeb` to your Koyeb service environment:

**Required Variables:**
```bash
SECRET_KEY=your-secure-secret-key
DEBUG=False
DJANGO_SETTINGS_MODULE=booking_saas.settings
DATABASE_URL=postgresql://user:pass@host:port/db
USE_CLOUDINARY=True
CLOUDINARY_CLOUD_NAME=your-cloud-name
CLOUDINARY_API_KEY=your-api-key
CLOUDINARY_API_SECRET=your-api-secret
```

**Optional Variables:**
```bash
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
RAZORPAY_KEY_ID=your-razorpay-key
RAZORPAY_KEY_SECRET=your-razorpay-secret
```

### 4. Deploy to Koyeb
1. Connect your GitHub repository to Koyeb
2. Use the `koyeb.toml` configuration file
3. Set environment variables
4. Deploy!

## 📋 Configuration Files

### koyeb.toml
- Defines service configuration
- Sets up health checks
- Configures build and start commands
- Optimizes Gunicorn settings

### .koyebignore
- Excludes unnecessary files from deployment
- Reduces deployment size
- Improves build speed

### Health Check
- Endpoint: `/health/`
- Tests database connectivity
- Returns JSON response
- Required for Koyeb monitoring

## 🔧 Optimization Features

### Performance
- **Gunicorn workers**: 3 workers for optimal performance
- **Connection pooling**: 60-second connection age
- **Static compression**: WhiteNoise with gzip
- **Request limits**: Max 1000 requests per worker

### Security
- **HTTPS only**: SSL redirect enabled
- **HSTS**: HTTP Strict Transport Security
- **CSRF protection**: Trusted origins configured
- **Secure headers**: Production-ready security settings

### Database
- **PostgreSQL**: Production-ready database
- **Connection timeout**: 10-second timeout
- **Persistent connections**: Better performance
- **Automatic migrations**: Runs on deploy

### Media Storage
- **Cloudinary**: Optimized image hosting
- **Automatic compression**: Reduces bandwidth
- **CDN delivery**: Fast global access
- **Fallback options**: Local/DB storage available

## 🌍 Multi-Platform Support

The application is configured to work on:
- **Koyeb**: Primary target (this guide)
- **Railway**: Alternative platform
- **DigitalOcean**: Original platform

Platform detection is automatic based on environment variables.

## 🔍 Monitoring & Health

### Health Check Endpoint
```bash
GET /health/
```

Response:
```json
{
  "status": "healthy",
  "database": "connected",
  "platform": "koyeb"
}
```

### Logs
- Application logs available in Koyeb dashboard
- Database connection monitoring
- Error tracking with Sentry (optional)

## 🛠️ Troubleshooting

### Common Issues

1. **Database Connection Failed**
   - Check `DATABASE_URL` format
   - Verify PostgreSQL service is running
   - Ensure database credentials are correct

2. **Static Files Not Loading**
   - Run `collectstatic` command
   - Check `STATIC_ROOT` permissions
   - Verify WhiteNoise configuration

3. **Media Upload Issues**
   - Configure Cloudinary credentials
   - Check `USE_CLOUDINARY=True`
   - Verify API keys and secrets

4. **Health Check Failing**
   - Test database connection manually
   - Check application logs
   - Verify all migrations ran

### Debug Mode
To enable debug mode temporarily:
```bash
DEBUG=True
```
**Remember to disable in production!**

## 📊 Performance Tips

1. **Database Optimization**
   - Use connection pooling
   - Optimize queries
   - Add indexes where needed

2. **Static File Optimization**
   - Enable compression
   - Use CDN (Cloudinary)
   - Minimize CSS/JS

3. **Application Optimization**
   - Use Redis for caching
   - Enable Celery for background tasks
   - Monitor memory usage

## 🔐 Security Checklist

- [ ] Strong `SECRET_KEY`
- [ ] `DEBUG=False` in production
- [ ] HTTPS enabled
- [ ] Environment variables secured
- [ ] Database credentials protected
- [ ] API keys not exposed
- [ ] CORS properly configured
- [ ] Rate limiting enabled

## 🚀 Deployment Commands

### Manual Deployment
```bash
# Push to GitHub (triggers auto-deploy)
git add .
git commit -m "Deploy to Koyeb"
git push origin main
```

### Database Setup (if needed)
```bash
# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic
```

## 📚 Additional Resources

- [Koyeb Documentation](https://www.koyeb.com/docs)
- [Django Deployment Guide](https://docs.djangoproject.com/en/stable/howto/deployment/)
- [Cloudinary Django Integration](https://cloudinary.com/documentation/django_integration)
- [Gunicorn Configuration](https://docs.gunicorn.org/en/stable/settings.html)

## 🆘 Support

If you encounter issues:
1. Check Koyeb service logs
2. Verify environment variables
3. Test database connection
4. Review this guide
5. Check application documentation

---

**Happy Deploying! 🎉**
