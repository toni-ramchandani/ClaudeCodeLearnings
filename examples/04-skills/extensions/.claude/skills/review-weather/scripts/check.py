import json
import subprocess
import sys
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[4]
    try:
        result = subprocess.run(
            [sys.executable, '-B', '-m', 'unittest', '-v', 'test_weather_service'],
            cwd=root, capture_output=True, text=True, timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(json.dumps({'status': 'ERROR', 'reason': type(exc).__name__}))
        return 2
    print(json.dumps({'status': 'PASS' if result.returncode == 0 else 'FAIL',
                      'exit_code': result.returncode, 'output': result.stdout + result.stderr}))
    return 0 if result.returncode == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
