import dns.resolver

RECORD_TYPES = ("A", "AAAA", "MX", "NS", "TXT")
DEFAULT_SUBDOMAINS = ["www", "mail", "api", "dev", "staging", "test", "blog", "shop", "portal", "vpn", "cdn", "app"]

def dns_records(host: str, timeout: int = 4) -> dict:
    resolver = dns.resolver.Resolver()
    resolver.timeout = timeout
    resolver.lifetime = timeout
    results = {}
    for kind in RECORD_TYPES:
        try:
            answer = resolver.resolve(host, kind, raise_on_no_answer=False)
            results[kind] = [record.to_text() for record in answer] if answer.rrset else []
        except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
            results[kind] = []
        except Exception as exc:
            results[kind] = []
            results.setdefault("warnings", []).append(f"{kind}: {type(exc).__name__}")
    return results

def find_subdomains(root: str, timeout: int = 4, workers: int = 6, wordlist: list[str] | None = None) -> list[dict]:
    resolver = dns.resolver.Resolver()
    resolver.timeout = timeout
    resolver.lifetime = timeout
    labels = wordlist if wordlist is not None else DEFAULT_SUBDOMAINS
    names = [f"{label.strip().lower()}.{root}" for label in labels if label.strip() and "." not in label.strip()][:500]
    found = []
    for name in names:
        try:
            answer = resolver.resolve(name, "A")
            found.append({"hostname": name, "addresses": [record.to_text() for record in answer]})
        except Exception:
            continue
    return sorted(found, key=lambda item: item["hostname"])
