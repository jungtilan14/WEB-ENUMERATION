from __future__ import annotations
from dataclasses import dataclass, asdict
import ipaddress
import socket
import time
from datetime import datetime, timezone
from urllib.parse import urlparse

from web_enum.modules.dns_enum import dns_records, find_subdomains
from web_enum.modules.port_scan import scan_common_ports
from web_enum.modules.web_checks import (
    inspect_web, discover_paths, fingerprint_technologies, check_security_headers
)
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
        valid = all(
            label and len(label) <= 63 and label[0].isalnum() and label[-1].isalnum()
            and all(char.isalnum() or char == "-" for char in label)
            for label in labels
        )
        if len(host) > 253 or not valid:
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


def _emit(callback, event_type: str, message: str, **data):
    if callback:
        callback({
            "type": event_type,
            "message": message,
            "timestamp": datetime.now(timezone.utc).strftime("%H:%M:%S UTC"),
            **data,
        })


def run_scan(config: ScanConfig, event_callback=None) -> dict:
    host, base = normalize_target(config.target)
    parsed = urlparse(base)
    workers = max(1, min(int(config.max_workers), 12))
    timeout = max(1, min(int(config.timeout), 10))
    started = time.time()

    result = {
        "target": host,
        "base_url": base,
        "config": asdict(config),
        "started_at": datetime.now(timezone.utc).isoformat(),
        "resolved_ips": _resolve(host),
        "dns": {},
        "subdomains": [],
        "ports": [],
        "http": {},
        "paths": [],
        "technologies": [],
        "security_headers": {},
        "tls": {},
        "errors": [],
    }
    _emit(event_callback, "resolve", f"Target resolved to {len(result['resolved_ips'])} address(es).", count=len(result["resolved_ips"]))

    jobs = []
    if config.dns:
        jobs.append(("dns", "DNS record collection", lambda: dns_records(host, timeout)))
    if config.subdomains:
        def subdomain_progress(done, total, name):
            _emit(event_callback, "subdomain_progress", f"DNS label tested: {name} ({done}/{total})", done=done, total=total)
        jobs.append((
            "subdomains", "Subdomain discovery",
            lambda: find_subdomains(host, timeout, workers, config.subdomain_wordlist, progress_callback=subdomain_progress),
        ))
    if config.ports:
        def port_progress(done, total, port, found):
            _emit(event_callback, "port_progress", f"TCP port {port} checked ({done}/{total})",
                  done=done, total=total, port=port, open=bool(found))
        jobs.append((
            "ports", "Common TCP port checks",
            lambda: scan_common_ports(host, timeout, workers, progress_callback=port_progress),
        ))
    if config.http:
        jobs.append(("http", "HTTP / HTTPS inspection", lambda: inspect_web(base, timeout)))
    if config.paths:
        jobs.append(("paths", "Directory discovery", lambda: discover_paths(base, config.wordlist or [], timeout, min(workers, 4))))
    if config.tls and parsed.scheme == "https" and parsed.port in (None, 443):
        jobs.append(("tls", "TLS certificate inspection", lambda: inspect_tls(host, timeout)))
    elif config.tls:
        result["errors"].append("TLS certificate inspection requires an HTTPS target on standard port 443.")
        _emit(event_callback, "stage_skipped", "TLS certificate inspection skipped: target is not HTTPS on standard port 443.", stage="tls")

    for key, label, operation in jobs:
        _emit(event_callback, "stage_start", f"Started: {label}.", stage=key)
        try:
            result[key] = operation()
            count = len(result[key]) if isinstance(result[key], (list, dict)) else 1
            _emit(event_callback, "stage_complete", f"Completed: {label} ({count} result item(s)).", stage=key, count=count)
        except Exception as exc:
            result["errors"].append(f"{key}: {type(exc).__name__}: {exc}")
            _emit(event_callback, "stage_error", f"{label} failed: {type(exc).__name__}.", stage=key)

    if config.technologies:
        if result["http"].get("final_url"):
            result["technologies"] = fingerprint_technologies(result["http"])
            _emit(event_callback, "stage_complete", f"Technology indicators identified: {len(result['technologies'])}.", stage="technologies", count=len(result["technologies"]))
        else:
            _emit(event_callback, "stage_skipped", "Technology fingerprinting skipped: no HTTP response was available.", stage="technologies")
    if config.headers:
        if result["http"].get("headers"):
            result["security_headers"] = check_security_headers(result["http"]["headers"])
            present = len(result["security_headers"].get("present", {}))
            missing = len(result["security_headers"].get("missing", []))
            _emit(event_callback, "stage_complete", f"Security headers observed: {present}; not observed: {missing}.", stage="headers")
        else:
            _emit(event_callback, "stage_skipped", "Security-header check skipped: no HTTP response headers were available.", stage="headers")

    result["duration_seconds"] = round(time.time() - started, 2)
    result["completed_at"] = datetime.now(timezone.utc).isoformat()
    result["summary"] = {
        "resolved_ips": len(result["resolved_ips"]),
        "open_ports": len(result["ports"]),
        "subdomains": len(result["subdomains"]),
        "paths": len(result["paths"]),
        "security_headers_missing": len(result["security_headers"].get("missing", [])),
        "errors": len(result["errors"]),
    }
    _emit(event_callback, "scan_complete", f"Assessment completed in {result['duration_seconds']} seconds.", summary=result["summary"])
    return result
