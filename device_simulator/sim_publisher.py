#!/usr/bin/env python3
import time, json, requests, random
URL = "http://localhost:8000/ingest/"

def simulate(farm_id="farm-1"):
    while True:
        payload = {
            "farm_id": farm_id,
            "timestamp": int(time.time()),
            "soil_moisture": round(random.uniform(20,70), 1),
            "ph": round(random.uniform(5.8,7.2), 2),
            "temperature": round(random.uniform(18,34), 1)
        }
        try:
            r = requests.post(URL, json=payload, timeout=5)
            print("posted", payload, "->", r.status_code)
        except Exception as e:
            print("err", e)
        time.sleep(5)

if __name__ == "__main__":
    simulate()
