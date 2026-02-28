from collections import deque

class RollingWindow:
    def __init__(self, size=20):
        self.buffer = deque(maxlen=size)

    def add(self, data):
        self.buffer.append(data)

    def get_all(self):
        return list(self.buffer)