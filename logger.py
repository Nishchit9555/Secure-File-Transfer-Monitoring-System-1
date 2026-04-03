import logging

logging.basicConfig(
    filename="logs/activity.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def log_event(message):
    print(message)
    logging.info(message)