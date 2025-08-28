#!/usr/bin/env python3
"""
Lailloken-UI Updater Script - Improved Version
Automatically checks for and installs updates for Lailloken-UI
Features:
- Version tracking and comparison
- Comprehensive error handling
- Detailed logging
- User confirmation prompts
- Backup functionality
- Progress indicators
"""

import requests
import os
import zipfile
import json
import shutil
import logging
import sys
from datetime import datetime
from pathlib import Path
import time

# Set up UTF-8 encoding for Windows console
try:
    # For Windows - try to set UTF-8 encoding
    if sys.platform == 'win32':
        import codecs
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer)
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer)
except Exception:
    # If encoding setup fails, continue without it
    pass

# Emoji handling with fallbacks
def get_emoji(emoji_name):
    """Get emoji with fallback for terminals that don't support Unicode"""
    emojis = {
        'success': '✅',
        'error': '❌',
        'update': '🔄',
        'warning': '⚠️'
    }
    
    fallbacks = {
        'success': '[OK]',
        'error': '[ERROR]',
        'update': '[UPDATE]',
        'warning': '[WARN]'
    }
    
    try:
        # Try to encode and decode the emoji to test if it's supported
        emoji = emojis.get(emoji_name, '')
        emoji.encode('utf-8').decode('utf-8')
        return emoji
    except (UnicodeError, UnicodeEncodeError, UnicodeDecodeError):
        return fallbacks.get(emoji_name, '')

# Configuration
REPO_URL = "https://github.com/Lailloken/Lailloken-UI"
INSTALL_DIR = Path(r"C:\Program Files (x86)\Lailloken-UI")
VERSION_FILE = INSTALL_DIR / "version.json"
BACKUP_DIR = INSTALL_DIR / "backup"
LOG_FILE = Path.home() / "Lailloken-UI-Updater.log"

