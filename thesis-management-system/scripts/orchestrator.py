import os
import sys
import subprocess
import platform
import time

# List of services in order
SERVICES = [
    "services/auth-service",
    "api-gateway",
    "services/group-service",
    "services/document-service",
    "services/evaluation-service",
    "services/reporting-service",
    "services/analytics-service"
]

def get_env_info():
    os_type = platform.system()
    if os_type == "Windows":
        return "Windows", "venv\\Scripts\\python.exe", "venv\\Scripts\\pip.exe"
    else:
        return "Linux", "venv/bin/python", "venv/bin/pip"

def setup_environment(pip_path):
    print("--- [1/3] Environment Setup ---")
    if not os.path.exists(".env"):
        with open(".env", "w") as f:
            f.write("FLASK_ENV=development\nSECRET_KEY=dev-key-123\nJWT_SECRET_KEY=thesis-secret-2025")

    for service in SERVICES:
        req_path = os.path.join(service, "requirements.txt")
        if os.path.exists(req_path):
            print(f"[INSTALL] {service}...")
            subprocess.check_call([pip_path, "install", "-q", "-r", req_path])

def run_services(python_path):
    processes = []
    print("\n--- [2/3] Launching Services ---")
    
    for i, service in enumerate(SERVICES):
        app_path = os.path.join(service, "app.py")
        if not os.path.exists(app_path): continue

        service_name = os.path.basename(service)
        
        # 1. AUTH SERVICE (Always Interactive/Foreground)
        if i == 0:
            print(f"[AUTH] Starting {service_name} in this window...")
            p = subprocess.Popen([python_path, app_path])
            processes.append(p)
            time.sleep(3) 
        
        # 2. OTHER SERVICES
        else:
            if platform.system() == "Windows":
                # FIXED SYNTAX: The first empty quotes "" are for the Title
                # This prevents Windows from thinking the title is the program path.
                cmd = f'start "{service_name}" "{python_path}" "{app_path}"'
                subprocess.Popen(cmd, shell=True)
                print(f"[WINDOW] Opened {service_name} in a new terminal.")
            else:
                # Linux behavior (Background)
                p = subprocess.Popen([python_path, app_path], stdout=subprocess.DEVNULL)
                processes.append(p)
                print(f"[BACKGROUND] Started {service_name}")

    print("\n--- [3/3] System Online ---")
    print("Press Ctrl+C in THIS window to stop foreground services.")

    try:
        while True:
            # We only monitor processes in 'processes' list
            # (Windows 'start' processes are detached and don't need monitoring here)
            for p in processes:
                if p.poll() is not None:
                    print(f"\n[INFO] Service (PID {p.pid}) has finished or stopped.")
                    processes.remove(p)
            time.sleep(2)
    except KeyboardInterrupt:
        print("\n[SHUTDOWN] Stopping services...")
        for p in processes:
            p.terminate()
        # Note: Detached Windows windows must be closed manually or via taskkill
        if platform.system() == "Windows":
             print("[TIP] You may need to close the separate service windows manually.")

if __name__ == "__main__":
    os_name, py_path, pip_path = get_env_info()
    if not os.path.exists("venv"):
        subprocess.check_call([sys.executable, "-m", "venv", "venv"])
    
    setup_environment(pip_path)
    run_services(py_path)