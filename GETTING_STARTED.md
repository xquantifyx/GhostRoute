# 🚀 Getting Started with GhostRoute

**Quick guide to start using GhostRoute**

---

## ⚡ Quick Start (5 minutes)

### 1. Install

```bash
# Clone repository
git clone https://github.com/strategicage/GhostRoute.git
cd GhostRoute

# Install dependencies (minimal - only stdlib for core)
pip3 install -r requirements.txt

# Install package (optional)
python3 setup.py install
```

### 2. Try the Keep-Alive Tool

```bash
# Keep a website alive (prevents free hosting from sleeping)
python3 tools/keep_alive.py -u https://your-site.glitch.me -i 60-120

# Run in background
python3 tools/keep_alive.py -u https://your-site.com -i 60-180 &
```

### 3. Use Core Modules

Create a file `test_core.py`:

```python
#!/usr/bin/env python3
from src.core import ConfigManager, HTTPClient, ProcessManager
from src.core.utils import generate_uuid, generate_password

# Configuration Management
print("=== Testing ConfigManager ===")
config = ConfigManager()
config.set('server_port', 443)
config.set('server_uuid', generate_uuid())
config.save()
print(f"Config saved to: {config.config_file}")

# HTTP Client
print("\n=== Testing HTTPClient ===")
client = HTTPClient()
ip = client.get('https://api.ipify.org')
print(f"Your public IP: {ip}")

# Process Management
print("\n=== Testing ProcessManager ===")
pm = ProcessManager()
print(f"PID directory: {pm.pid_dir}")

# Utilities
print("\n=== Testing Utilities ===")
print(f"Generated UUID: {generate_uuid()}")
print(f"Generated Password: {generate_password(16)}")

print("\n✅ All core modules working!")
```

Run it:
```bash
python3 test_core.py
```

---

## 📚 Core Modules Guide

### ConfigManager

Manage application configuration:

```python
from src.core import ConfigManager

# Create manager
config = ConfigManager()

# Load existing config
config.load()

# Set values
config.set('proxy_type', 'hysteria2')
config.set('port', 443)

# Get values
port = config.get('port', default=8080)

# Update multiple values
config.update({
    'domain': 'example.com',
    'password': 'secure123'
})

# Save to file
config.save()
```

### HTTPClient

Make HTTP requests:

```python
from src.core import HTTPClient

# Create client
client = HTTPClient(timeout=10, verify_ssl=True)

# GET request
data = client.get('https://api.example.com/status')

# POST request
response = client.post(
    'https://api.example.com/data',
    data=b'{"key": "value"}'
)

# Download file
client.download(
    'https://example.com/file.zip',
    '/path/to/save/file.zip'
)

# Get public IP
from src.core.network import get_public_ip
ip = get_public_ip()
```

### ProcessManager

Manage system processes:

```python
from src.core import ProcessManager

# Create manager
pm = ProcessManager()

# Start a process
pid = pm.start_process(
    command=['python3', 'server.py'],
    pid_name='my-service',
    background=True
)

# Check if running
if pm.is_running('my-service'):
    print("Service is running")

# Stop process
pm.stop_process('my-service')

# Get process list
processes = pm.get_process_list(name_filter='python')
```

### Utilities

Common helper functions:

```python
from src.core.utils import (
    generate_uuid,
    generate_password,
    validate_port,
    validate_domain,
    encode_base64,
    decode_base64,
    format_bytes,
    get_system_info
)

# Generate UUID
uuid = generate_uuid()  # '123e4567-e89b-12d3-a456-426614174000'

# Generate password
password = generate_password(16)  # 'aB3dEf7gHiJ9kLmN'

# Validate inputs
is_valid = validate_port(443)  # True
is_valid = validate_domain('example.com')  # True

# Base64 encoding
encoded = encode_base64('Hello World')
decoded = decode_base64(encoded)

# Format bytes
size = format_bytes(1536)  # '1.50 KB'

# System info
info = get_system_info()
# {'os': 'Linux', 'architecture': 'x86_64', ...}
```

---

## 🛠️ Web Server Setup

### Recommended: Caddy

