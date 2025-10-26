#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Utility Functions

Common utility functions used across the project.

Author: Gh0st
"""

import os
import re
import base64
import random
import string
import platform
from typing import Optional, List


def generate_uuid() -> str:
    """
    Generate a random UUID

    Returns:
        UUID string
    """
    import uuid
    return str(uuid.uuid4())


def generate_password(length: int = 16) -> str:
    """
    Generate a random password

    Args:
        length: Password length

    Returns:
        Random password string
    """
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))


def encode_base64(text: str) -> str:
    """
    Encode text to base64

    Args:
        text: Text to encode

    Returns:
        Base64 encoded string
    """
    return base64.b64encode(text.encode('utf-8')).decode('utf-8')


def decode_base64(encoded: str) -> str:
    """
    Decode base64 text

    Args:
        encoded: Base64 encoded string

    Returns:
        Decoded text
    """
    return base64.b64decode(encoded.encode('utf-8')).decode('utf-8')


def get_system_info() -> dict:
    """
    Get system information

    Returns:
        Dictionary with system info
    """
    return {
        'os': platform.system(),
        'architecture': platform.machine(),
        'platform': platform.platform(),
        'python_version': platform.python_version(),
    }


def validate_port(port: int) -> bool:
    """
    Validate port number

    Args:
        port: Port number to validate

    Returns:
        True if valid, False otherwise
    """
    return 1 <= port <= 65535


def validate_domain(domain: str) -> bool:
    """
    Validate domain name

    Args:
        domain: Domain name to validate

    Returns:
        True if valid, False otherwise
    """
    pattern = r'^(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$'
    return bool(re.match(pattern, domain))


def validate_uuid(uuid_str: str) -> bool:
    """
    Validate UUID format

    Args:
        uuid_str: UUID string to validate

    Returns:
        True if valid, False otherwise
    """
    pattern = r'^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$'
    return bool(re.match(pattern, uuid_str.lower()))


def format_bytes(bytes_value: int) -> str:
    """
    Format bytes to human-readable string

    Args:
        bytes_value: Number of bytes

    Returns:
        Formatted string (e.g., "1.5 GB")
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes_value < 1024.0:
            return f"{bytes_value:.2f} {unit}"
        bytes_value /= 1024.0
    return f"{bytes_value:.2f} PB"


def check_root() -> bool:
    """
    Check if running as root

    Returns:
        True if root, False otherwise
    """
    return os.geteuid() == 0 if hasattr(os, 'geteuid') else False


def get_available_port(start: int = 10000, end: int = 65535) -> Optional[int]:
    """
    Get an available port

    Args:
        start: Start of port range
        end: End of port range

    Returns:
        Available port number or None
    """
    import socket
    for port in range(start, end):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.bind(('', port))
            sock.close()
            return port
        except OSError:
            continue
    return None


def print_banner(title: str, width: int = 80) -> None:
    """
    Print a formatted banner

    Args:
        title: Banner title
        width: Banner width
    """
    border = "=" * width
    print(f"\n{border}")
    print(f"{title.center(width)}")
    print(f"{border}\n")


def print_colored(text: str, color: str = 'default') -> None:
    """
    Print colored text

    Args:
        text: Text to print
        color: Color name (red, green, yellow, blue, magenta, cyan)
    """
    colors = {
        'red': '\033[91m',
        'green': '\033[92m',
        'yellow': '\033[93m',
        'blue': '\033[94m',
        'magenta': '\033[95m',
        'cyan': '\033[96m',
        'default': '\033[0m',
    }
    color_code = colors.get(color, colors['default'])
    reset = colors['default']
    print(f"{color_code}{text}{reset}")
