import subprocess
import sys

processes = []

def run(cmd):
    return subprocess.Popen(cmd, shell=True)

try:
    print("🚀 Starting Chrono-Watt...")

    # Start FastAPI
    processes.append(run("uvicorn api.server:app --reload"))

    # Start Frontend (Three.js)
    processes.append(run("cd frontend && npx serve"))

    # Start Streamlit
    processes.append(run("streamlit run dashboard/app.py"))

    # Keep running
    for p in processes:
        p.wait()

except KeyboardInterrupt:
    print("\n🛑 Stopping all services...")
    for p in processes:
        p.kill()