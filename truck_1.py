import socket
import json
import time
import random

def run():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    curr, total, seq = 0, 980, 0

    # ✅ Dynamic loss rate each run
    loss_rate = random.choice([0.0, 0.05, 0.1, 0.2])
    print(f"TRUCK-1 Loss Rate: {loss_rate * 100}%")

    while curr < total:
        curr += random.uniform(10, 20)
        if curr > total:
            curr = total

        payload = {
            "name": "TRUCK-1",
            "route": "Bengaluru to Mumbai",
            "dist": round(curr, 1),
            "total": total,
            "speed": round(random.uniform(70, 85), 1),
            "load": round(random.uniform(17, 20), 1),
            "seq": seq
        }

        if random.random() > loss_rate:
            sock.sendto(json.dumps(payload).encode(), ("127.0.0.1", 5005))

        seq += 1
        time.sleep(1)

    sock.sendto(json.dumps({"status": "ARRIVED", "name": "TRUCK-1"}).encode(), ("127.0.0.1", 5005))

if __name__ == "__main__":
    run()