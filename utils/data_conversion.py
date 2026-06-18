import base64

def bytes_to_b64str(b):
    return base64.b64encode(b).decode('utf-8')

def b64str_to_bytes(s):
    return base64.b64decode(s.encode('utf-8'))
