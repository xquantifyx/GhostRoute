#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Website Keep-Alive Tool

Keeps websites alive by simulating human browsing behavior.
Useful for preventing free hosting services from sleeping.

Author: Gh0st
"""

import time
import random
import argparse
import requests
from datetime import datetime
from pathlib import Path


class KeepAlive:
    """Keep websites alive by periodic requests"""

    DEFAULT_USER_AGENTS = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36',
    ]

    def __init__(self, url: str, interval_range: tuple = (60, 240)):
        """
        Initialize keep-alive monitor

        Args:
            url: Target URL to keep alive
            interval_range: (min, max) seconds between requests
        """
        self.url = url
        self.interval_range = interval_range
        self.session = requests.Session()

    def _get_random_headers(self) -> dict:
        """Get random headers to simulate different clients"""
        return {
            'User-Agent': random.choice(self.DEFAULT_USER_AGENTS),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Connection': 'keep-alive',
        }

    def ping(self) -> bool:
        """
        Send a ping request to the URL

        Returns:
            True if successful, False otherwise
        """
        try:
            response = self.session.get(
                self.url,
                headers=self._get_random_headers(),
                timeout=30
            )
            status = response.status_code
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

            if status == 200:
                print(f"[{timestamp}] ✓ Success: {self.url} (Status: {status})")
                return True
            else:
                print(f"[{timestamp}] ⚠ Warning: {self.url} (Status: {status})")
                return False
        except Exception as e:
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            print(f"[{timestamp}] ✗ Error: {str(e)}")
            return False

    def run(self):
        """Start the keep-alive monitor"""
        print(f"\n{'='*60}")
        print(f"GhostRoute Keep-Alive Monitor".center(60))
        print(f"{'='*60}\n")
        print(f"Target URL: {self.url}")
        print(f"Interval: {self.interval_range[0]}-{self.interval_range[1]} seconds")
        print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"\nPress Ctrl+C to stop\n")

        try:
            while True:
                self.ping()
                interval = random.randint(*self.interval_range)
                print(f"Next request in {interval} seconds...\n")
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\n\nKeep-alive monitor stopped.")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='GhostRoute Keep-Alive Tool - Keep websites alive',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument(
        '-u', '--url',
        required=True,
        help='Target URL to keep alive'
    )

    parser.add_argument(
        '-i', '--interval',
        default='60-240',
        help='Request interval range in seconds (format: min-max, default: 60-240)'
    )

    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output'
    )

    args = parser.parse_args()

    # Parse interval
    try:
        min_interval, max_interval = map(int, args.interval.split('-'))
        interval_range = (min_interval, max_interval)
    except ValueError:
        print("Error: Invalid interval format. Use 'min-max' (e.g., '60-240')")
        return 1

    # Start keep-alive monitor
    monitor = KeepAlive(args.url, interval_range)
    monitor.run()

    return 0


if __name__ == '__main__':
    exit(main())
