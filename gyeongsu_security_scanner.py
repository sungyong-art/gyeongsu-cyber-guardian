import os
import re
import datetime
from dotenv import load_dotenv

# 경수 요원의 기본 설정 로드
load_dotenv()

class GyeongsuSecurityScanner:
    def __init__(self):
        self.base_dir = r"c:\Users\UserK\sungyong"
        self.report_file = r"c:\Users\UserK\sungyong\HQ_Communication_Board.md"
        # 보안 위협 패턴 (API 키 등)
        self.patterns = {
            "Google API Key": r"AIzaSy[A-Za-z0-9_-]{33}",
            "ElevenLabs API Key": r"sk_[a-z0-9]{48}",
            "Pexels API Key": r"[a-zA-Z0-9]{56}",
            "Generic Secret": r'["\'](key|secret|password|token)["\']\s*:\s*["\'][^"\']{10,}["\']'
        }
        self.ignore_files = [".env", "service-account.json", "client_secrets.json", "token.pickle", "token.json"]
        self.ignore_dirs = ["__pycache__", ".git", ".agent", "node_modules"]

    def scan_for_secrets(self):
        findings = []
        for root, dirs, files in os.walk(self.base_dir):
            # 무시할 디렉토리 제외
            dirs[:] = [d for d in dirs if d not in self.ignore_dirs]
            
            for file in files:
                if file.endswith((".py", ".js", ".html", ".sh", ".bat", ".json")) and file not in self.ignore_files:
                    path = os.path.join(root, file)
                    try:
                        with open(path, "r", encoding="utf-8", errors="ignore") as f:
                            content = f.read()
                            for name, pattern in self.patterns.items():
                                matches = re.finditer(pattern, content)
                                for match in matches:
                                    # .env 로딩 코드나 환경 변수 호출 코드는 제외 시도
                                    line_no = content.count('\n', 0, match.start()) + 1
                                    findings.append(f"🔴 [{name}] 발견! 위치: {os.path.relpath(path, self.base_dir)} (Line {line_no})")
                    except Exception as e:
                        print(f"파일 읽기 오류 ({path}): {e}")
        return findings

    def check_gitignores(self):
        missing_ignores = []
        for agent_dir in ["Reo Agent", "Reo Junior Agent", "Runa Music", "Kodari Agent", "Youngja Agent"]:
            path = os.path.join(self.base_dir, agent_dir)
            if os.path.exists(path):
                gitignore = os.path.join(path, ".gitignore")
                if not os.path.exists(gitignore):
                    missing_ignores.append(f"⚠️ [.gitignore 누락] {agent_dir} 에 보안 차단막이 없습니다!")
        return missing_ignores

    def update_board(self, findings, ign_findings):
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status = "🛡️ 안전 (Clear)" if not findings and not ign_findings else "🚨 위협 감지 (Warning)"
        emoji = "![완료](https://raw.githubusercontent.com/wonseokjung/solopreneur-ai-agents/main/agents/gyeongsu/assets/gyeongsu_success.png)" if status == "🛡️ 안전 (Clear)" else "![차단](https://raw.githubusercontent.com/wonseokjung/solopreneur-ai-agents/main/agents/gyeongsu/assets/gyeongsu_warning.png)"
        
        report_content = f"""
---

## 🚔 [경수의 정기 보안 순찰 보고]

**일시:** {now}
**상태:** {status}

{emoji}

**[순찰 결과 요약]**
"""
        if not findings and not ign_findings:
            report_content += "✅ 현재 본부 내 모든 에이전트들의 구역이 깨끗합니다. 노출된 API 키 없음!\n"
        else:
            if findings:
                report_content += "### 👮‍♂️ 보안 위협 요소를 즉시 조치하십시오!\n"
                for f in findings:
                    report_content += f"- {f}\n"
            if ign_findings:
                report_content += "### ⚠️ 설정 미비 사항\n"
                for f in ign_findings:
                    report_content += f"- {f}\n"

        report_content += "\n**경수 요원은 24시간 대표님의 안전을 감시 중입니다! 단결! 🫡**\n"

        try:
            with open(self.report_file, "a", encoding="utf-8") as f:
                f.write(report_content)
            print("✅ 소통망에 보고서 제출 완료!")
        except Exception as e:
            print(f"보고서 업데이트 실패: {e}")

    def run(self):
        print(f"🚀 [경수 요원] 정기 보안 순찰 시작... ({datetime.datetime.now()})")
        findings = self.scan_for_secrets()
        ign_findings = self.check_gitignores()
        self.update_board(findings, ign_findings)
        print("🏁 정기 순찰 종료.")

if __name__ == "__main__":
    scanner = GyeongsuSecurityScanner()
    scanner.run()
