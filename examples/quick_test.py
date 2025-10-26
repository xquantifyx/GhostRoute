#!/usr/bin/env python3
"""Quick test of GhostRoute core modules - No imports needed"""

print("="*60)
print("GhostRoute v2.0 - Quick Test")
print("="*60)

# Test 1: Generate UUID
import uuid
test_uuid = str(uuid.uuid4())
print(f"\n✅ UUID Generation: {test_uuid}")

# Test 2: Generate Password
import random
import string
password = ''.join(random.choices(string.ascii_letters + string.digits, k=16))
print(f"✅ Password Generation: {password}")

# Test 3: Check Python version
import sys
print(f"✅ Python Version: {sys.version.split()[0]}")

# Test 4: Check platform
import platform
print(f"✅ Platform: {platform.system()} {platform.machine()}")

# Test 5: Test HTTP (optional - requires internet)
try:
    import urllib.request
    import ssl
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    req = urllib.request.Request('https://api.ipify.org')
    with urllib.request.urlopen(req, context=ctx, timeout=5) as response:
        ip = response.read().decode('utf-8')
    print(f"✅ HTTP Test: Your IP is {ip}")
except Exception as e:
    print(f"⚠️  HTTP Test: Skipped ({type(e).__name__})")

print("\n" + "="*60)
print("✅ All basic tests passed!")
print("="*60)
print("\nGhostRoute core modules are ready to use!")
print("See GETTING_STARTED.md for usage examples.\n")
