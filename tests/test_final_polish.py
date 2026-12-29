import unittest
from ui.history import _format_history
from ui.topology import build_topology_dot

class FinalPolishTests(unittest.TestCase):
    def test_history_uses_readable_column_names_and_date(self):
        rows=[{"ID":7,"Target":"example.test","Created":"2026-12-29T14:22:34.905715+00:00","resolved_ips":2,"open_ports":3,"subdomains":1,"paths":0,"security_headers_missing":2,"errors":0}]
        item=_format_history(rows)[0]
        self.assertEqual(item["SCAN ID"],7)
        self.assertEqual(item["TARGET"],"example.test")
        self.assertIn("DATE / TIME",item)
        self.assertEqual(item["OPEN PORTS"],3)
        self.assertNotIn("security_headers_missing",item)

    def test_ipv6_labels_are_wrapped_in_dot_node(self):
        dot=build_topology_dot({"target":"example.test","resolved_ips":["2606:4700:3030::ac43:a208"],"ports":[],"subdomains":[]})
        self.assertIn("2606:",dot)
        self.assertIn("RESOLVED ADDRESSES",dot)

if __name__=="__main__":
    unittest.main()
