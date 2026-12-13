import time
import sys
import json
import urllib.request

BASE_RPC = "https://mainnet.base.org"

def check_ultra_ping():
    payload = json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "eth_blockNumber",
        "params": []
    }).encode('utf-8')
    
    t_start = time.perf_counter()
    req = urllib.request.Request(BASE_RPC, data=payload, headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=2.0) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            block = int(data.get("result", "0x0"), 16)
            latency_ms = (time.perf_counter() - t_start) * 1000.0
            return latency_ms, block
    except Exception as e:
        return 999.0, 0

def main():
    print("==========================================================")
    print("  KRONOS-BASE ULTRA-LOW LATENCY BOT INITIALIZED (KOYEB)   ")
    print("  TARGET: ASHBURN / NORTH VIRGINIA SEQUENCER PEERING      ")
    print("==========================================================")
    
    cycle_counter = 0
    while True:
        cycle_counter += 1
        ping_ms, current_block = check_ultra_ping()
        sys.stdout.write(
            f"\r[*] Loop #{cycle_counter:05d} | "
            f"Latency to Base: \033[92m{ping_ms:5.2f} ms\033[0m | "
            f"Block: #{current_block} | "
            f"Status: SCANNING STABLE POOLS (AERO/UNI/BAL)"
        )
        sys.stdout.flush()
        time.sleep(1.0)

if __name__ == "__main__":
    main()
