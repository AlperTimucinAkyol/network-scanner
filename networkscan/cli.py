import argparse
import json
from .scanner import scan_network

def main():
    parser = argparse.ArgumentParser(
        prog="network-scanner",
        description="Gerçek zamanlı ağ haritası ve cihaz keşfi aracı"
    )
    parser.add_argument(
        "--network",
        default="192.168.1.0/24",
        help="Tarama yapılacak ağ aralığı (örn: 192.168.1.0/24), kullanım: --network ip/maske"
    )
    parser.add_argument(
        "--output",
        help="JSON raporunu bu dosyaya kaydet et (varsayılan: network_map.json), Kullanım: --output results.json"
    )

    args = parser.parse_args()
    results = scan_network(args.network)

    for host in results:
        ports = ", ".join(map(str, host["open_ports"])) if host["open_ports"] else "none"
        print(f"{host['ip']} | {host['mac']} | {host['vendor']} | Ports: {ports}")

    output_file = args.output or "network_map.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\n[✓] Rapor '{output_file}' dosyasına kaydedildi.")