import hashlib


def sha1(data):

    h = hashlib.sha1()

    h.update(data.encode())

    return h.hexdigest()
