import hashlib

def hash_string(input_str):
    return hashlib.sha256(input_str.encode()).hexdigest()

def hash_file(filepath):
    sha256 = hashlib.sha256()
    with open(filepath, 'rb') as f:
        while chunk := f.read(8192):
            sha256.update(chunk)
    return sha256.hexdigest()
