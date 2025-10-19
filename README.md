# 🎨 Pinterest Downloader - PintMediaSaver

[![Version](https://img.shields.io/badge/version-3.2.0-E60023?style=for-the-badge)](https://github.com/yourusername/pinterest-downloader)
[![Python](https://img.shields.io/badge/python-3.8+-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/flask-3.0.0-black?style=for-the-badge&logo=flask)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/status-active-success?style=for-the-badge)](https://pintmediasaver.com)

> **Fast, Free & Reliable Pinterest Video Downloader** - Download Pinterest videos, images, and GIFs in HD quality without watermark. Works on all devices!

🌐 **Live Demo:** [pintmediasaver.com](https://pintmediasaver.com)

---

## 📌 Features

### 🎯 Core Features
- ✅ **Download Videos** - HD, 1080p, and 4K quality
- ✅ **Download Images** - Original quality without compression
- ✅ **Download GIFs** - Animated content preserved
- ✅ **No Watermark** - Clean downloads without any marks
- ✅ **100% Free** - No registration, no limits, no charges
- ✅ **Lightning Fast** - Instant downloads in seconds

### 🌍 Multi-Language Support
- 🇬🇧 English
- 🇪🇸 Spanish (Español)
- 🇫🇷 French (Français)
- 🇩🇪 German (Deutsch)
- 🇵🇹 Portuguese (Português)
- 🇮🇹 Italian (Italiano)
- 🇷🇺 Russian (Русский)
- 🇯🇵 Japanese (日本語)
- 🇨🇳 Chinese (中文)
- 🇰🇷 Korean (한국어)
- 🇸🇦 Arabic (العربية)
- 🇮🇳 Hindi (हिन्दी)
- 🇮🇩 Indonesian (Bahasa Indonesia)
- 🇹🇷 Turkish (Türkçe)
- 🇻🇳 Vietnamese (Tiếng Việt)
- 🇳🇱 Dutch (Nederlands)
- 🇵🇱 Polish (Polski)

### 🛡️ Security & Performance
- ✅ **Rate Limiting** - Prevents abuse with smart limits
- ✅ **Redis Caching** - Fast and efficient
- ✅ **Error Handling** - Professional error pages (400, 404, 429, 500)
- ✅ **SSL Secured** - HTTPS encryption
- ✅ **CORS Enabled** - API accessibility

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Redis Server
- Nginx (for production)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/pinterest-media-downloader.git
cd pinterest-downloader

# Create virtual environment
python3 -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Generate language pages
python generate_languages.py

# Run the application
python app.py
```

Visit `http://localhost:5000` in your browser.

---

## 📦 Requirements

```txt
Flask==3.0.0
flask-cors==4.0.0
requests==2.31.0
beautifulsoup4==4.12.2
lxml==5.1.0
Flask-Limiter==3.5.0
redis==5.0.1
gunicorn==23.0.0
```

---

## 🎯 How to Use

### Method 1: Web Interface

1. **Copy Pinterest Link**
   - Open Pinterest and find your video/image/GIF
   - Click the share button
   - Copy the link

2. **Paste & Search**
   - Go to [pintmediasaver.com](https://pintmediasaver.com)
   - Paste the link in the input box
   - Click "Search"

3. **Download**
   - Preview the media
   - Click "Download Now"
   - Save to your device

### Method 2: API

#### Extract Media Info

```bash
curl -X POST https://pintmediasaver.com/api/extract \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.pinterest.com/pin/123456789/"}'
```

**Response:**
```json
{
  "success": true,
  "media": {
    "url": "https://i.pinimg.com/originals/...",
    "type": "video",
    "title": "Amazing Video",
    "description": "Description here"
  }
}
```

#### Health Check

```bash
curl https://pintmediasaver.com/api/health
```

**Response:**
```json
{
  "status": "healthy",
  "version": "3.2.0",
  "timestamp": "2025-10-19T17:58:37",
  "rate_limit_enabled": true,
  "redis_connected": true
}
```

---

## ⚙️ Configuration

### Rate Limits

| Endpoint | Limit | Description |
|----------|-------|-------------|
| Homepage | 30/minute | Main page access |
| `/api/extract` | 10/minute, 100/hour | Media extraction |
| `/api/download` | 5/minute, 50/hour | File downloads |
| Global | 200/day, 50/hour | Overall limit |

### Environment Variables

```bash
# Optional configurations
export FLASK_ENV=production
export FLASK_DEBUG=0
export REQUEST_TIMEOUT=30
```

### Redis Configuration

```python
# app.py
limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    storage_uri="redis://localhost:6379/1",  # DB 1 for Pinterest
    default_limits=["200 per day", "50 per hour"],
)
```

---

## 🏗️ Project Structure

```
pinterest-downloader/
├── app.py                          # Main Flask application
├── translations.py                 # Translation dictionary
├── generate_languages.py           # Language page generator
├── requirements.txt                # Python dependencies
├── gunicorn_config.py             # Gunicorn configuration
├── README.md                       # This file
│
├── env/                           # Virtual environment
│
├── templates/                     # HTML templates
│   ├── index.html                # Main page
│   ├── error_400.html            # Bad Request error
│   ├── error_404.html            # Not Found error
│   ├── error_429.html            # Rate Limit error
│   ├── error_500.html            # Server error
│   ├── privacy.html              # Privacy policy
│   ├── terms.html                # Terms of service
│   ├── contact.html              # Contact page
│   ├── changelog.html            # Changelog
│   └── [lang]/                   # Language-specific pages
│       └── index.html
│
├── public/                        # Static files
│   └── images/                   # Image assets
│       ├── Pinterest copy link.webp
│       ├── Pinterest paste link.webp
│       └── Pinterest Download Media.webp
│
└── logs/                          # Application logs
    ├── gunicorn.error.log
    └── gunicorn.access.log
```

---

## 🔧 Development

### Running Locally

```bash
# Activate virtual environment
source env/bin/activate

# Run in debug mode
python app.py

# Or use Gunicorn
gunicorn -c gunicorn_config.py app:app
```

### Running Tests

```bash
# Test API endpoint
curl -X POST http://localhost:5000/api/extract \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.pinterest.com/pin/123456789/"}'

# Test health check
curl http://localhost:5000/api/health
```

### Adding New Language

1. **Add translation to `translations.py`:**

```python
'xx': {  # Language code
    'site_name': 'PintMediaSaver',
    'hero_title': 'Your Translation',
    # ... add all keys
}
```

2. **Update supported languages in `app.py`:**

```python
SUPPORTED_LANGUAGES = ['en', 'ar', 'de', ..., 'xx']
```

3. **Generate language page:**

```bash
python generate_languages.py
```

---

## 🚀 Production Deployment

### Using Systemd

1. **Create service file:** `/etc/systemd/system/pinterest-downloader.service`

```ini
[Unit]
Description=Gunicorn instance for Pinterest Downloader
After=network.target

[Service]
User=root
Group=www-data
WorkingDirectory=/var/www/pinterest-downloader
Environment="PATH=/var/www/pinterest-downloader/env/bin"
ExecStart=/var/www/pinterest-downloader/env/bin/gunicorn -c /var/www/pinterest-downloader/gunicorn_config.py app:app

Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

2. **Start service:**

```bash
sudo systemctl daemon-reload
sudo systemctl enable pinterest-downloader
sudo systemctl start pinterest-downloader
```

### Nginx Configuration

```nginx
server {
    listen 443 ssl;
    server_name pintmediasaver.com www.pintmediasaver.com;
    
    ssl_certificate /etc/letsencrypt/live/pintmediasaver.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/pintmediasaver.com/privkey.pem;
    
    location / {
        proxy_pass http://unix:/var/www/pinterest-downloader/pinterest-downloader.sock;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### SSL Certificate

```bash
sudo certbot --nginx -d pintmediasaver.com -d www.pintmediasaver.com
```

---

## 📊 Monitoring

### Check Service Status

```bash
# Application status
sudo systemctl status pinterest-downloader

# View logs
sudo journalctl -u pinterest-downloader -f

# Check Redis
redis-cli -n 1 DBSIZE
redis-cli -n 1 KEYS "LIMITER/*"
```

### Health Monitoring

```bash
# API health check
curl https://pintmediasaver.com/api/health

# Check rate limit headers
curl -I https://pintmediasaver.com/
```

---

## 🛡️ Security

### Rate Limiting

The application includes comprehensive rate limiting:

- **IP-based limiting** - Prevents abuse from single IPs
- **Endpoint-specific limits** - Different limits for different operations
- **Redis-backed** - Distributed rate limiting support
- **Automatic retry-after** - Clear error messages with retry timing

### Error Handling

- **400 Bad Request** - Invalid input handling
- **404 Not Found** - Missing resources
- **429 Too Many Requests** - Rate limit exceeded with countdown
- **500 Internal Server Error** - Server-side error handling

### Best Practices

✅ HTTPS/SSL encryption  
✅ CORS configuration  
✅ Input validation  
✅ Error logging  
✅ Rate limiting  
✅ Database isolation (Redis DB 1)  

---

## 🔄 Updates & Maintenance

### Updating from GitHub

```bash
cd /var/www/pinterest-downloader

# Pull latest changes
git pull origin main

# Activate virtual environment
source env/bin/activate

# Update dependencies
pip install -r requirements.txt --upgrade

# Regenerate translations
python generate_languages.py

# Restart service
sudo systemctl restart pinterest-downloader
```

### Backup

```bash
# Backup application
sudo tar -czf pinterest-backup-$(date +%Y%m%d).tar.gz \
  /var/www/pinterest-downloader \
  --exclude='env' \
  --exclude='__pycache__'

# Backup Redis
redis-cli -n 1 SAVE
cp /var/lib/redis/dump.rdb /backup/redis_$(date +%Y%m%d).rdb
```

---

## 📈 Performance

### Current Capacity

- **Requests/Day:** 200 per IP (rate limited)
- **Concurrent Users:** 1000+
- **Response Time:** <500ms average
- **Uptime:** 99.9%

### Optimization Tips

1. **Redis Tuning**
   ```bash
   # Set max memory
   redis-cli CONFIG SET maxmemory 2gb
   redis-cli CONFIG SET maxmemory-policy allkeys-lru
   ```

2. **Gunicorn Workers**
   ```python
   # gunicorn_config.py
   workers = (2 × CPU_cores) + 1
   ```

3. **Nginx Caching**
   ```nginx
   proxy_cache_path /var/cache/nginx levels=1:2 keys_zone=my_cache:10m;
   ```

---

## 🐛 Troubleshooting

### Common Issues

#### Service Won't Start

```bash
# Check logs
sudo journalctl -u pinterest-downloader -n 50

# Common causes:
# - Missing dependencies
# - Redis not running
# - Port conflicts
```

#### 502 Bad Gateway

```bash
# Check service status
sudo systemctl status pinterest-downloader

# Check socket file
ls -la /var/www/pinterest-downloader/*.sock

# Restart service
sudo systemctl restart pinterest-downloader
```

#### Rate Limit Issues

```bash
# Clear rate limits
redis-cli -n 1 FLUSHDB

# Check rate limit keys
redis-cli -n 1 KEYS "LIMITER/*"
```

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Commit your changes** (`git commit -m 'Add some AmazingFeature'`)
4. **Push to the branch** (`git push origin feature/AmazingFeature`)
5. **Open a Pull Request**

### Development Guidelines

- Follow PEP 8 style guide
- Add tests for new features
- Update documentation
- Keep commits atomic and descriptive

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Flask** - Web framework
- **BeautifulSoup** - HTML parsing
- **Redis** - Caching and rate limiting
- **Gunicorn** - WSGI HTTP server
- **Nginx** - Reverse proxy
- **Let's Encrypt** - SSL certificates

---

## 📞 Support

### Get Help

- 🌐 **Website:** [pintmediasaver.com](https://pintmediasaver.com)
- 📧 **Email:** support@pintmediasaver.com
- 🐛 **Issues:** [GitHub Issues](https://github.com/yourusername/pinterest-downloader/issues)
- 💬 **Discussions:** [GitHub Discussions](https://github.com/yourusername/pinterest-downloader/discussions)

### FAQ

**Q: Is this service free?**  
A: Yes! Completely free with no hidden charges.

**Q: Are there download limits?**  
A: Rate limits apply (200/day per IP) to prevent abuse.

**Q: Does it work on mobile?**  
A: Yes! Works on all devices - iOS, Android, tablets.

**Q: Can I download private pins?**  
A: No, only public Pinterest content.

**Q: Is my data stored?**  
A: No, we don't store any user data or downloads.

---

## 📊 Stats

![GitHub stars](https://img.shields.io/github/stars/yourusername/pinterest-downloader?style=social)
![GitHub forks](https://img.shields.io/github/forks/yourusername/pinterest-downloader?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/yourusername/pinterest-downloader?style=social)

- **Total Downloads:** 1,000,000+
- **Success Rate:** 99.9%
- **Uptime:** 99.9%
- **Languages:** 17
- **Countries:** 150+

---

## 🗺️ Roadmap

### Version 3.3.0 (Coming Soon)
- [ ] Bulk download support
- [ ] Playlist/Board download
- [ ] Browser extension
- [ ] Mobile app

### Version 3.4.0
- [ ] Advanced search filters
- [ ] Download history
- [ ] User accounts (optional)
- [ ] API key system

### Future
- [ ] Video quality selection
- [ ] Format conversion
- [ ] Cloud storage integration
- [ ] Advanced analytics

---

## 💡 Tips & Tricks

### For Users

- Use the paste button for quick URL insertion
- Download HD quality by default
- Works with both pinterest.com and pin.it links
- Supports all Pinterest content types

### For Developers

- Check `/api/health` for system status
- Use rate limit headers for throttling
- Redis DB 1 is dedicated to this app
- Logs are in `/var/log/` and `logs/`

---

## 🌟 Show Your Support

If you found this project helpful, please consider:

- ⭐ **Starring** the repository
- 🐛 **Reporting** bugs
- 💡 **Suggesting** new features
- 🤝 **Contributing** to the code
- 📢 **Sharing** with others

---



**Made with ❤️ for Pinterest users worldwide**

[![Website](https://img.shields.io/badge/website-pintmediasaver.com-E60023?style=for-the-badge)](https://pintmediasaver.com)
[![GitHub](https://img.shields.io/badge/github-pinterest--downloader-black?style=for-the-badge&logo=github)](https://github.com/yourusername/pinterest-downloader)

© 2025 PintMediaSaver. All rights reserved.

