#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Network Operations Module

Provides HTTP client and network utility functions.

Author: Gh0st
"""

import ssl
import urllib.request
import urllib.error
from typing import Optional, Dict


class HTTPClient:
    """HTTP client for network requests"""

    DEFAULT_HEADERS = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }

    def __init__(self, timeout: int = 10, verify_ssl: bool = False):
        """
        Initialize HTTP client

        Args:
            timeout: Request timeout in seconds
            verify_ssl: Whether to verify SSL certificates
        """
        self.timeout = timeout
        self.verify_ssl = verify_ssl
        self._ctx = self._create_ssl_context()

    def _create_ssl_context(self) -> ssl.SSLContext:
        """Create SSL context"""
        ctx = ssl.create_default_context()
        if not self.verify_ssl:
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
        return ctx

    def get(self, url: str, headers: Optional[Dict[str, str]] = None) -> Optional[str]:
        """
        Perform HTTP GET request

        Args:
            url: URL to request
            headers: Additional headers

        Returns:
            Response text or None on error
        """
        try:
            req_headers = self.DEFAULT_HEADERS.copy()
            if headers:
                req_headers.update(headers)

            request = urllib.request.Request(url, headers=req_headers)
            with urllib.request.urlopen(request, context=self._ctx, timeout=self.timeout) as response:
                return response.read().decode('utf-8')
        except Exception as e:
            print(f"HTTP GET request failed for {url}: {e}")
            return None

    def download(self, url: str, target_path: str, mode: str = 'wb') -> bool:
        """
        Download file from URL

        Args:
            url: URL to download from
            target_path: Path to save file
            mode: File open mode

        Returns:
            True if successful, False otherwise
        """
        try:
            request = urllib.request.Request(url, headers=self.DEFAULT_HEADERS)
            with urllib.request.urlopen(request, context=self._ctx, timeout=self.timeout) as response:
                with open(target_path, mode) as f:
                    f.write(response.read())
            return True
        except Exception as e:
            print(f"Download failed for {url}: {e}")
            return False

    def post(self, url: str, data: bytes, headers: Optional[Dict[str, str]] = None) -> Optional[str]:
        """
        Perform HTTP POST request

        Args:
            url: URL to request
            data: Data to post
            headers: Additional headers

        Returns:
            Response text or None on error
        """
        try:
            req_headers = self.DEFAULT_HEADERS.copy()
            if headers:
                req_headers.update(headers)

            request = urllib.request.Request(url, data=data, headers=req_headers, method='POST')
            with urllib.request.urlopen(request, context=self._ctx, timeout=self.timeout) as response:
                return response.read().decode('utf-8')
        except Exception as e:
            print(f"HTTP POST request failed for {url}: {e}")
            return None


def get_public_ip() -> Optional[str]:
    """
    Get public IP address

    Returns:
        Public IP address or None
    """
    client = HTTPClient(timeout=5)
    services = [
        'https://api.ipify.org',
        'https://ifconfig.me/ip',
        'https://icanhazip.com',
    ]

    for service in services:
        ip = client.get(service)
        if ip:
            return ip.strip()

    return None
