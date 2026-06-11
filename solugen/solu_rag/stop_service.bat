@echo off
REM Stop vector store service script for Windows

set PORT=%1
if "%PORT%"=="" set PORT=8009

echo Stopping vector store service (port: %PORT%)...

REM Method 1: Kill by port
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":%PORT%"') do (
    if not "%%a"=="0" (
        echo Found process PID: %%a
        taskkill /PID %%a /F >nul 2>&1
        echo Process %%a stopped
    )
)

REM Method 2: Kill by process name containing start_vector_service
for /f "tokens=2" %%a in ('wmic process where "commandline like '%%start_vector_service.py%%'" get processid /format:csv 2^>nul ^| findstr /r "[0-9]"') do (
    echo Stopping vector service process: %%a
    taskkill /PID %%a /F >nul 2>&1
)

echo Vector store services stopped