**Why Caddy over Nginx?**
- ✅ Automatic HTTPS certificates
- ✅ Much simpler configuration
- ✅ Modern and secure
- ✅ Zero-config reverse proxy

**Install Caddy:**

```bash
# Debian/Ubuntu
sudo apt install -y debian-keyring debian-archive-keyring apt-transport-https
curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/gpg.key' | sudo gpg --dearmor -o /usr/share/keyrings/caddy-stable-archive-keyring.gpg
curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/debian.deb.txt' | sudo tee /etc/apt/sources.list.d/caddy-stable.list
sudo apt update
sudo apt install caddy
```

**Simple Configuration:**

Create `/etc/caddy/Caddyfile`:

```caddyfile
your-domain.com {
    reverse_proxy localhost:8080
    encode gzip
}
```

Start Caddy:
```bash
sudo systemctl start caddy
sudo systemctl enable caddy
```

That's it! Caddy automatically gets HTTPS certificates.

See [docs/NGINX_ALTERNATIVES.md](docs/NGINX_ALTERNATIVES.md) for more options.

---

## 🎯 Common Tasks

### Task 1: Keep Multiple Websites Alive

```bash
# Create a simple script
cat > keep_multiple.sh << 'EOF'
#!/bin/bash
python3 tools/keep_alive.py -u https://site1.glitch.me -i 60-120 &
python3 tools/keep_alive.py -u https://site2.glitch.me -i 90-180 &
python3 tools/keep_alive.py -u https://site3.glitch.me -i 120-240 &
echo "All keep-alive monitors started"
EOF

chmod +x keep_multiple.sh
./keep_multiple.sh
```

### Task 2: Create a Configuration Template

```python
from src.core import ConfigManager
from src.core.utils import generate_uuid, generate_password

# Create default configuration
config = ConfigManager()

config.update({
    'version': '2.0.0',
    'proxy': {
        'type': 'hysteria2',
        'port': 443,
        'uuid': generate_uuid(),
        'password': generate_password(16)
    },
    'tunnel': {
        'type': 'cloudflare',
        'domain': 'example.com'
    },
    'webserver': 'caddy'
})

config.save()
print(f"Configuration saved to: {config.config_file}")
```

### Task 3: Monitor Service Health

```python
from src.core import ProcessManager, HTTPClient
import time

pm = ProcessManager()
client = HTTPClient()

while True:
    # Check if service is running
    if not pm.is_running('my-service'):
        print("⚠️  Service down! Restarting...")
        pm.start_process(['python3', 'server.py'], 'my-service')

    # Check HTTP endpoint
    response = client.get('http://localhost:8080/health')
    if response:
        print("✅ Service healthy")
    else:
        print("❌ Service unhealthy")

    time.sleep(60)  # Check every minute
```

---

## 📖 Next Steps

### Learn More
1. Read [README.md](README.md) for full documentation
2. Check [docs/NGINX_ALTERNATIVES.md](docs/NGINX_ALTERNATIVES.md) for web server options
3. Review [REFACTORING_SUMMARY.md](REFACTORING_SUMMARY.md) for technical details

### Extend GhostRoute
1. Add your own proxy implementation in `src/proxies/`
2. Create custom tools in `tools/`
3. Write deployment scripts in `scripts/`
4. Add tests in `tests/`

### Get Help
- GitHub Issues: https://github.com/strategicage/GhostRoute/issues
- Discussions: https://github.com/strategicage/GhostRoute/discussions

---

## 💡 Tips

1. **Start Simple**: Begin with the keep-alive tool, then explore core modules
2. **Use Caddy**: It's much easier than Nginx for simple setups
3. **Read Code**: Core modules are clean and well-documented
4. **Experiment**: Create test scripts to understand the modules
5. **Contribute**: Share your improvements!

---

## ⚠️ Troubleshooting

**Import Error?**
```bash
# Make sure you're in the GhostRoute directory
cd GhostRoute

# Or add to PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

**Permission Error?**
```bash
# Don't need root for core modules!
# They install to ~/.ghostroute by default
```

**Module Not Found?**
```bash
# Install in development mode
pip3 install -e .
```

---

**Ready to build something awesome!** 🚀

Author: Gh0st
