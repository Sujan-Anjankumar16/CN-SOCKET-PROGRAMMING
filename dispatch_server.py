import asyncio
import json
import statistics

class DispatchServer:
    def __init__(self):
        self.trip_history = {}

    def connection_made(self, transport):
        self.transport = transport
        print("🚀 DISPATCH SERVER ONLINE: MONITORING IN PROGRESS...\n")

    def datagram_received(self, data, addr):
        try:
            msg = json.loads(data.decode())
            name = msg.get("name")

            if msg.get("status") == "ARRIVED":
                self.run_evaluation(name)
                if name in self.trip_history:
                    del self.trip_history[name]
                return

            if name not in self.trip_history:
                print(f"\n🟢 NEW JOURNEY: {msg['route']}")
                self.trip_history[name] = {
                    "route": msg["route"],
                    "speeds": [],
                    "loads": [],
                    "received_seqs": [],
                    "total_dist": msg["total"]
                }

            t = self.trip_history[name]
            t["speeds"].append(msg["speed"])
            t["loads"].append(msg["load"])
            t["received_seqs"].append(msg["seq"])

            print(f"📡 [RECV] {name} | Dist: {msg['dist']}/{msg['total']}km | Speed: {msg['speed']}km/h | Seq: {msg['seq']}")

        except Exception:
            pass

    def run_evaluation(self, name):
        data = self.trip_history[name]
        seqs = sorted(data["received_seqs"])

        expected_count = seqs[-1] - seqs[0] + 1
        actual_count = len(seqs)
        lost_count = expected_count - actual_count
        loss_rate = (lost_count / expected_count) * 100 if expected_count > 0 else 0

        avg_speed = statistics.mean(data["speeds"])
        avg_load = statistics.mean(data["loads"])

        # ✅ Improved Status Logic
        if loss_rate == 0:
            eval_status = "HEALTHY (Perfect - No Loss)"
        elif loss_rate < 5:
            eval_status = "HEALTHY (Optimal)"
        elif loss_rate < 12:
            eval_status = "WARNING (Minor Loss)"
        else:
            eval_status = "CONGESTED (High Loss)"

        print(f"\n✅ {name} REACHED DESTINATION.")
        print("\n" + "=" * 60)
        print(f"📊 PROJECT EXPECTATIONS REPORT: {name}")
        print("=" * 60)
        print(f"1. Telemetry Monitoring    | {data['route']}")
        print(f"2. Total Distance Covered  | {data['total_dist']} km")
        print(f"3. High-Rate Ingestion     | {actual_count} Packets Successfully Received")
        print(f"4. Sequence Tracking       | Range: {seqs[0]} to {seqs[-1]}")
        print(f"5. Packet Loss Statistics  | {lost_count} Packets Dropped ({loss_rate:.2f}%)")
        print(f"6. Aggregated Avg Speed    | {avg_speed:.2f} km/h")
        print(f"7. Aggregated Avg Load     | {avg_load:.2f} Tons")
        print(f"8. Performance Evaluation  | {eval_status}")
        print("=" * 60 + "\n")

async def main():
    loop = asyncio.get_running_loop()
    await loop.create_datagram_endpoint(
        lambda: DispatchServer(),
        local_addr=('0.0.0.0', 5005)
    )
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())