# Setup logging
def setup_logging():
    """Configure logging to both file and console"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(LOG_FILE, encoding='utf-8'),
            logging.StreamHandler(sys.stdout)
        ]
    )

def print_header():
    """Print a nice header for the script"""
    print("=" * 60)
    print("    Lailloken-UI Updater - Improved Version")
    print("=" * 60)
    print()

def get_current_version():
    """Get the currently installed version"""
    try:
        if VERSION_FILE.exists():
            with open(VERSION_FILE, 'r') as f:
                version_data = json.load(f)
                return version_data.get('version'), version_data.get('installed_date')
        return None, None
    except Exception as e:
        logging.warning(f"Could not read current version: {e}")
        return None, None

def save_version_info(version, release_date):
    """Save version information to file"""
    try:
        version_data = {
            'version': version,
            'release_date': release_date,
            'installed_date': datetime.now().isoformat(),
            'updater_version': '2.0'
        }
        VERSION_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(VERSION_FILE, 'w') as f:
            json.dump(version_data, f, indent=2)
        logging.info(f"Saved version info: {version}")
    except Exception as e:
        logging.error(f"Failed to save version info: {e}")

def get_latest_release_info():
    """Get information about the latest release"""
    try:
        api_url = REPO_URL.replace("https://github.com/", "https://api.github.com/repos/") + "/releases/latest"
        logging.info(f"Checking for latest release: {api_url}")
        
        response = requests.get(api_url, timeout=30)
        response.raise_for_status()
        
        release_data = response.json()
        return {
            'version': release_data['tag_name'],
            'name': release_data['name'],
            'published_date': release_data['published_at'],
            'html_url': release_data['html_url'],
            'zipball_url': release_data['zipball_url'],
            'body': release_data.get('body', 'No description available')
        }
    except requests.RequestException as e:
        logging.error(f"Failed to fetch release information: {e}")
        return None
    except Exception as e:
        logging.error(f"Unexpected error fetching release info: {e}")
        return None

def compare_versions(current_version, latest_version):
    """Compare version strings (basic semantic version comparison)"""
    if not current_version:
        return True  # No current version means update is needed
    
    # Remove 'v' prefix if present
    current = current_version.lstrip('v')
    latest = latest_version.lstrip('v')
    
    try:
        # Split versions into parts and compare
        current_parts = [int(x) for x in current.split('.')]
        latest_parts = [int(x) for x in latest.split('.')]
        
        # Pad shorter version with zeros
        max_len = max(len(current_parts), len(latest_parts))
        current_parts.extend([0] * (max_len - len(current_parts)))
        latest_parts.extend([0] * (max_len - len(latest_parts)))
        
        return latest_parts > current_parts
    except ValueError:
        # If version parsing fails, assume update is needed
        logging.warning(f"Could not parse versions: current='{current}', latest='{latest}'")
        return True

def create_backup():
    """Create a backup of the current installation"""
    try:
        if not INSTALL_DIR.exists():
            logging.info("No existing installation found to backup")
            return True
            
        backup_path = BACKUP_DIR / f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        backup_path.mkdir(parents=True, exist_ok=True)
        
        logging.info(f"Creating backup at: {backup_path}")
        for item in INSTALL_DIR.iterdir():
            if item.name != "backup":  # Don't backup the backup folder
                if item.is_file():
                    shutil.copy2(item, backup_path)
                elif item.is_dir():
                    shutil.copytree(item, backup_path / item.name, dirs_exist_ok=True)
        
        logging.info("Backup created successfully")
        return True
    except Exception as e:
        logging.error(f"Failed to create backup: {e}")
        return False

def download_release(url, download_path):
    """Download the latest release with progress indication"""
    try:
        logging.info(f"Downloading from: {url}")
        response = requests.get(url, stream=True, timeout=60)
        response.raise_for_status()
        
        total_size = int(response.headers.get('content-length', 0))
        downloaded = 0
        
        with open(download_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    file.write(chunk)
                    downloaded += len(chunk)
                    if total_size > 0:
                        percent = (downloaded / total_size) * 100
                        print(f"\rProgress: {percent:.1f}% ({downloaded}/{total_size} bytes)", end='', flush=True)
        
        print()  # New line after progress
        logging.info(f"Download completed: {download_path}")
        return True
    except Exception as e:
        logging.error(f"Failed to download release: {e}")
        return False

def extract_and_install(zip_path, target_folder):
    """Extract and install the downloaded release"""
    try:
        extract_to = zip_path.parent / "extracted"
        
        logging.info(f"Extracting {zip_path} to {extract_to}")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_to)
        
        # Find the extracted folder (should be the only directory)
        extracted_folders = [d for d in extract_to.iterdir() if d.is_dir()]
        if not extracted_folders:
            raise Exception("No folders found in extracted archive")
        
        source_folder = extracted_folders[0]
        logging.info(f"Installing from: {source_folder}")
        
        # Ensure target folder exists
        target_folder.mkdir(parents=True, exist_ok=True)
        
        # Copy files with progress indication
        files_copied = 0
        for root, dirs, files in os.walk(source_folder):
            for file in files:
                src_file = Path(root) / file
                relative_path = src_file.relative_to(source_folder)
                dest_file = target_folder / relative_path
                
                # Create destination directory if it doesn't exist
                dest_file.parent.mkdir(parents=True, exist_ok=True)
                
                # Copy file
                shutil.copy2(src_file, dest_file)
                files_copied += 1
                print(f"\rInstalling... {files_copied} files copied", end='', flush=True)
        
        print()  # New line after progress
        logging.info(f"Installation completed: {files_copied} files copied")
        
        # Clean up extraction folder
        shutil.rmtree(extract_to)
        logging.info("Cleaned up temporary extraction folder")
        
        return True
    except Exception as e:
        logging.error(f"Failed to extract and install: {e}")
        return False

def cleanup_download_file(file_path):
    """Clean up the downloaded zip file"""
    try:
        if file_path.exists():
            file_path.unlink()
            logging.info(f"Cleaned up download file: {file_path}")
    except Exception as e:
        logging.warning(f"Could not clean up download file: {e}")

def get_user_confirmation(message, default=True):
    """Get user confirmation with default value"""
    suffix = " [Y/n]" if default else " [y/N]"
    while True:
        try:
            response = input(f"{message}{suffix}: ").strip().lower()
            if not response:
                return default
            if response in ['y', 'yes']:
                return True
            if response in ['n', 'no']:
                return False
            print("Please answer 'y' or 'n'")
        except KeyboardInterrupt:
            print("\nOperation cancelled by user")
            return False

def main():
    """Main function"""
    setup_logging()
    print_header()
    
    try:
        # Check current version
        current_version, install_date = get_current_version()
        if current_version:
            print(f"Current version: {current_version}")
            if install_date:
                print(f"Installed: {install_date}")
        else:
            print("No current installation detected")
        print()
        
        # Get latest release info
        print("Checking for latest release...")
        latest_release = get_latest_release_info()
        if not latest_release:
            print(f"{get_emoji('error')} Failed to check for updates. Please check your internet connection.")
            return 1
        
        print(f"Latest version: {latest_release['version']}")
        print(f"Released: {latest_release['published_date']}")
        print(f"Name: {latest_release['name']}")
        print()
        
        # Check if update is needed
        if not compare_versions(current_version, latest_release['version']):
            print(f"{get_emoji('success')} You already have the latest version!")
            if not get_user_confirmation("Do you want to reinstall anyway?", False):
                print("No action taken.")
                return 0
        else:
            print(f"{get_emoji('update')} Update available!")
            
        # Show release notes if available
        if latest_release['body'].strip():
            print("Release Notes:")
            print("-" * 40)
            print(latest_release['body'])
            print("-" * 40)
            print()
        
        # Get user confirmation
        if not get_user_confirmation(f"Do you want to download and install {latest_release['version']}?"):
            print("Update cancelled by user.")
            return 0
        
        print()
        print("Starting update process...")
        
        # Create backup
        if INSTALL_DIR.exists():
            if get_user_confirmation("Create backup of current installation?"):
                if not create_backup():
                    print(f"{get_emoji('error')} Backup failed. Continue anyway?")
                    if not get_user_confirmation("", False):
                        return 1
        
        # Download the release
        download_path = Path.cwd() / f"lailloken-ui-{latest_release['version']}.zip"
        print(f"Downloading {latest_release['version']}...")
        if not download_release(latest_release['zipball_url'], download_path):
            print(f"{get_emoji('error')} Download failed!")
            return 1
        
        # Install the release
        print("Installing...")
        if not extract_and_install(download_path, INSTALL_DIR):
            print(f"{get_emoji('error')} Installation failed!")
            cleanup_download_file(download_path)
            return 1
        
        # Save version info
        save_version_info(latest_release['version'], latest_release['published_date'])
        
        # Cleanup
        cleanup_download_file(download_path)
        
        print()
        print(f"{get_emoji('success')} Update completed successfully!")
        print(f"Installed version: {latest_release['version']}")
        print(f"Installation directory: {INSTALL_DIR}")
        print(f"Log file: {LOG_FILE}")
        
        return 0
        
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        return 1
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        print(f"{get_emoji('error')} Unexpected error: {e}")
        return 1

if __name__ == "__main__":
    exit_code = main()
    print(f"\nOperation completed with exit code: {exit_code}")
    input("\nPress any key to continue...")
    sys.exit(exit_code)
