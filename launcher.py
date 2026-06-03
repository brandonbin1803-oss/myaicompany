import os
import subprocess
import sys
from pathlib import Path

def main():
    hermes_home = Path('./hermes-home')
    hermes_home.mkdir(exist_ok=True)
    os.environ['HERMES_HOME'] = str(hermes_home.resolve())

    print("🚀 Starting Hermes AI Company...")
    print("Loading profiles and cron jobs...")

    try:
        subprocess.run([sys.executable, '-m', 'hermes', 'gateway', 'run'], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed with {e.returncode}")
        sys.exit(e.returncode)
    except Exception as e:
        print(f"❌ Start error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
