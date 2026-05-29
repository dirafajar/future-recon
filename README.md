# Future Recon v2.0
An automated network reconnaissance and vulnerability assessment tool built with Python and Nmap.

## Features
* **Host & Port Discovery:** Fast mapping of active devices in a network.
* **Service Version Detection:** Inspects open ports to find the exact service versions running.
* **Automated Security Advisory:** Generates basic recommendations based on identified open ports.
* **Auto-Reporting:** Saves assessment outputs into structured JSON logs automatically.

## How to Run
```bash
sudo python3 future_recon.py <TARGET_IP_OR_SUBNET>
