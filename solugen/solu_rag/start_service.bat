@echo off
REM Start vector store service script for Windows

REM Set environment variables
set PYTHONPATH=%PYTHONPATH%;%~dp0..

REM Default parameters
set HOST=0.0.0.0
set PORT=8009
set WORKERS=1
set THREADS=1
set DAEMON=false

REM Parse command line arguments
:parse_args
if "%1"=="" goto start_service
if "%1"=="--host" (
    set HOST=%2
    shift
    shift
    goto parse_args
)
if "%1"=="--port" (
    set PORT=%2
    shift
    shift
    goto parse_args
)
if "%1"=="--workers" (
    set WORKERS=%2
    shift
    shift
    goto parse_args
)
if "%1"=="--threads" (
    set THREADS=%2
    shift
    shift
    goto parse_args
)
if "%1"=="--daemon" (
    set DAEMON=true
    shift
    goto parse_args
)
if "%1"=="-h" goto help
if "%1"=="--help" goto help
echo Unknown parameter: %1
exit /b 1

:help
echo Usage: %0 [--host HOST] [--port PORT] [--workers WORKERS] [--threads THREADS] [--daemon]
echo   --host     Service host address (default: 0.0.0.0)
echo   --port     Service port (default: 8009)
echo   --workers  Number of worker processes (default: 1)
echo   --threads  Number of threads per worker (default: 1)
echo   --daemon   Run in background mode
exit /b 0

:start_service
echo Daemon mode: %DAEMON%

REM Start service
if "%DAEMON%"=="true" (
    echo Starting service in background mode...
    start /b python start_vector_service.py --host %HOST% --port %PORT% --workers %WORKERS% --threads %THREADS% > vector_service.log 2>&1
    echo Service started in background
    echo Log file: vector_service.log
) else (
    echo Starting service in foreground mode...
    python start_vector_service.py --host %HOST% --port %PORT% --workers %WORKERS% --threads %THREADS%
)