import socket
import json
import time
import random

def run():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    curr, total, seq = 0, 280, 0

    # ✅ Mostly healthy
    loss_rate = random.choice([0.0, 0.01, 0.03])
    print(f"TRUCK-2 Loss Rate: {loss_rate * 100}%")

    while curr < total:
        curr += random.uniform(8, 12)
        if curr > total:
            curr = total

        payload = {
            "name": "TRUCK-2",
            "route": "Delhi to Jaipur",
            "dist": round(curr, 1),
            "total": total,
            "speed": round(random.uniform(60, 65), 1),
            "load": round(random.uniform(9, 11), 1),
            "seq": seq
        }

        if random.random() > loss_rate:
            sock.sendto(json.dumps(payload).encode(), ("127.0.0.1", 5005))

        seq += 1
        time.sleep(1)

    sock.sendto(json.dumps({"status": "ARRIVED", "name": "TRUCK-2"}).encode(), ("127.0.0.1", 5005))

if __name__ == "__main__":
    run()