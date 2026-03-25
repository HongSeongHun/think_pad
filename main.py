import os
import subprocess

def check_github_connection():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("[실패] GITHUB_TOKEN 환경변수가 설정되어 있지 않습니다.")
        return False

    import urllib.request
    import json

    req = urllib.request.Request(
        "https://api.github.com/user",
        headers={
            "Authorization": f"token {token}",
            "Accept": "application/vnd.github.v3+json"
        }
    )
    try:
        with urllib.request.urlopen(req) as res:
            user = json.loads(res.read().decode())
            print(f"[성공] GitHub 연결 완료 — 사용자: {user['login']}")
            return True
    except Exception as e:
        print(f"[실패] GitHub API 연결 오류: {e}")
        return False

def git_push():
    try:
        # 변경사항 스테이징
        subprocess.run(["git", "add", "."], check=True)

        # 커밋 (변경사항 없으면 스킵)
        result = subprocess.run(
            ["git", "commit", "-m", "chore: GitHub 연동 테스트"],
            capture_output=True, text=True
        )
        if "nothing to commit" in result.stdout or result.returncode == 1:
            print("[알림] 커밋할 변경사항 없음 — push 진행")
        else:
            print(f"[성공] 커밋 완료")

        # push
        push_result = subprocess.run(
            ["git", "push", "origin", "main"],
            capture_output=True, text=True
        )
        if push_result.returncode == 0:
            print("[성공] GitHub push 완료!")
        else:
            print(f"[실패] push 오류: {push_result.stderr.strip()}")
            return False
        return True
    except subprocess.CalledProcessError as e:
        print(f"[실패] git 명령 오류: {e}")
        return False

if __name__ == "__main__":
    print("=== GitHub 연동 시작 ===")
    connected = check_github_connection()
    if connected:
        pushed = git_push()
        if pushed:
            print("=== 연동 완료! GitHub에 정상적으로 push 되었습니다. ===")
