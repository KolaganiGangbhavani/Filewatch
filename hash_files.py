import hashlib
import os

def hash_file(path):
    try:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            while chunk := f.read(4096):
                h.update(chunk)
        return h.hexdigest()
    except FileNotFoundError:
        return None

if __name__ == "__main__":
    folder = "test_folder"
    for filename in sorted(os.listdir(folder)):
        path = os.path.join(folder, filename)
        if os.path.isfile(path):
            print(filename, "->", hash_file(path))
            print("missing.txt ->", hash_file("test_folder/missing.txt"))