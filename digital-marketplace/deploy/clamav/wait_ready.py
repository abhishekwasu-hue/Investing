"""Poll clamd until it answers PING (signatures loaded). Usage: python wait_ready.py HOST PORT [TIMEOUT_SECONDS]. Prints the seconds it took."""
import socket, sys, time
host, port = sys.argv[1], int(sys.argv[2]); limit = int(sys.argv[3]) if len(sys.argv) > 3 else 600
t0 = time.time()
while time.time() - t0 < limit:
    try:
        s = socket.create_connection((host, port), timeout=3); s.sendall(b"zPING\0")
        if s.recv(16).startswith(b"PONG"):
            print(f"clamd ready after {time.time() - t0:.0f} s"); sys.exit(0)
    except OSError:
        pass
    time.sleep(5)
print("clamd did not become ready in time"); sys.exit(1)
