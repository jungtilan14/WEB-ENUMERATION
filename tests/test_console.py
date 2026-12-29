import unittest
from web_enum.reporting import build_html_report
from ui.findings import build_findings,render_findings_html
from ui.topology import build_topology_dot
class ConsoleSafetyTests(unittest.TestCase):
    def test_report_escapes_target_controlled_fields(self):
        results={"target":"example.test","completed_at":"now","summary":{"resolved_ips":1},"http":{"headers":{"X-Injected":"<script>alert(1)</script>"}}, "tls":{"subject":"<img src=x onerror=alert(1)>"},"config":{}}
        report=build_html_report(results)
        self.assertNotIn("<script>alert(1)</script>",report); self.assertNotIn("<img src=x onerror=alert(1)>",report); self.assertIn("&lt;script&gt;",report)
    def test_finding_text_is_escaped(self):
        rendered=render_findings_html([{"priority":"Review","title":"<script>","detail":"<svg onload=alert(1)>","class":"warn"}])
        self.assertNotIn("<script>",rendered); self.assertNotIn("<svg",rendered)
    def test_topology_quotes_untrusted_labels(self):
        dot=build_topology_dot({"target":'x";evil',"resolved_ips":["192.0.2.1"],"ports":[],"subdomains":[]})
        self.assertIn('root [label="x\\\";evil", color="#39ff88"',dot); self.assertNotIn("evil [",dot)
    def test_ports_are_target_level_not_assigned_to_each_ip(self):
        dot=build_topology_dot({"target":"example.test","resolved_ips":["192.0.2.1","192.0.2.2"],"ports":[{"port":443,"service":"HTTPS"}],"subdomains":[]})
        self.assertIn("root -> port0",dot); self.assertNotIn("ip0 -> port0",dot)
    def test_empty_subdomains_are_explained(self):
        findings=build_findings({"config":{"subdomains":True,"subdomain_wordlist":["www","mail"]},"subdomains":[]})
        self.assertTrue(any("2 labels tested" in item["detail"] for item in findings))
if __name__=="__main__": unittest.main()
