import hashlib

"""text = "Hello World!"
hash_object = hashlib.sha512(text.encode())
hash_digest = hash_object.hexdigest()
print("SHA Hash of", text, "is", hash_digest)"""

def hash_file(file_path):
    h = hashlib.new("sha256")
    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(1024)
            if chunk == b"":
                break
            h.update(chunk)
    return h.hexdigest()

def verify_integrity(file1, file2):
    hash1 = hash_file(file1)
    hash2 = hash_file(file2)
    print("Checking integrity between", file1, "and", file2)
    if hash1 == hash2:
        return "File is intact"
    return "Corrupted file"


if __name__ == "__main__":
    """object = hash_file("hello.text")
    print("SHA Hash of File is:", object)"""
    print(verify_integrity("hello.text", "copy.text"))