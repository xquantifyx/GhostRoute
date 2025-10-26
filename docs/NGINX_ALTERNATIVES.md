# 🌐 Web Server Alternatives to Nginx

This document explores alternative web servers and reverse proxies that can be used with GhostRoute instead of Nginx.

## Why Consider Alternatives?

While Nginx is excellent, alternatives may offer:

- Simpler configuration
- Automatic HTTPS certificate management
- Better integration with modern workflows
- Lower resource usage
- Specific features for your use case

---

## 🥇 Recommended: Caddy

**Best overall alternative for GhostRoute deployments**

### Advantages

✅ **Automatic HTTPS**: Caddy automatically obtains and renews SSL/TLS certificates from Let's Encrypt
✅ **Simple Configuration**: Human-readable Caddyfile format
✅ **HTTP/3 Support**: Built-in QUIC support
✅ **Zero-Configuration Options**: Works out of the box for many use cases
✅ **Modern & Secure**: Built with security best practices
✅ **Reverse Proxy**: Excellent reverse proxy capabilities

### Installation

```bash
# Debian/Ubuntu
sudo apt install -y debian-keyring debian-archive-keyring apt-transport-https
curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/gpg.key' | sudo gpg --dearmor -o /usr/share/keyrings/caddy-stable-archive-keyring.gpg
curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/debian.deb.txt' | sudo tee /etc/apt/sources.list.d/caddy-stable.list
sudo apt update
sudo apt install caddy
```

### Basic Configuration Example

```caddyfile
# Caddyfile
your-domain.com {
    reverse_proxy localhost:8080

    # Enable gzip compression
    encode gzip

    # Custom headers
    header {
        -Server
        X-Frame-Options "DENY"
    }

    # TLS settings (automatic)
    tls {
        protocols tls1.2 tls1.3
    }
}
```

### Use with GhostRoute

```bash
# Start Caddy
sudo systemctl start caddy

# Check status
sudo systemctl status caddy

# Auto-start on boot
sudo systemctl enable caddy
```

### Performance Comparison with Nginx

- **Speed**: ~95% of Nginx performance (negligible difference)
- **Memory**: Slightly higher but still very efficient
- **CPU**: Comparable
- **Configuration Time**: 80% faster to configure

---

## 🥈 Alternative: Traefik

**Best for container/cloud-native environments**

### Advantages

✅ **Cloud-Native**: Designed for microservices and containers
✅ **Auto-Discovery**: Automatically detects services
✅ **Let's Encrypt**: Automatic certificate management
✅ **Dashboard**: Built-in web UI
✅ **Multiple Backends**: Docker, Kubernetes, Consul, etc.

### Installation

```bash
# Download binary
wget https://github.com/traefik/traefik/releases/download/v2.10.7/traefik_v2.10.7_linux_amd64.tar.gz
tar -xzf traefik_v2.10.7_linux_amd64.tar.gz
sudo mv traefik /usr/local/bin/
sudo chmod +x /usr/local/bin/traefik
```

### Configuration Example

```yaml
# traefik.yml
entryPoints:
  web:
    address: ":80"
  websecure:
    address: ":443"

certificatesResolvers:
  letsencrypt:
    acme:
      email: your@email.com
      storage: acme.json
      httpChallenge:
        entryPoint: web

providers:
  file:
    filename: dynamic.yml
```

```yaml
# dynamic.yml
http:
  routers:
    to-hysteria:
      rule: "Host(`your-domain.com`)"
      service: hysteria-service
      tls:
        certResolver: letsencrypt

  services:
    hysteria-service:
      loadBalancer:
        servers:
          - url: "http://localhost:8080"
```

### When to Use Traefik

- Running containers (Docker, Kubernetes)
- Need advanced routing rules
- Want automatic service discovery
- Managing multiple services

---

## 🥉 Alternative: HAProxy

**Best for high-performance load balancing**

### Advantages

✅ **Extreme Performance**: One of the fastest proxies available
✅ **Enterprise-Grade**: Used by major companies
✅ **Advanced Health Checks**: Sophisticated monitoring
✅ **Load Balancing**: Excellent load distribution algorithms

### Disadvantages

❌ No automatic HTTPS certificate management
❌ More complex configuration
❌ Primarily for load balancing (not a full web server)

