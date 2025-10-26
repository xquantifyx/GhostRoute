#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GhostRoute - Basic Usage Examples

This script demonstrates how to use the core modules.

Author: Gh0st
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core import ConfigManager, HTTPClient, ProcessManager
from src.core.utils import (
    generate_uuid,
    generate_password,
    validate_port,
    validate_domain,
    format_bytes,
    get_system_info,
    print_banner
)


def example_config_manager():
    """Demonstrate ConfigManager usage"""
    print_banner("ConfigManager Example", width=60)

    # Create config manager
    config = ConfigManager()

    # Set some values
    config.set('app_name', 'GhostRoute')
    config.set('version', '2.0.0')
    config.set('port', 443)
    config.set('uuid', generate_uuid())

    # Update multiple values
    config.update({
        'proxy_type': 'hysteria2',
        'domain': 'example.com',
        'password': generate_password(16)
    })

    # Save configuration
    config.save()

    print(f"✅ Configuration saved to: {config.config_file}")
    print(f"📊 Current config: {config.config}")


def example_http_client():
    """Demonstrate HTTPClient usage"""
    print_banner("HTTPClient Example", width=60)

    # Create HTTP client
    client = HTTPClient(timeout=10)

    # Get public IP
    print("🌐 Fetching public IP...")
    ip = client.get('https://api.ipify.org')
    if ip:
        print(f"✅ Your public IP: {ip}")
    else:
        print("❌ Failed to get IP")

    # Get IP info (JSON response)
    print("\n🌐 Fetching IP information...")
    info = client.get('https://ipapi.co/json/')
    if info:
        print(f"✅ IP Info retrieved: {len(info)} bytes")
    else:
        print("❌ Failed to get IP info")


def example_process_manager():
    """Demonstrate ProcessManager usage"""
    print_banner("ProcessManager Example", width=60)

    # Create process manager
    pm = ProcessManager()

    print(f"📁 PID directory: {pm.pid_dir}")

    # Example: List Python processes
    print("\n🔍 Python processes running:")
    processes = pm.get_process_list(name_filter='python')
    for proc in processes[:5]:  # Show first 5
        print(f"   PID {proc['pid']}: {proc['command'][:60]}")

    print(f"\n✅ Found {len(processes)} Python processes")


def example_utilities():
    """Demonstrate utility functions"""
    print_banner("Utilities Example", width=60)

    # Generate identifiers
    print("🔑 Generated UUID:", generate_uuid())
    print("🔑 Generated Password:", generate_password(16))

    # Validation
    print("\n✅ Validate port 443:", validate_port(443))
    print("✅ Validate port 99999:", validate_port(99999))
    print("✅ Validate domain 'example.com':", validate_domain('example.com'))
    print("✅ Validate domain 'invalid':", validate_domain('invalid'))

    # Format bytes
    print("\n📦 Format 1536 bytes:", format_bytes(1536))
    print("📦 Format 1048576 bytes:", format_bytes(1048576))
    print("📦 Format 1073741824 bytes:", format_bytes(1073741824))

    # System info
    print("\n💻 System Information:")
    info = get_system_info()
    for key, value in info.items():
        print(f"   {key}: {value}")


def main():
    """Run all examples"""
    print("\n" + "="*60)
    print("GhostRoute v2.0 - Core Modules Examples".center(60))
    print("Author: Gh0st".center(60))
    print("="*60 + "\n")

    try:
        # Run examples
        example_config_manager()
        print()

        example_http_client()
        print()

        example_process_manager()
        print()

        example_utilities()

        print("\n" + "="*60)
        print("✅ All examples completed successfully!".center(60))
        print("="*60 + "\n")

    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
