import unittest
from unittest.mock import patch
from web_enum.core import normalize_target,ScanConfig,run_scan
from web_enum.modules.web_checks import check_security_headers,fingerprint_technologies

class TargetTests(unittest.TestCase):
    def test_normalize(self): self.assertEqual(normalize_target("https://Example.com/path")[0],"example.com")
    def test_reject_credentials(self):
        with self.assertRaises(ValueError): normalize_target("https://user:pass@example.com")
    def test_reject_scheme(self):
        with self.assertRaises(ValueError): normalize_target("ftp://example.com")

class WebTests(unittest.TestCase):
    def test_missing_headers(self): self.assertEqual(len(check_security_headers({"Content-Type":"text/html"})["missing"]),6)
    def test_wordpress(self):
        data=fingerprint_technologies({"headers":{},"body_sample":"<div>/wp-content/themes/site</div>"})
        self.assertIn("WordPress",[x["technology"] for x in data])

class OrchestrationTests(unittest.TestCase):
    @patch("web_enum.core._resolve",return_value=["203.0.113.10"])
    @patch("web_enum.core.dns_records",return_value={"A":["203.0.113.10"]})
    @patch("web_enum.core.scan_common_ports",return_value=[{"port":443,"state":"open","service":"HTTPS"}])
    @patch("web_enum.core.inspect_web",return_value={"final_url":"https://example.com","headers":{}})
    @patch("web_enum.core.fingerprint_technologies",return_value=[])
    @patch("web_enum.core.check_security_headers",return_value={"missing":[]})
    @patch("web_enum.core.inspect_tls",return_value={"verified":True})
    def test_summary(self,*mocks):
        result=run_scan(ScanConfig(target="example.com",subdomains=False,paths=False))
        self.assertEqual(result["summary"]["open_ports"],1)
        self.assertEqual(result["summary"]["resolved_ips"],1)

if __name__=="__main__": unittest.main()
