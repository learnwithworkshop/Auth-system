import base64
data = b'{"user":"cyba"}'
encoded =base64.b64encode(data)
print(encoded)

decoded = base64.b64decode(encoded)
print(decoded)
