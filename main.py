from watchdog.observers import Observer
from monitor import MonitorHandler
from config import WATCH_DIRECTORY
import time

if __name__ == "__main__":
    event_handler = MonitorHandler()
    observer = Observer()
    observer.schedule(event_handler, ".", recursive=True)

    observer.start()
    print("Monitoring started...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    
    observer.join()