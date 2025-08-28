@echo off
:: ============================================================================
:: Lailloken-UI Updater - Improved Batch Script
:: Runs the Lailloken-UI Python updater with administrator privileges
:: Features:
:: - Enhanced error checking
:: - Better user feedback
:: - Proper cleanup and exit handling
:: - Python environment validation
:: ============================================================================

setlocal EnableDelayedExpansion

:: Configuration
set "SCRIPT_NAME=Lailloken-UI Updater"
set "PYTHON_SCRIPT=%~dp0Lailloken-UI.py"
set FALLBACK_SCRIPT="C:\Program Files (x86)\Lailloken-UI\Lailloken-UI.py"
set "LOG_FILE=%USERPROFILE%\Lailloken-UI-Updater.log"

:: Colors for output (if supported)
set "COLOR_RED=[91m"
set "COLOR_GREEN=[92m"
set "COLOR_YELLOW=[93m"
set "COLOR_BLUE=[94m"
set "COLOR_RESET=[0m"

echo.
echo %COLOR_BLUE%============================================================================
echo                    %SCRIPT_NAME% - Improved Version
echo ============================================================================%COLOR_RESET%
echo.

:: Check if the script is running as administrator
echo %COLOR_BLUE%[INFO]%COLOR_RESET% Checking administrator privileges...
openfiles >nul 2>&1
if %errorlevel% neq 0 (
    echo %COLOR_YELLOW%[WARN]%COLOR_RESET% Administrator privileges required.
    echo %COLOR_BLUE%[INFO]%COLOR_RESET% Requesting administrative privileges...
    echo.
    powershell -Command "Start-Process cmd -ArgumentList '/c \"%~f0\"' -Verb RunAs -Wait" 2>nul
    if !errorlevel! neq 0 (
        echo %COLOR_RED%[ERROR]%COLOR_RESET% Failed to request administrator privileges.
        echo Please run this script as an administrator.
        goto :error_exit
    )
    echo %COLOR_GREEN%[SUCCESS]%COLOR_RESET% Administrator privileges obtained.
    exit /b 0
) else (
    echo %COLOR_GREEN%[SUCCESS]%COLOR_RESET% Running with administrator privileges.
)

echo.

:: Check if Python is installed and accessible
echo %COLOR_BLUE%[INFO]%COLOR_RESET% Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo %COLOR_RED%[ERROR]%COLOR_RESET% Python is not installed or not in PATH.
    echo Please install Python from https://python.org and ensure it's added to PATH.
    goto :error_exit
)

:: Get Python version for display
for /f "tokens=*" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo %COLOR_GREEN%[SUCCESS]%COLOR_RESET% Found !PYTHON_VERSION!

:: Check for required Python packages
echo %COLOR_BLUE%[INFO]%COLOR_RESET% Checking required Python packages...
python -c "import requests, zipfile, json, pathlib" 2>nul
if %errorlevel% neq 0 (
    echo %COLOR_YELLOW%[WARN]%COLOR_RESET% Some required Python packages may be missing.
    echo %COLOR_BLUE%[INFO]%COLOR_RESET% Attempting to install required packages...
    python -m pip install requests 2>nul
    if !errorlevel! neq 0 (
        echo %COLOR_RED%[ERROR]%COLOR_RESET% Failed to install required packages.
        echo Please run: python -m pip install requests
        goto :error_exit
    )
    echo %COLOR_GREEN%[SUCCESS]%COLOR_RESET% Required packages are available.
) else (
    echo %COLOR_GREEN%[SUCCESS]%COLOR_RESET% All required packages are available.
)

echo.

:: Check if the Python script exists
echo %COLOR_BLUE%[INFO]%COLOR_RESET% Looking for Python scripts...

if exist "%PYTHON_SCRIPT%" (
    set "SCRIPT_TO_RUN=%PYTHON_SCRIPT%"
    echo %COLOR_GREEN%[SUCCESS]%COLOR_RESET% Found improved Python script: %PYTHON_SCRIPT%
    goto :script_found
)

if exist %FALLBACK_SCRIPT% (
    set SCRIPT_TO_RUN=%FALLBACK_SCRIPT%
    echo %COLOR_YELLOW%[WARN]%COLOR_RESET% Improved script not found, using fallback: %FALLBACK_SCRIPT%
    goto :script_found
)

echo %COLOR_RED%[ERROR]%COLOR_RESET% Python script not found in either location:
echo   - %PYTHON_SCRIPT%
echo   - %FALLBACK_SCRIPT%
goto :error_exit

:script_found

echo.
echo %COLOR_BLUE%[INFO]%COLOR_RESET% Starting update process...
echo %COLOR_BLUE%[INFO]%COLOR_RESET% Log file: %LOG_FILE%
echo.

:: Run the Python script and capture exit code
python "!SCRIPT_TO_RUN!"
set "PYTHON_EXIT_CODE=!errorlevel!"

echo.
echo %COLOR_BLUE%============================================================================

:: Check the exit code and provide appropriate feedback
if !PYTHON_EXIT_CODE! equ 0 (
    echo %COLOR_GREEN%[SUCCESS]%COLOR_RESET% Update process completed successfully!
) else (
    echo %COLOR_RED%[ERROR]%COLOR_RESET% Update process failed with exit code: !PYTHON_EXIT_CODE!
    echo Check the log file for details: %LOG_FILE%
)

echo %COLOR_BLUE%============================================================================%COLOR_RESET%
echo.

goto :normal_exit

:error_exit
echo.
echo %COLOR_RED%============================================================================
echo                            ERROR OCCURRED
echo ============================================================================%COLOR_RESET%
echo.
echo The script encountered an error and cannot continue.
echo Please check the error messages above and try again.
echo.
echo If the problem persists:
echo 1. Ensure you have Python installed with the 'requests' package
echo 2. Run as Administrator
echo 3. Check your internet connection
echo 4. Check the log file: %LOG_FILE%
echo.
set "PYTHON_EXIT_CODE=1"
goto :final_pause

:normal_exit
if !PYTHON_EXIT_CODE! neq 0 (
    echo For troubleshooting:
    echo 1. Check the log file: %LOG_FILE%
    echo 2. Ensure internet connectivity
    echo 3. Verify the Lailloken-UI repository is accessible
    echo.
)

:final_pause
echo Press any key to exit...
pause >nul

:: Final cleanup
endlocal
exit /b !PYTHON_EXIT_CODE!
