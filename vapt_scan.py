# vapt_scan.py
# Author: Yuvraj | For educational use on authorized systems only

import nmap
import requests

def port_scan(target_ip):
    print(f"[+] Scanning ports on {target_ip}...\n")
    scanner = nmap.PortScanner()
    scanner.scan(hosts=target_ip, arguments="-Pn -T4")

    for host in scanner.all_hosts():
        print(f"Host: {host} ({scanner[host].hostname()})")
        for proto in scanner[host].all_protocols():
            print(f"Protocol: {proto}")
            ports = scanner[host][proto].keys()
            for port in sorted(ports):
                state = scanner[host][proto][port]['state']
                print(f"  Port: {port} | State: {state}")
        print("-" * 40)

def check_sql_injection(url):
    print(f"[+] Checking for SQL injection at {url}...\n")
    payload = "' OR '1'='1"
    try:
        response = requests.get(url, params={'id': payload}, timeout=25)
        if ("SQL syntax" in response.text or "Welcome" in response.text):
            print("[!] Potential SQL injection vulnerability detected!")
        else:
            print("[✓] No obvious SQL injection vulnerability found.")
    except requests.RequestException as e:
        print(f"[×] Connection error: {e}")

if __name__ == "__main__":
    # Customize these with your actual DVWA or Juice Shop setup
    target_ip = "192.168.1.100"
    test_url = "http://192.168.1.100/vulnerable_page.php"

    port_scan(target_ip)
    check_sql_injection(test_url)