### Installation

```bash
# Debian/Ubuntu
sudo apt update
sudo apt install haproxy

# CentOS/RHEL
sudo yum install haproxy
```

### Configuration Example

```cfg
# /etc/haproxy/haproxy.cfg
global
    log /dev/log local0
    maxconn 4096
    daemon

defaults
    mode http
    timeout connect 5000ms
    timeout client 50000ms
    timeout server 50000ms

frontend http-in
    bind *:80
    bind *:443 ssl crt /etc/ssl/certs/your-cert.pem
    default_backend servers

backend servers
    balance roundrobin
    server server1 localhost:8080 check
```

### When to Use HAProxy

- Need maximum performance
- Running multiple backend servers
- Require advanced load balancing
- Have existing certificate management

---

## 🌟 Alternative: Direct Hysteria2 (No Web Server)

**Simplest option - no web server needed**

### Advantages

✅ **Simplest Setup**: Minimal components
✅ **Lower Resource Usage**: One less service to run
✅ **Reduced Attack Surface**: Fewer components to secure

### Disadvantages

❌ No website masquerading on TCP port
❌ Less obfuscation

### When to Use

- Don't need website masquerading
- Want simplest possible setup
- Running on resource-constrained systems

---

## 📊 Comparison Matrix

| Feature | Nginx | Caddy | Traefik | HAProxy | No Server |
|---------|-------|-------|---------|---------|-----------|
| Auto HTTPS | ❌ | ✅ | ✅ | ❌ | ❌ |
| Easy Config | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| Performance | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| HTTP/3 | ✅ | ✅ | ✅ | ❌ | N/A |
| Resource Usage | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Masquerading | ✅ | ✅ | ✅ | ✅ | ❌ |
| Learning Curve | Medium | Easy | Medium | Hard | Easy |

---

## 🎯 Recommendations by Use Case

### For Beginners
**Choose: Caddy**
- Automatic everything
- Simple configuration
- Great documentation

### For Production
**Choose: Nginx or Caddy**
- Battle-tested
- Excellent performance
- Large community

### For Containers
**Choose: Traefik**
- Native container support
- Auto-discovery
- Modern architecture

### For Maximum Performance
**Choose: HAProxy**
- Fastest proxy available
- Advanced features
- Enterprise-grade

### For Simplicity
**Choose: No Web Server**
- Minimal setup
- Fewer components
- Direct Hysteria2

---

## 🔧 Migration Guide

### From Nginx to Caddy

1. **Install Caddy** (see installation section above)

2. **Convert configuration**:
   ```nginx
   # Nginx
   server {
       listen 443 ssl;
       server_name your-domain.com;
       ssl_certificate /path/to/cert.pem;
       ssl_certificate_key /path/to/key.pem;

       location / {
           proxy_pass http://localhost:8080;
       }
   }
   ```

   Becomes:
   ```caddyfile
   # Caddy
   your-domain.com {
       reverse_proxy localhost:8080
   }
   ```

3. **Test configuration**:
   ```bash
   caddy validate --config /etc/caddy/Caddyfile
   ```

4. **Stop Nginx and start Caddy**:
   ```bash
   sudo systemctl stop nginx
   sudo systemctl disable nginx
   sudo systemctl start caddy
   sudo systemctl enable caddy
   ```

---

## 📝 Implementation in GhostRoute

GhostRoute will support all these alternatives through:

1. **Modular web server adapters** in `src/webservers/`
2. **Auto-detection** of installed servers
3. **Templated configurations** for each server type
4. **Easy switching** between servers

Example usage:
```bash
# Deploy with Caddy
python3 scripts/deploy_hysteria2.py --webserver caddy

# Deploy with Traefik
python3 scripts/deploy_hysteria2.py --webserver traefik

# Deploy without web server
python3 scripts/deploy_hysteria2.py --no-webserver
```

---

## 🆘 Support

For help with web server configuration:

- [Caddy Documentation](https://caddyserver.com/docs/)
- [Traefik Documentation](https://doc.traefik.io/traefik/)
- [HAProxy Documentation](http://www.haproxy.org/#docs)
- [GhostRoute Issues](https://github.com/strategicage/GhostRoute/issues)

---

**Author**: Gh0st
**Last Updated**: 2024
