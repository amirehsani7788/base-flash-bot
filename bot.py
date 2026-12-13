import time
import json
import urllib.request
import socket
import ssl

def get_server_location():
    """تشخیص دقیق موقعیت جغرافیایی و دیتاسنتر سرور فعلی"""
    try:
        req = urllib.request.Request("http://ip-api.com/json/", headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=3.0) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            return f"{data.get('city', 'Unknown')}, {data.get('country', 'Unknown')} (ISP: {data.get('isp', 'Unknown')})"
    except Exception:
        return "Unknown Location"

def measure_raw_tcp_latency(host, port=443):
    """اندازه‌گیری زمان واقعی پینگ شبکه (حذف سربار HTTP و کلودفلر)"""
    t_start = time.perf_counter()
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(2.0)
    try:
        sock.connect((host, port))
        latency = (time.perf_counter() - t_start) * 1000.0
        sock.close()
        return latency
    except Exception:
        return 999.0

def main():
    print("==========================================================", flush=True)
    print("  KRONOS HARDWARE & NETWORK DIAGNOSTIC PROFILER           ", flush=True)
    print("==========================================================", flush=True)
    
    loc = get_server_location()
    print(f"[*] Physical Server Location: {loc}", flush=True)
    print("----------------------------------------------------------", flush=True)
    
    # تست اتصال مستقیم به هسته سرورهای مختلف
    targets = [
        ("Base Official Node", "mainnet.base.org"),
        ("Base PublicNode (US Core)", "base-rpc.publicnode.com"),
        ("Cloudflare DNS Edge", "1.1.1.1"),
        ("Google US Edge", "8.8.8.8")
    ]
    
    print("[*] Probing Raw TCP Socket Latency (Zero-Overhead):", flush=True)
    for name, host in targets:
        lat = measure_raw_tcp_latency(host)
        print(f"    -> {name:<26} : {lat:6.2f} ms", flush=True)
        
    print("----------------------------------------------------------", flush=True)
    print("[*] Starting continuous loop (TCP Wire-Speed)...\n", flush=True)
    
    for cycle in range(1, 31):
        raw_ping = measure_raw_tcp_latency("base-rpc.publicnode.com")
        print(f"[*] Loop #{cycle:03d} | Direct Physical Socket Ping: {raw_ping:5.2f} ms", flush=True)
        time.sleep(1.0)

if __name__ == "__main__":
    main()
