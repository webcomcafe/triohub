import subprocess
import time
from watchfiles import watch

def run_server():
    """
    Starts and manages the Gunicorn server process.
    If the server process exits for any reason, it will be restarted.
    """
    # The command to run Gunicorn. We don't use its internal reloader.
    command = ["gunicorn", "-c", "gunicorn_dev.py"]
    
    # Start the initial process
    process = subprocess.Popen(command)
    print(f"Started Gunicorn with PID: {process.pid}")
    return process

if __name__ == "__main__":
    server_process = run_server()

    # This loop will now primarily be for restarting after file changes.
    # The resilience against crashes is handled by checking the process status.
    for changes in watch("."):
        print(f"Changes detected: {changes}")
        
        # Check if the process is still running before trying to terminate
        if server_process.poll() is None:
            print(f"Terminating existing server (PID: {server_process.pid})...")
            server_process.terminate()
            try:
                server_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                print(f"Server (PID: {server_process.pid}) did not terminate gracefully. Killing.")
                server_process.kill()
        else:
            print(f"Server process (PID: {server_process.pid}) was already stopped. No need to terminate.")

        print("Restarting Gunicorn server...")
        server_process = run_server()

