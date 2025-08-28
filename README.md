# Lailloken-UI Updater

An enhanced updater utility for [Lailloken-UI](https://github.com/Lailloken/Lailloken-UI) with improved error handling, emoji support, and Windows compatibility.

## 🚀 Features

- **Automatic Updates**: Checks for and downloads the latest Lailloken-UI releases from GitHub
- **Administrator Privileges**: Automatically requests admin rights when needed
- **Smart Error Handling**: Comprehensive error checking with user-friendly feedback
- **Cross-Platform Emoji Support**: Displays emojis when supported, falls back to text indicators on older terminals
- **Backup System**: Optional backup creation before updates
- **Progress Indicators**: Real-time download and installation progress
- **Version Tracking**: Keeps track of installed versions and dates
- **Detailed Logging**: Comprehensive logging for troubleshooting

## 📋 Requirements

- **Windows** (Windows 10/11 recommended)
- **Python 3.6+** with pip
- **Administrator privileges** (will be requested automatically)
- **Internet connection** for downloading updates

### Python Dependencies
- `requests` (automatically installed if missing)
- Standard library modules: `os`, `zipfile`, `json`, `shutil`, `logging`, `pathlib`

## 📥 Installation

1. Download both files to the same directory:
   - `Lailloken-UI.bat`
   - `Lailloken-UI.py`

2. Right-click on `Lailloken-UI.bat` and select "Run as administrator" (or just double-click - it will request admin privileges automatically)

## 🎯 Usage

### Simple Usage
```batch
.\Lailloken-UI.bat
```

### What It Does
1. **Checks Prerequisites**: Verifies Python installation and required packages
2. **Version Check**: Compares your current version with the latest GitHub release
3. **User Confirmation**: Asks before downloading/installing updates
4. **Backup Option**: Offers to backup your current installation
5. **Download & Install**: Downloads and extracts the latest version
6. **Cleanup**: Removes temporary files and provides completion summary

### Default Installation Directory
```
C:\Program Files (x86)\Lailloken-UI\
```

## 🛠️ Technical Details

### Architecture
- **Batch Script** (`Lailloken-UI.bat`): Entry point with Windows-specific setup
- **Python Script** (`Lailloken-UI.py`): Core updater logic with cross-platform compatibility

### Emoji Support
The updater intelligently handles emoji display:
- ✅ **Success** → `[OK]` fallback
- ❌ **Error** → `[ERROR]` fallback
- 🔄 **Update** → `[UPDATE]` fallback
- ⚠️ **Warning** → `[WARN]` fallback

### File Structure
```
├── Lailloken-UI.bat          # Windows batch launcher
├── Lailloken-UI.py           # Python updater core
├── README.md                 # This file
└── .git/                     # Git repository data
```

## 📝 Logging

Logs are saved to: `%USERPROFILE%\Lailloken-UI-Updater.log`

Example log location:
```
C:\Users\YourUsername\Lailloken-UI-Updater.log
```

## 🔧 Configuration

### Customizing Installation Directory
Edit the Python script and modify the `INSTALL_DIR` variable:
```python
INSTALL_DIR = Path(r"C:\Your\Custom\Path\Lailloken-UI")
```

### Changing Repository Source
Modify the `REPO_URL` in the Python script:
```python
REPO_URL = "https://github.com/YourUsername/YourRepo"
```

## 🐛 Troubleshooting

### Common Issues

**"Python is not installed or not in PATH"**
- Install Python from [python.org](https://python.org)
- Ensure "Add Python to PATH" is checked during installation

**"Failed to request administrator privileges"**
- Right-click the `.bat` file and select "Run as administrator"
- Check Windows UAC settings

**"Failed to check for updates"**
- Check your internet connection
- Verify the GitHub repository is accessible
- Check firewall/antivirus settings

**Emoji Display Issues**
- The script automatically falls back to text indicators
- For better emoji support, use Windows Terminal or update your console

### Debug Mode
Check the log file for detailed error information:
```batch
type "%USERPROFILE%\Lailloken-UI-Updater.log"
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📜 License

This project is provided as-is for use with Lailloken-UI. Please respect the original Lailloken-UI project's license terms.

## 🙏 Acknowledgments

- Thanks to [Lailloken](https://github.com/Lailloken) for the original Lailloken-UI project
- Built with improvements for Windows compatibility and user experience

## 📊 Version History

### v2.0 (Current)
- ✅ Fixed batch file syntax errors
- ✅ Added emoji fallback support
- ✅ Improved UTF-8 encoding handling
- ✅ Enhanced error messages and user feedback
- ✅ Better Windows terminal compatibility

### v1.0 (Original)
- Basic update functionality
- GitHub API integration
- Backup system

---

## 🔗 Related Projects

- [Lailloken-UI](https://github.com/Lailloken/Lailloken-UI) - The main project this updater supports
