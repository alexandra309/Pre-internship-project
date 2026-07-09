@echo off
echo ===================================================
echo    Pornire Ecosistem IoT Telemetry
echo ===================================================

echo.
echo 1. Pornim XAMPP (Baza de date MySQL)...
:: Ajustează calea dacă XAMPP este instalat în altă parte
start "" "C:\xampp\xampp-control.exe"

echo.
echo 2. Deschidem mediul de dezvoltare VS Code...
start cmd /c "code ."

echo.
echo 3. Pornim containerele Docker in background...
:: Aici punem numele exacte ale containerelor tale
docker start mynodered bot_interfata backend_securitate

echo.
echo 4. Pornim aplicatia mobila Streamlit...
:: Acest rand va deschide o noua fereastra de terminal special pentru Streamlit
start cmd /k "streamlit run app_mobile.py"

echo.
echo Toate sistemele au fost initiate cu succes!
pause