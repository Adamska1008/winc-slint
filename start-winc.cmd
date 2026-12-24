@echo off
setlocal
set "WINC=%LOCALAPPDATA%\Programs\winc\winc.exe"
if not exist "%WINC%" (
    echo Winc was not found in the default per-user install directory.
    pause
    exit /b 1
)
if exist "%~dp0.tools\lsp\slint-lsp.exe" set "PATH=%~dp0.tools\lsp;%PATH%"
if exist "%~dp0.tools\viewer\slint-viewer.exe" set "PATH=%~dp0.tools\viewer;%PATH%"
if /i "%~1"=="--check" (
    slint-lsp.exe --version || exit /b 1
    slint-viewer.exe --check "%~dp0examples\demo.slint" || exit /b 1
    "%WINC%" plugin check "%~dp0plugins\slint"
    exit /b
)
start "" "%WINC%" --new-instance "%~dp0examples\demo.slint"
