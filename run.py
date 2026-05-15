import uvicorn
import multiprocessing
import subprocess
import sys
import time

def run_api():
    uvicorn.run("app:app", host="127.0.0.1", port=8000)

def run_scheduler():
    subprocess.check_call([sys.executable, "-m", "taskiq", "scheduler", "src.tasks.broker:scheduler"])

def run_worker():
    subprocess.check_call([sys.executable, "-m", "taskiq", "worker", "src.tasks.workers:broker"])

if __name__ == "__main__":
    processes = [
        multiprocessing.Process(target=run_api),
        multiprocessing.Process(target=run_worker),
    ]
    for p in processes: p.start()
    
    time.sleep(2)
    sched_p = multiprocessing.Process(target=run_scheduler)
    sched_p.start()
    processes.append(sched_p)

    try:
        for p in processes: p.join()
    except KeyboardInterrupt:
        for p in processes: p.terminate()