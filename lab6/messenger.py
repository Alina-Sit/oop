import queue
import threading
from multiprocessing.connection import Client, Listener

AUTH = b"oop-lab6"
PORTS = {"object2": 50112, "object3": 50113}


def address(name):
    return ("127.0.0.1", PORTS[name])


def ask(name, message, wait=5.0):
    try:
        conn = Client(address(name), authkey=AUTH)
    except Exception:
        return None
    try:
        conn.send(message)
        if conn.poll(wait):
            return conn.recv()
        return None
    except Exception:
        return None
    finally:
        conn.close()


def is_alive(name):
    return ask(name, ("ping",), 1.0) == ("pong",)


class Inbox:
    def __init__(self, name):
        self.listener = Listener(address(name), authkey=AUTH)
        self.items = queue.Queue()
        self.closed = False
        threading.Thread(target=self.accept_loop, daemon=True).start()

    def accept_loop(self):
        while not self.closed:
            try:
                conn = self.listener.accept()
            except Exception:
                continue
            threading.Thread(target=self.receive, args=(conn,), daemon=True).start()

    def receive(self, conn):
        try:
            message = conn.recv()
            if message == ("ping",):
                conn.send(("pong",))
                conn.close()
            else:
                self.items.put((message, conn))
        except Exception:
            conn.close()

    def take(self):
        try:
            return self.items.get_nowait()
        except queue.Empty:
            return None

    def close(self):
        self.closed = True
        try:
            self.listener.close()
        except Exception:
            pass
