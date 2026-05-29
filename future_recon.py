import nmap
import sys
import json
from datetime import datetime
from tabulate import tabulate

def jalanin_recon(target_ip):
    nm = nmap.PortScanner()
    print(f"[*] Memulai scanning pada target: {target_ip}")
    print("[*] Melakukan pemetaan host dan port (AI-Ready Automation)...")
    
    # -F berarti Fast Scan (port populer), -sV untuk mendeteksi versi aplikasi/service
    nm.scan(hosts=target_ip, arguments='-F -sV') 
    
    semua_hasil = []
    
    for host in nm.all_hosts():
        host_status = nm[host].state()
        hostname = nm[host].hostname() if nm[host].hostname() else "Unknown"
        
        for proto in nm[host].all_protocols():
            lport = nm[host][proto].keys()
            for port in lport:
                service_info = nm[host][proto][port]
                service_name = service_info.get('name', 'unknown')
                service_version = service_info.get('version', 'unknown')
                
                # Logika Rekomendasi Otomatis
                rekomendasi = "Aman / Monitor berkala"
                if port == 22:
                    rekomendasi = "Kritis! Amankan SSH, matikan password login, gunakan Key-based Auth."
                elif port in [80, 8080]:
                    rekomendasi = "Peringatan! Web Server terbuka. Lakukan dirsearch untuk cek kebocoran folder."
                elif port == 443:
                    rekomendasi = "Optimal. Pastikan konfigurasi SSL/TLS menggunakan cipher yang kuat."
                elif port == 21:
                    rekomendasi = "Kritis! FTP terdeteksi. Gunakan SFTP/FTPS untuk enkripsi transfer file."
                
                semua_hasil.append({
                    "IP Address": host,
                    "Hostname": hostname,
                    "Status": host_status,
                    "Port": f"{port}/{proto}",
                    "Service": service_name,
                    "Version": service_version,
                    "Rekomendasi": rekomendasi
                })
                
    return semua_hasil

def simpan_dan_tampilkan(data_scan, target_input):
    if not data_scan:
        print("\n[-] Tidak ada host aktif atau port terbuka yang ditemukan.")
        return
        
    # Tampilkan di Terminal pakai Tabulate (Format Tabel)
    print("\n" + "="*80)
    print(f" LOG HASIL AUDIT JARINGAN - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*80)
    
    # Ambil isi dictionary untuk dijadikan baris tabel
    headers = data_scan[0].keys()
    rows = [x.values() for x in data_scan]
    print(tabulate(rows, headers=headers, tablefmt="grid"))
    
    # Auto-save ke JSON file untuk kebutuhan dokumentasi siber
    filename = f"scan_result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, 'w') as f:
        json.dump(data_scan, f, indent=4)
    print(f"\n[+] Laporan audit berhasil disimpan ke file: {filename}")

if __name__ == "__main__":
    # Validasi input argumen CLI
    if len(sys.argv) < 2:
        print("\n[!] Error: Target IP belum dimasukkan.")
        print("Cara Pakai: sudo python3 future_recon.py <TARGET_IP_ATAU_SUBNET>")
        print("Contoh 1  : sudo python3 future_recon.py 127.0.0.1")
        print("Contoh 2  : sudo python3 future_recon.py 192.168.1.0/24\n")
        sys.exit(1)
        
    target = sys.argv[1]
    hasil = jalanin_recon(target)
    simpan_dan_tampilkan(hasil, target)
