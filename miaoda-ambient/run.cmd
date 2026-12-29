@echo off
setlocal DisableDelayedExpansion
set "arch=%PROCESSOR_ARCHITECTURE%"
if defined PROCESSOR_ARCHITEW6432 set "arch=%PROCESSOR_ARCHITEW6432%"
set "key=win-x64"
if /I "%arch%"=="ARM64" set "key=win-arm64"
"%USERPROFILE%\.mewdex\rc1-%key%\python\python.exe" -I -B -X utf8 "%~dp0entry.py" %*
exit /b %errorlevel%
