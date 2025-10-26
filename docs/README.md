# 🚀 GhostRoute

**Professional Network Proxy Toolkit**

A comprehensive, production-ready toolkit for deploying and managing advanced network proxies, tunnels, and circumvention infrastructure.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)

## 🎯 Overview

GhostRoute is a professional-grade toolkit that simplifies the deployment and management of network proxy infrastructure. It supports multiple protocols, automatic configuration, and advanced obfuscation techniques.

### Key Features

- 🔐 **Multiple Protocol Support**: Hysteria2, VMess, VLESS
- 🌐 **Cloudflare Integration**: Argo Tunnel support
- 🛡️ **Advanced Obfuscation**: Traffic masking and anti-detection
- 🚀 **One-Click Deployment**: Automated setup scripts
- 📊 **Process Management**: Built-in monitoring and control
- 🔧 **Modular Architecture**: Easy to extend and customize

## 📁 Project Structure

```
GhostRoute/
├── src/                    # Source code
│   ├── core/              # Core modules
│   ├── proxies/           # Proxy implementations
│   ├── tunnels/           # Tunnel implementations
│   └── cli/               # Command-line interface
├── tools/                 # Standalone tools
├── scripts/               # Deployment scripts
├── config/                # Configuration templates
├── docs/                  # Documentation
└── tests/                 # Test files
```

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- Linux/Unix system (Ubuntu, Debian, CentOS, etc.)
- Root or sudo access (for system-level deployments)

### Installation

```bash
# Clone the repository
git clone https://github.com/strategicage/GhostRoute.git
cd GhostRoute

# Install dependencies
pip3 install -r requirements.txt

# Run setup
python3 setup.py install
```

### Basic Usage

#### Deploy Hysteria2

```bash
python3 scripts/deploy_hysteria2.py --simple --port 443
```

#### Deploy VMess with Cloudflare

```bash
python3 scripts/deploy_vmess.py --domain your-domain.com --uuid auto
```

#### Keep a Website Alive

```bash
python3 tools/keep_alive.py -u https://your-site.com -i 60-180
```

## 📖 Documentation

- [Installation Guide](INSTALL.md)
- [Configuration Guide](../config/README.md)
- [API Documentation](API.md)
- [Nginx Alternatives](NGINX_ALTERNATIVES.md)

## 🔧 Configuration

Configuration files are stored in `~/.ghostroute/` by default. You can customize:

- Proxy settings
- Tunnel parameters
- Obfuscation methods
- Domain and certificate settings

Example configuration:

```json
{
  "proxy_type": "hysteria2",
  "listen_port": 443,
  "obfuscation": {
    "enabled": true,
    "password": "random_password_here"
  },
  "tunnel": {
    "type": "cloudflare",
    "domain": "your-domain.com"
  }
}
```

## 🛠️ Advanced Features

### Custom Obfuscation

GhostRoute supports multiple obfuscation techniques:

- Salamander obfuscation (Hysteria2)
- WebSocket masking (VMess)
- HTTP/3 disguise
- TLS fingerprint randomization

### Process Management

Built-in process manager for easy service control:

```bash
# Start service
ghostroute start

# Check status
ghostroute status

# Stop service
ghostroute stop
```

### Monitoring

Real-time monitoring and logging:

- Connection statistics
- Bandwidth usage
- Error tracking
- Performance metrics

## 🔐 Security

- All traffic is encrypted end-to-end
- Support for custom certificates
- Built-in anti-detection measures
- Regular security updates

## 🤝 Contributing

Contributions are welcome! Please read our contributing guidelines before submitting pull requests.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](../LICENSE) file for details.

## 👨‍💻 Author

**Gh0st**

- GitHub: [@strategicage](https://github.com/strategicage)
- Repository: [GhostRoute](https://github.com/strategicage/GhostRoute)

## ⚠️ Disclaimer

This tool is provided for educational and research purposes only. Users are responsible for ensuring compliance with all applicable laws and regulations in their jurisdiction. The author assumes no liability for misuse of this software.

## 🙏 Acknowledgments

- Hysteria2 project
- Cloudflare Argo Tunnel
- sing-box project
- The open-source community

## 📊 Roadmap

- [ ] Add support for more protocols (Trojan, Shadowsocks)
- [ ] Web-based management interface
- [ ] Docker containerization
- [ ] Kubernetes deployment support
- [ ] Automated failover and load balancing
- [ ] Multi-server orchestration

---

**Note**: This is a major refactor (v2.0) of the original project. For the legacy version, see the `legacy` branch.
