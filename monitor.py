from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time
from logger import log_event
from alert_system import send_alert
from hash_checker import calculate_hash
from config import WATCH_DIRECTORY, SENSITIVE_FILES

file_hashes = {}

class MonitorHandler(FileSystemEventHandler):

    def on_created(self, event):
        log_event(f"File created: {event.src_path}")
        check_sensitive(event.src_path)

    def on_deleted(self, event):
        log_event(f"File deleted: {event.src_path}")

    def on_modified(self, event):
      log_event(f"File modified: {event.src_path}")
    
      check_integrity(event.src_path)
      check_sensitive(event.src_path)   # 🔥 ADD THIS LINE

    def on_moved(self, event):
        log_event(f"File moved: {event.src_path} -> {event.dest_path}")
        check_sensitive(event.dest_path)

def check_sensitive(file_path):
    for file in SENSITIVE_FILES:
        if file in file_path:
            send_alert(f"Sensitive file accessed: {file_path}")

def check_integrity(file_path):
    new_hash = calculate_hash(file_path)
    old_hash = file_hashes.get(file_path)

    if old_hash and new_hash != old_hash:
        send_alert(f"⚠️ Integrity violation: {file_path}")

    file_hashes[file_path] = new_hash