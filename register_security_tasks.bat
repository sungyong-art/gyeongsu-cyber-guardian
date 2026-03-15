@echo off
echo 👮‍♂️ [경수 요원] Windows 작업 스케줄러에 정기 순찰 임무를 등록합니다...

:: 07:00 순찰 등록
schtasks /create /tn "Gyeongsu_Security_Scan_0700" /tr "python \"c:\Users\UserK\sungyong\Gyeong-su Cyber Guardian\gyeongsu_security_scanner.py\"" /sc daily /st 07:00 /f

:: 13:00 순찰 등록
schtasks /create /tn "Gyeongsu_Security_Scan_1300" /tr "python \"c:\Users\UserK\sungyong\Gyeong-su Cyber Guardian\gyeongsu_security_scanner.py\"" /sc daily /st 13:00 /f

:: 17:00 순찰 등록
schtasks /create /tn "Gyeongsu_Security_Scan_1700" /tr "python \"c:\Users\UserK\sungyong\Gyeong-su Cyber Guardian\gyeongsu_security_scanner.py\"" /sc daily /st 17:00 /f

:: 23:00 순찰 등록
schtasks /create /tn "Gyeongsu_Security_Scan_2300" /tr "python \"c:\Users\UserK\sungyong\Gyeong-su Cyber Guardian\gyeongsu_security_scanner.py\"" /sc daily /st 23:00 /f

echo.
echo ✅ 모든 정기 순찰 임무가 성공적으로 등록되었습니다! 
echo 이제 매일 정해진 시간에 제가 본부를 싹 훑고 보고서를 올리겠습니다.
pause
