import argparse
import socket
import requests
import dns.resolver
from datetime import datetime
from bs4 import BeautifulSoup


class NetworkReconTool:
    """A reconnaissance tool for network and web application scanning"""
    
    def __init__(self, host_target, ports_to_scan):
        self.host_target = host_target
        self.ports_to_scan = ports_to_scan
        self.discovered_ports = []

    def display_menu(self):
        """Display available scanning options to the user"""
        print("\n=== Reconnaissance Tool Menu ===")
        print("1. Port Scanning - Check which ports are accessible on the target host")
        print("2. Directory Busting - Discover hidden directories using a dictionary file")
        print("3. Subdomain Enumeration - Identify subdomains through DNS queries")
        print("4. Version Detection - Determine service versions running on open ports")

    def perform_port_scan(self):
        """Execute a TCP connect scan across the specified port range"""
        print(f"Initiating port scan against {self.host_target}...")
        scan_start = datetime.now()
        
        start_port, end_port = self.ports_to_scan
        for current_port in range(start_port, end_port + 1):
            try:
                tcp_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                tcp_socket.settimeout(0.5)
                connection_result = tcp_socket.connect_ex((self.host_target, current_port))
                
                if connection_result == 0:
                    self.discovered_ports.append(current_port)
                    print(f"Port {current_port} is open.")
                
                tcp_socket.close()
            except Exception as error:
                print(f"Error scanning port {current_port}: {error}")

        scan_end = datetime.now()
        print(f"Scan completed in {scan_end - scan_start}.")

    def enumerate_directories(self, dictionary_file):
        """Brute force directory discovery using a wordlist"""
        print(f"Beginning directory enumeration on {self.host_target}...")
        try:
            with open(dictionary_file, "r") as wordlist:
                dir_list = wordlist.read().splitlines()

            for directory_name in dir_list:
                target_url = f"http://{self.host_target}/{directory_name}"
                http_response = requests.get(target_url)
                
                if http_response.status_code == 200:
                    print(f"Found directory: {target_url}")
        except Exception as error:
            print(f"Error during directory enumeration: {error}")

    def discover_subdomains(self, dictionary_file):
        """Perform DNS-based subdomain discovery using a wordlist"""
        print(f"Starting subdomain discovery for {self.host_target}...")
        try:
            with open(dictionary_file, "r") as wordlist:
                subdomain_list = wordlist.read().splitlines()

            for subdomain_prefix in subdomain_list:
                candidate_domain = f"{subdomain_prefix}.{self.host_target}"
                try:
                    dns_records = dns.resolver.resolve(candidate_domain, "A")
                    for record in dns_records:
                        print(f"Found subdomain: {candidate_domain} -> {record}")
                except dns.resolver.NXDOMAIN:
                    continue
        except Exception as error:
            print(f"Error during subdomain discovery: {error}")

    def identify_service_versions(self):
        """Attempt to fingerprint service versions on discovered open ports"""
        print(f"Initiating version detection on {self.host_target}...")
        
        for open_port in self.discovered_ports:
            try:
                service_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                service_socket.settimeout(1)
                service_socket.connect((self.host_target, open_port))
                
                # Send HTTP request to probe the service
                service_socket.send(b"GET / HTTP/1.1\r\nHost: example.com\r\n\r\n")
                banner_response = service_socket.recv(1024).decode("utf-8", errors="ignore")
                
                if "Server:" in banner_response:
                    version_info = banner_response.split("Server:")[1].split("\r\n")[0].strip()
                    print(f"Port {open_port} service version: {version_info}")
                
                service_socket.close()
            except Exception as error:
                print(f"Error detecting version on port {open_port}: {error}")


if __name__ == "__main__":
    # Initialize with placeholder values
    recon_tool = NetworkReconTool("", (0, 0))
    recon_tool.display_menu()
    
    user_selection = input("Enter the number of the option you want to perform: ")
    
    if user_selection in ["1", "2", "3", "4"]:
        target_host = input("Enter the target IP or domain to scan: ").strip()
        
        if not target_host:
            print("Target cannot be empty. Please provide a valid IP or domain.")
            exit(1)

        if user_selection == "1":
            port_input = input("Enter port range (e.g., 1-1024): ").strip()
            port_start, port_end = map(int, port_input.split('-'))
            recon_tool = NetworkReconTool(target_host, (port_start, port_end))
            recon_tool.perform_port_scan()
            
        elif user_selection == "2":
            wordlist_path = input("Enter path to directory wordlist: ").strip()
            recon_tool = NetworkReconTool(target_host, (0, 0))
            recon_tool.enumerate_directories(wordlist_path)
            
        elif user_selection == "3":
            wordlist_path = input("Enter path to subdomain wordlist: ").strip()
            recon_tool = NetworkReconTool(target_host, (0, 0))
            recon_tool.discover_subdomains(wordlist_path)
            
        elif user_selection == "4":
            port_input = input("Enter port range for version detection (e.g., 1-1024): ").strip()
            port_start, port_end = map(int, port_input.split('-'))
            recon_tool = NetworkReconTool(target_host, (port_start, port_end))
            recon_tool.perform_port_scan()
            recon_tool.identify_service_versions()
    else:
        print("Invalid choice. Please select a valid option.")