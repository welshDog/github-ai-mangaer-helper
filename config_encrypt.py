#!/usr/bin/env python3
"""
Configuration encryption/decryption utility for GitHub AI Manager Helper.

This script helps encrypt sensitive configuration files to prevent accidental
exposure of secrets in version control.
"""

import argparse
import json
import logging
import os
import sys
from typing import Any, Dict

from cryptography.fernet import Fernet

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def generate_key() -> bytes:
    """Generate a new encryption key."""
    return Fernet.generate_key()

def load_key(key_file: str) -> bytes:
    """Load encryption key from file."""
    try:
        with open(key_file, 'rb') as f:
            return f.read()
    except FileNotFoundError:
        logger.error(f"Key file not found: {key_file}")
        sys.exit(1)

def save_key(key: bytes, key_file: str) -> None:
    """Save encryption key to file."""
    with open(key_file, 'wb') as f:
        f.write(key)
    logger.info(f"Key saved to {key_file}")

def encrypt_config(config_file: str, key: bytes, output_file: str) -> None:
    """Encrypt a configuration file."""
    try:
        with open(config_file, 'r') as f:
            config = json.load(f)
        
        fernet = Fernet(key)
        config_json = json.dumps(config).encode()
        encrypted = fernet.encrypt(config_json)
        
        with open(output_file, 'wb') as f:
            f.write(encrypted)
        
        logger.info(f"Configuration encrypted and saved to {output_file}")
        
    except Exception as e:
        logger.error(f"Encryption failed: {e}")
        sys.exit(1)

def decrypt_config(encrypted_file: str, key: bytes, output_file: str) -> None:
    """Decrypt a configuration file."""
    try:
        with open(encrypted_file, 'rb') as f:
            encrypted = f.read()
        
        fernet = Fernet(key)
        decrypted = fernet.decrypt(encrypted)
        config = json.loads(decrypted.decode())
        
        with open(output_file, 'w') as f:
            json.dump(config, f, indent=2)
        
        logger.info(f"Configuration decrypted and saved to {output_file}")
        
    except Exception as e:
        logger.error(f"Decryption failed: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="Encrypt/decrypt configuration files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate a new key
  python config_encrypt.py --generate-key secret.key

  # Encrypt config
  python config_encrypt.py --encrypt config.json --key secret.key --output config.enc

  # Decrypt config
  python config_encrypt.py --decrypt config.enc --key secret.key --output config.json
        """
    )
    
    parser.add_argument('--generate-key', help='Generate a new encryption key')
    parser.add_argument('--encrypt', help='Encrypt configuration file')
    parser.add_argument('--decrypt', help='Decrypt configuration file')
    parser.add_argument('--key', help='Encryption key file')
    parser.add_argument('--output', '-o', help='Output file')
    
    args = parser.parse_args()
    
    if args.generate_key:
        if not args.generate_key:
            parser.error("--generate-key requires a filename")
        key = generate_key()
        save_key(key, args.generate_key)
    elif args.encrypt:
        if not args.encrypt or not args.key or not args.output:
            parser.error("--encrypt requires --key and --output arguments")
        key = load_key(args.key)
        encrypt_config(args.encrypt, key, args.output)
    elif args.decrypt:
        if not args.decrypt or not args.key or not args.output:
            parser.error("--decrypt requires --key and --output arguments")
        key = load_key(args.key)
        decrypt_config(args.decrypt, key, args.output)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
