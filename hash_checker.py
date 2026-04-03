import hashlib

def calculate_hash(file_path):
    try:
        with open(file_path, 'rb') as f:
            data = f.read()
            return hashlib.sha256(data).hexdigest()
    except:
        return None