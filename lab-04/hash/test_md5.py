import hashlib
from md5_hash import md5

# Run: python test_md5.py. Lengths 0-199 cover every padding case.
for length in range(200):
    data = bytes(range(length))
    assert md5(data) == hashlib.md5(data).hexdigest(), length
print("OK")
