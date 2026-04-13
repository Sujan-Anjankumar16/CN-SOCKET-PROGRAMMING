import socket
import json
import time
import random

def run():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    curr, total, seq = 0, 630, 0

    # ✅ Moderate variation
    loss_rate = random.choice([0.05, 0.08, 0.12])
    print(f"TRUCK-3 Loss Rate: {loss_rate * 100}%")

    while curr < total:
        curr += random.uniform(15, 25)
        if curr > total:
            curr = total

        payload = {
            "name": "TRUCK-3",
            "route": "Chennai to Hyderabad",
            "dist": round(curr, 1),
            "total": total,
            "speed": round(random.uniform(75, 95), 1),
            "load": round(random.uniform(20, 25), 1),
            "seq": seq
        }

        if random.random() > loss_rate:
            sock.sendto(json.dumps(payload).encode(), ("127.0.0.1", 5005))

        seq += 1
        time.sleep(1)

    sock.sendto(json.dumps({"status": "ARRIVED", "name": "TRUCK-3"}).encode(), ("127.0.0.1", 5005))

if __name__ == "__main__":
    run()