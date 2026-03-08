import tkinter as tk
from tkinter import messagebox, filedialog, scrolledtext
import socket
import requests
import dns.resolver
import threading
from datetime import datetime

class WebEnumerationGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Web Enumeration Tool")
        
        # Color theme
        self.colors = {
            'bg': '#1a1a2e',
            'secondary_bg': '#16213e',
            'accent': '#0f3460',
            'primary': '#00ff41',
            'text': '#e4e4e4',
            'button': '#533483',
            'button_hover': '#6c44a0',
            'error': '#ff4757',
            'success': '#00ff41'
        }
        
        self.root.configure(bg=self.colors['bg'])
        self.root.geometry("800x600")
        self.is_scanning = False
        self.found_count = 0
        self.create_widgets()

    def create_widgets(self):
        # Title
        title_frame = tk.Frame(self.root, bg=self.colors['secondary_bg'], pady=12)
        title_frame.pack(fill=tk.X)
        tk.Label(title_frame, text="⚡ WEB ENUMERATION TOOL ⚡", 
                bg=self.colors['secondary_bg'], fg=self.colors['primary'],
                font=("Consolas", 14, "bold")).pack()
        
        # Main container
        main = tk.Frame(self.root, bg=self.colors['bg'])
        main.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        # Left panel - Controls
        left = tk.Frame(main, bg=self.colors['bg'], width=250)
        left.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        # Target input
        tk.Label(left, text="Target:", bg=self.colors['bg'], 
                fg=self.colors['text'], font=("Consolas", 9)).pack(anchor=tk.W)
        self.target_entry = tk.Entry(left, font=("Consolas", 10),
                                     bg=self.colors['accent'], fg=self.colors['text'],
                                     insertbackground=self.colors['primary'])
        self.target_entry.pack(fill=tk.X, pady=5, ipady=4)
        
        # Port range
        port_frame = tk.Frame(left, bg=self.colors['bg'])
        port_frame.pack(fill=tk.X, pady=10)
        tk.Label(port_frame, text="Ports:", bg=self.colors['bg'], 
                fg=self.colors['text'], font=("Consolas", 9)).pack(anchor=tk.W)
        
        ports = tk.Frame(port_frame, bg=self.colors['bg'])
        ports.pack(fill=tk.X, pady=5)
        self.port_start = tk.Entry(ports, width=6, font=("Consolas", 9),
                                   bg=self.colors['accent'], fg=self.colors['text'])
        self.port_start.insert(0, "1")
        self.port_start.pack(side=tk.LEFT)
        tk.Label(ports, text="-", bg=self.colors['bg'], fg=self.colors['text']).pack(side=tk.LEFT, padx=5)
        self.port_end = tk.Entry(ports, width=6, font=("Consolas", 9),
                                bg=self.colors['accent'], fg=self.colors['text'])
        self.port_end.insert(0, "1024")
        self.port_end.pack(side=tk.LEFT)
        
        # Buttons
        tk.Label(left, text="Actions:", bg=self.colors['bg'], 
                fg=self.colors['text'], font=("Consolas", 9, "bold")).pack(anchor=tk.W, pady=(15, 5))
        
        buttons = [
            ("🔍 Port Scan", self.scan_ports),
            ("📁 Dir Bust", self.directory_busting),
            ("🌐 Subdomain", self.subdomain_enumeration),
            ("🔧 Version", self.version_detection)
        ]
        
        for text, cmd in buttons:
            btn = tk.Button(left, text=text, command=lambda c=cmd: self.run_thread(c),
                          font=("Consolas", 9), bg=self.colors['button'], fg=self.colors['text'],
                          bd=0, padx=10, pady=6, cursor="hand2")
            btn.pack(fill=tk.X, pady=3)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=self.colors['button_hover']))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=self.colors['button']))
        
        # Right panel - Results
        right = tk.Frame(main, bg=self.colors['bg'])
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        header = tk.Frame(right, bg=self.colors['bg'])
        header.pack(fill=tk.X, pady=(0, 5))
        tk.Label(header, text="Results:", bg=self.colors['bg'], fg=self.colors['text'],
                font=("Consolas", 10, "bold")).pack(side=tk.LEFT)
        tk.Button(header, text="Clear", command=self.clear_results, font=("Consolas", 8),
                 bg=self.colors['button'], fg=self.colors['text'], bd=0, padx=8, pady=2).pack(side=tk.RIGHT)
        
        self.scan_result = scrolledtext.ScrolledText(right, bg=self.colors['secondary_bg'],
                                                     fg=self.colors['primary'], font=("Consolas", 9),
                                                     insertbackground=self.colors['primary'], bd=0, wrap=tk.WORD)
        self.scan_result.pack(fill=tk.BOTH, expand=True)
        self.scan_result.tag_config("success", foreground=self.colors['success'])
        self.scan_result.tag_config("error", foreground=self.colors['error'])
        
        # Status bar
        status = tk.Frame(self.root, bg=self.colors['secondary_bg'])
        status.pack(side=tk.BOTTOM, fill=tk.X)
        self.status_bar = tk.Label(status, text="Ready", bg=self.colors['secondary_bg'],
                                   fg=self.colors['text'], font=("Consolas", 9), anchor=tk.W, padx=10, pady=4)
        self.status_bar.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.stats_label = tk.Label(status, text="Found: 0", bg=self.colors['secondary_bg'],
                                    fg=self.colors['text'], font=("Consolas", 9), padx=10)
        self.stats_label.pack(side=tk.RIGHT)

    def log(self, msg, tag="info"):
        time = datetime.now().strftime("%H:%M:%S")
        self.scan_result.insert(tk.END, f"[{time}] {msg}\n", tag)
        self.scan_result.see(tk.END)

    def clear_results(self):
        self.scan_result.delete(1.0, tk.END)
        self.found_count = 0
        self.stats_label.config(text="Found: 0")

    def run_thread(self, func):
        if self.is_scanning:
            messagebox.showwarning("Busy", "A scan is already running!")
            return
        self.is_scanning = True
        threading.Thread(target=lambda: self.run_scan(func), daemon=True).start()

    def run_scan(self, func):
        try:
            func()
        finally:
            self.is_scanning = False

    def scan_ports(self):
        target = self.target_entry.get().strip()
        if not target:
            messagebox.showerror("Error", "Enter a target.")
            return
        
        try:
            start, end = int(self.port_start.get()), int(self.port_end.get())
        except:
            messagebox.showerror("Error", "Invalid port range.")
            return
        
        self.clear_results()
        self.log(f"Scanning {target} ports {start}-{end}")
        self.status_bar.config(text="Scanning...")
        
        for port in range(start, end + 1):
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.settimeout(0.5)
                    if s.connect_ex((target, port)) == 0:
                        self.log(f"Port {port} OPEN", "success")
                        self.found_count += 1
                        self.stats_label.config(text=f"Found: {self.found_count}")
            except:
                pass
        
        self.log(f"Scan complete. {self.found_count} open ports.", "success")
        self.status_bar.config(text="Complete")

    def directory_busting(self):
        target = self.target_entry.get().strip()
        if not target:
            messagebox.showerror("Error", "Enter a target.")
            return
        
        wordlist = filedialog.askopenfilename(title="Select Wordlist")
        if not wordlist:
            return
        
        self.clear_results()
        self.log(f"Directory busting {target}")
        self.status_bar.config(text="Busting directories...")
        
        try:
            with open(wordlist, "r") as f:
                for directory in f.read().splitlines():
                    url = f"http://{target}/{directory}"
                    try:
                        r = requests.get(url, timeout=2)
                        if r.status_code == 200:
                            self.log(f"[200] {url}", "success")
                            self.found_count += 1
                            self.stats_label.config(text=f"Found: {self.found_count}")
                    except:
                        pass
            self.log(f"Complete. Found {self.found_count} directories.", "success")
            self.status_bar.config(text="Complete")
        except Exception as e:
            self.log(f"Error: {e}", "error")

    def subdomain_enumeration(self):
        target = self.target_entry.get().strip()
        if not target:
            messagebox.showerror("Error", "Enter a target.")
            return
        
        wordlist = filedialog.askopenfilename(title="Select Wordlist")
        if not wordlist:
            return
        
        self.clear_results()
        self.log(f"Enumerating subdomains for {target}")
        self.status_bar.config(text="Enumerating...")
        
        try:
            with open(wordlist, "r") as f:
                for sub in f.read().splitlines():
                    domain = f"{sub}.{target}"
                    try:
                        dns.resolver.resolve(domain, "A")
                        self.log(f"{domain}", "success")
                        self.found_count += 1
                        self.stats_label.config(text=f"Found: {self.found_count}")
                    except:
                        pass
            self.log(f"Complete. Found {self.found_count} subdomains.", "success")
            self.status_bar.config(text="Complete")
        except Exception as e:
            self.log(f"Error: {e}", "error")

    def version_detection(self):
        target = self.target_entry.get().strip()
        if not target:
            messagebox.showerror("Error", "Enter a target.")
            return
        
        try:
            start, end = int(self.port_start.get()), int(self.port_end.get())
        except:
            messagebox.showerror("Error", "Invalid port range.")
            return
        
        self.clear_results()
        self.log(f"Detecting versions on {target}")
        self.status_bar.config(text="Detecting...")
        
        for port in range(start, end + 1):
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.settimeout(1)
                    s.connect((target, port))
                    s.send(b"GET / HTTP/1.1\r\nHost: example.com\r\n\r\n")
                    response = s.recv(1024).decode("utf-8", errors="ignore")
                    if "Server:" in response:
                        server = response.split("Server:")[1].split("\r\n")[0].strip()
                        self.log(f"Port {port}: {server}", "success")
                        self.found_count += 1
                        self.stats_label.config(text=f"Found: {self.found_count}")
            except:
                pass
        
        self.log(f"Complete. Detected {self.found_count} services.", "success")
        self.status_bar.config(text="Complete")


if __name__ == "__main__":
    root = tk.Tk()
    app = WebEnumerationGUI(root)
    root.mainloop()