@echo off
title TAPAK Cibaduyut - server lokal
cd /d "%~dp0"

echo.
echo  TAPAK CIBADUYUT
echo  Menjalankan server lokal di http://127.0.0.1:4174/
echo  Tekan Ctrl+C untuk berhenti.
echo.

start "" "http://127.0.0.1:4174/"
python -m http.server 4174 --bind 127.0.0.1
if errorlevel 1 (
  echo.
  echo  Python tidak ditemukan. Coba jalankan:
  echo  npx serve -l 4174 .
  pause
)
