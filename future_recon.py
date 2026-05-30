#!/usr/bin/env python3
import sys
import os
import json
import nmap
from datetime import datetime

def check_sudo():
    if os.geteuid() != 0:
        print("[!] ERROR: Alat ini wajib dijalankan dengan 'sudo' agar fitur scanning Nmap berfungsi penuh!")
        sys.exit(1)

def run_recon(target):
    check_sudo()
    print("=" * 60)
    print(f"       FUTURE RECON v2.5 - UPGRADED ENGINE")
    print(f"       Waktu Scan: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    print(f"[*] Memulai pengintaian pada target: {target}...\n")

    # Inisialisasi Nmap Port Scanner
    nm = nmap.PortScanner()
    
    try:
        # Argumen -O untuk OS Detection, -sV untuk Service Version
        nm.scan(target, arguments='-O -sV -F')
    except Exception as e:
        print(f"[!] Gagal melakukan scanning: {e}")
        sys.exit(1)

    scan_results = {}

    for host in nm.all_hosts():
        state = nm[host].state()
        print(f"[+] Target [{host}] terdeteksi: {state.upper()}")
        
        # FITUR UPGRADE 1: Cek Estimasi OS Target
        os_name = "Tidak Diketahui / Dilindungi Firewall"
        if 'osmatch' in nm[host] and len(nm[host]['osmatch']) > 0:
            os_name = nm[host]['osmatch'][0]['name']
        print(f"[*] Perkiraan Sistem Operasi (OS): {os_name}")
        
        scan_results[host] = {
            "status": state,
            "os_detection": os_name,
            "ports": []
        }

        # Scanning Port
        for proto in nm[host].all_protocols():
            lport = nm[host][proto].keys()
            for port in sorted(lport):
                port_data = nm[host][proto][port]
                port_state = port_data['state']
                service = port_data['name']
                version = port_data['version']
                product = port_data['product']
                
                print(f"    -> Port {port}/{proto}: {port_state.upper()} | Layanan: {service} ({product} {version})")
                
                # FITUR UPGRADE 2: Rekomendasi Keamanan Otomatis Berdasarkan Port
                advisory = "Aman / Port Standar"
                if port == 21:
                    advisory = "BAHAYA: FTP sangat rawan sniffing! Disarankan ganti ke SFTP jika memungkinkan."
                elif port == 22 and "OpenSSH" not in product:
                    advisory = "PERINGATAN: Pastikan SSH menggunakan versi terbaru untuk menghindari exploit."
                elif port == 23:
                    advisory = "KRITIS: Telnet mengirim data tanpa enkripsi! Sangat disarankan untuk ditutup."
                elif port == 80:
                    advisory = "INFO: Port HTTP biasa terbuka. Jika ini server publik, migrasikan ke HTTPS (Port 443)."

                if advisory != "Aman / Port Standar":
                    print(f"       [!] Rekomendasi: {advisory}")

                scan_results[host]["ports"].append({
                    "port": port,
                    "protocol": proto,
                    "state": port_state,
                    "service": service,
                    "version": f"{product} {version}",
                    "security_advisory": advisory
                })

    # Menyimpan laporan otomatis dalam bentuk JSON yang rapi
    if scan_results:
        filename = f"report_{target.replace('/', '_')}.json"
        with open(filename, 'w') as f:
            json.dump(scan_results, f, indent=4)
        print("\n" + "=" * 60)
        print(f"[✔] SUKSES! Laporan pengintaian disimpan di: {filename}")
        print("=" * 60)
    else:
        print("\n[!] Scan selesai, tidak ada host aktif yang ditemukan.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("[-] Cara Penggunaan salah!")
        print("[-] Contoh yang benar: sudo python3 future_recon.py 192.168.1.1")
        sys.exit(1)
    
    target_input = sys.argv[1]
    run_recon(target_input)
