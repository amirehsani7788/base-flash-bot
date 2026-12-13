import time
import requests
import sys

# لیست بهترین و سریع‌ترین RPCهای عمومی شبکه بیس در دیتاسنترهای آمریکا
RPC_ENDPOINTS = [
    "https://base-rpc.publicnode.com",
    "https://base.llamarpc.com",
    "https://1rpc.io/base",
    "https://mainnet.base.org"
]

HEADERS = {
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

PAYLOAD = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "eth_blockNumber",
    "params": []
}

def test_endpoints():
    session = requests.Session()
    print("==========================================================", flush=True)
    print("  KRONOS-BASE ULTRA-LOW LATENCY SCANNER (OPTIMIZED)       ", flush=True)
    print("  TARGETING HIGH-SPEED BASE RPC NODES IN US-EAST          ", flush=True)
    print("==========================================================", flush=True)
    
    # پیدا کردن سریع‌ترین RPC که بلافاصله پاسخ می‌دهد
    active_rpc = None
    for rpc in RPC_ENDPOINTS:
        try:
            t0 = time.perf_counter()
            resp = session.post(rpc, json=PAYLOAD, headers=HEADERS, timeout=2.5)
            lat = (time.perf_counter() - t0) * 1000.0
            if resp.status_code == 200:
                print(f"[+] Connected to: {rpc} | Initial Latency: {lat:.2f} ms", flush=True)
                active_rpc = rpc
                break
        except Exception as err:
            print(f"[-] Node {rpc} skipped ({err})", flush=True)

    if not active_rpc:
        print("[!] Warning: All standard nodes challenged. Falling back to publicnode...", flush=True)
        active_rpc = "https://base-rpc.publicnode.com"

    print(f"\n[*] ACTIVE HIGH-FREQUENCY ROUTE: {active_rpc}\n", flush=True)

    # اجرای حلقه اسکن زنده
    for cycle in range(1, 61):
        t_start = time.perf_counter()
        try:
            res = session.post(active_rpc, json=PAYLOAD, headers=HEADERS, timeout=2.0)
            elapsed = (time.perf_counter() - t_start) * 1000.0
            
            if res.status_code == 200:
                block_hex = res.json().get("result", "0x0")
                block_num = int(block_hex, 16)
                print(
                    f"[*] Loop #{cycle:03d} | "
                    f"Latency: {elapsed:5.2f} ms | "
                    f"Base Block: #{block_num} | "
                    f"Status: OK (FIFO READY)", 
                    flush=True
                )
            else:
                print(f"[!] HTTP Error {res.status_code} in loop {cycle}", flush=True)
        except Exception as e:
            print(f"[!] Request error in loop {cycle}: {e}", flush=True)
            
        time.sleep(1.0)

if __name__ == "__main__":
    test_endpoints()
