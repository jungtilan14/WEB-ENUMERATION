from __future__ import annotations
from dataclasses import dataclass, asdict
import ipaddress
import socket
import time
from urllib.parse import urlparse
from web_enum.modules.dns_enum import dns_records, find_subdomains
from web_enum.modules.port_scan import scan_common_ports
from web_enum.modules.web_checks import inspect_web, discover_paths, fingerprint_technologies, check_security_headers
from web_enum.modules.tls_check import inspect_tls

@dataclass
class ScanConfig:
    target: str
    timeout: int = 4
    max_workers: int = 6
    dns: bool = True
    subdomains: bool = False
    ports: bool = True
    http: bool = True
    paths: bool = False
    technologies: bool = True
    headers: bool = True
    tls: bool = True
    wordlist: list[str] | None = None
    subdomain_wordlist: list[str] | None = None
    profile: str = "Standard"

def normalize_target(value: str) -> tuple[str, str]:
    raw = value.strip()
    if not raw or any(ch in raw for ch in "\r\n\t"):
        raise ValueError("Invalid target")
    parsed = urlparse(raw if "://" in raw else "https://" + raw)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError("Enter a valid domain, IP, or HTTP(S) URL")
    if parsed.username or parsed.password:
        raise ValueError("Credentials in target URLs are not allowed")
    host = parsed.hostname.rstrip(".").lower()
    try:
        ipaddress.ip_address(host)
    except ValueError:
        labels = host.split(".")
        if len(host) > 253 or not all(label and len(label) <= 63 and label[0].isalnum() and label[-1].isalnum() and all(char.isalnum() or char == "-" for char in label) for label in labels):
            raise ValueError("Invalid hostname")
    base = f"{parsed.scheme}://{host}"
    if parsed.port:
        base += f":{parsed.port}"
    return host, base

def _resolve(host: str) -> list[str]:
    try:
        return sorted({item[4][0] for item in socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)})
    except socket.gaierror:
        return []

def run_scan(config: ScanConfig) -> dict:
    host, base = normalize_target(config.target)
    parsed_target = urlparse(base)
    workers = max(1, min(int(config.max_workers), 12))
    timeout = max(1, min(int(config.timeout), 10))
    start = time.time()
    result = {
        "target": host, "base_url": base, "config": asdict(config),
        "resolved_ips": _resolve(host), "dns": {}, "subdomains": [], "ports": [],
        "http": {}, "paths": [], "technologies": [], "security_headers": {},
        "tls": {}, "errors": []
    }
    jobs = []
    if config.dns:
        jobs.append(("dns", lambda: dns_records(host, timeout)))
    if config.subdomains:
        jobs.append(("subdomains", lambda: find_subdomains(host, timeout, workers, config.subdomain_wordlist)))
    if config.ports:
        jobs.append(("ports", lambda: scan_common_ports(host, timeout, workers)))
    if config.http:
        jobs.append(("http", lambda: inspect_web(base, timeout)))
    if config.paths:
        jobs.append(("paths", lambda: discover_paths(base, config.wordlist or [], timeout, min(workers, 4))))
    if config.tls and parsed_target.scheme == "https" and parsed_target.port in (None, 443):
        jobs.append(("tls", lambda: inspect_tls(host, timeout)))
    elif config.tls:
        result["errors"].append("TLS certificate inspection requires an HTTPS target on standard port 443.")
    for key, operation in jobs:
        try:
            result[key] = operation()
        except Exception as exc:
            result["errors"].append(f"{key}: {type(exc).__name__}: {exc}")
    if config.technologies and result["http"].get("final_url"):
        result["technologies"] = fingerprint_technologies(result["http"])
    if config.headers and result["http"].get("headers"):
        result["security_headers"] = check_security_headers(result["http"]["headers"])
    result["duration_seconds"] = round(time.time() - start, 2)
    result["summary"] = {
        "resolved_ips": len(result["resolved_ips"]), "open_ports": len(result["ports"]),
        "subdomains": len(result["subdomains"]), "paths": len(result["paths"]),
        "security_headers_missing": len(result["security_headers"].get("missing", [])),
        "errors": len(result["errors"])
    }
    return result
