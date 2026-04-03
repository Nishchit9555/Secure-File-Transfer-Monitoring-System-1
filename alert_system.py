import winsound
import time

def send_alert(message):
    print("🚨 ALERT:", message)

    # Play loud system alert sound multiple times
    for _ in range(3):
        winsound.MessageBeep(winsound.MB_ICONHAND)
        time.sleep(0.3)