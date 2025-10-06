import nmap,requests,json,sys,os

#response = requests.get(f"https://api.macvendors.com/{cleaned_mac}", timeout=2)


GET_IPV4 = requests.get('https://api.ipify.org').text
print(f"Your public IP address is: {GET_IPV4}")
GET_IPV4_INFO = requests.get(f"https://ipinfo.io/{GET_IPV4}/json").json()
print(f"Your IP info: {GET_IPV4_INFO}")
   
GETPWD = os.getcwd()
OUI_PATH = os.path.join(GETPWD, 'data', 'oui.txt')

def load_oui_dict():
    oui = OUI_PATH
    oui_dict = {}
    if not os.path.exists(oui):
        print(f"[!] OUI dosyası bulunamadı: {oui} curl -s https://standards-oui.ieee.org/oui/oui.txt -o data/oui.txt yada curl -s https://standards-oui.ieee.org/oui/oui.txt > data/oui.txt")
        return oui_dict
    
    with open(oui, 'r',errors= "ignore") as f:
        for line in f:
            if '(hex)' in line:
                parts = line.strip().split()
                mac_prefix = parts[0].replace("-","").upper()
                vendor = " ".join(parts[2:]) 
                oui_dict[mac_prefix] = vendor
        return oui_dict
    
OUI_DICT = load_oui_dict()

def get_vendor(mac):
    if not mac or mac == 'N/A':
        return "Unknown"    
    
    cleaned_mac = mac.replace(":", "").replace("-", "").upper()[:6]
    return OUI_DICT.get(cleaned_mac, "Unknown")
    
def scan_network(network="192.168.1.0/24"):
    nm_ping = nmap.PortScanner()
    print(f"[*] Canlı cihazlar taranıyor: {network}")
    
    nm_ping.scan(hosts=network, arguments='-sn')
    live_hosts = []
    
    for host in nm_ping.all_hosts():
        if nm_ping[host].state() == 'up':
            mac = nm_ping[host]['addresses'].get('mac', 'N/A')
            vendor = get_vendor(mac)
            live_hosts.append({"ip": host, "mac": mac, "vendor": vendor})
            print(f"[+] Canlı: {host} | MAC: {mac} | Üretici: {vendor}")
    
    if not live_hosts:
        print("[-] Canlı cihaz bulunamadı.")
        return []
    
    results = []
    for host_info in live_hosts:
        host = host_info["ip"]
        print(f"[*] Port taraması yapılıyor: {host}")
        
        nm_port = nmap.PortScanner()
        try:
            nm_port.scan(hosts=host, arguments='-sT -p 22,80,443,8080 --open -T4')
            open_ports = []
            if host in nm_port.all_hosts() and 'tcp' in nm_port[host]:
                open_ports = [port for port in nm_port[host]['tcp'] if nm_port[host]['tcp'][port]['state'] == 'open']
            
            results.append({
                "ip": host,
                "mac": host_info["mac"],
                "vendor": host_info["vendor"],
                "open_ports": open_ports
            })
        except Exception as e:
            print(f"[-] {host} taraması başarısız: {e}")
            results.append({
                "ip": host,
                "mac": host_info["mac"],
                "vendor": host_info["vendor"],
                "open_ports": []
            })
    
    return results

if __name__ == "__main__":
    network = sys.argv[1] if len(sys.argv) > 1 else "192.168.1.0/24"
        
    results = scan_network(network)
    
    with open("network_scan_results.json", "w") as f:
        json.dump(results, f, indent=4)
        
    print(f"\n[✓] Tarama tamamlandı. {len(results)} cihaz bulundu.")
    print("[✓] Sonuçlar 'network_map.json' dosyasına kaydedildi.")