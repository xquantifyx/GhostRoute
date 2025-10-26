# 📚 Examples

Code examples demonstrating GhostRoute usage.

## Available Examples

### basic_usage.py

Demonstrates all core modules:
- ConfigManager - Configuration management
- HTTPClient - HTTP operations
- ProcessManager - Process management
- Utilities - Helper functions

**Run it:**
```bash
python3 examples/basic_usage.py
```

## Creating Your Own Examples

1. Import the modules you need:
```python
from src.core import ConfigManager, HTTPClient, ProcessManager
from src.core.utils import generate_uuid, generate_password
```

2. Use them in your code:
```python
# Configuration
config = ConfigManager()
config.set('key', 'value')
config.save()

# HTTP requests
client = HTTPClient()
data = client.get('https://api.example.com')

# Process management
pm = ProcessManager()
pm.start_process(['command'], 'service-name')
```

3. Share your examples by creating a pull request!

---

Author: Gh0st
