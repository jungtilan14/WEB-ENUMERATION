import unittest
from unittest.mock import patch, MagicMock, mock_open
import socket
import dns.resolver
from Webenumeration import NetworkReconTool


class TestNetworkReconTool(unittest.TestCase):

    def make_tool(self):
        """Helper to create a default tool instance"""
        return NetworkReconTool("eth35.com", (80, 80))

    def make_socket_mock(self, connect_ex=0, connect_side_effect=None, recv_data=b""):
        """Helper to create a reusable socket mock"""
        mock = MagicMock()
        mock.connect_ex.return_value = connect_ex
        mock.recv.return_value = recv_data
        if connect_side_effect:
            mock.connect.side_effect = connect_side_effect
        return mock

    # ------------------------------------------------------------------ #
    #  1. PORT SCANNING                                                    #
    # ------------------------------------------------------------------ #

    @patch("Webenumeration.socket.socket")
    def test_port_open(self, mock_sock):
        """Open port (connect_ex=0) is added to discovered_ports"""
        mock_sock.return_value = self.make_socket_mock(connect_ex=0)
        tool = self.make_tool()
        tool.perform_port_scan()
        self.assertIn(80, tool.discovered_ports)

    @patch("Webenumeration.socket.socket")
    def test_port_closed(self, mock_sock):
        """Closed port (connect_ex=1) is NOT added to discovered_ports"""
        mock_sock.return_value = self.make_socket_mock(connect_ex=1)
        tool = self.make_tool()
        tool.perform_port_scan()
        self.assertNotIn(80, tool.discovered_ports)

    @patch("Webenumeration.socket.socket")
    def test_port_range(self, mock_sock):
        """All ports in a range are scanned and found when open"""
        mock_sock.return_value = self.make_socket_mock(connect_ex=0)
        tool = NetworkReconTool("eth35.com", (80, 82))
        tool.perform_port_scan()
        self.assertEqual(tool.discovered_ports, [80, 81, 82])

    # ------------------------------------------------------------------ #
    #  2. DIRECTORY BUSTING                                                #
    # ------------------------------------------------------------------ #

    @patch("Webenumeration.requests.get")
    def test_dir_bust_requests_made(self, mock_get):
        """Correct URLs are requested for each wordlist entry"""
        mock_get.return_value.status_code = 200
        with patch("builtins.open", mock_open(read_data="admin\nlogin")):
            self.make_tool().enumerate_directories("wordlist.txt")
        mock_get.assert_any_call("http://eth35.com/admin")
        mock_get.assert_any_call("http://eth35.com/login")

    @patch("Webenumeration.requests.get")
    def test_dir_bust_request_count(self, mock_get):
        """Exactly one request is made per wordlist entry"""
        mock_get.return_value.status_code = 200
        with patch("builtins.open", mock_open(read_data="admin\nlogin\ndashboard")):
            self.make_tool().enumerate_directories("wordlist.txt")
        self.assertEqual(mock_get.call_count, 3)

    # ------------------------------------------------------------------ #
    #  3. SUBDOMAIN ENUMERATION                                            #
    # ------------------------------------------------------------------ #

    @patch("Webenumeration.dns.resolver.resolve")
    def test_subdomain_found(self, mock_resolve):
        """Subdomains are queried in correct format: prefix.host"""
        mock_resolve.return_value = [MagicMock(address="192.168.1.1")]
        with patch("builtins.open", mock_open(read_data="www\nmail")):
            self.make_tool().discover_subdomains("subdomains.txt")
        mock_resolve.assert_any_call("www.eth35.com", "A")
        mock_resolve.assert_any_call("mail.eth35.com", "A")

    @patch("Webenumeration.dns.resolver.resolve")
    def test_subdomain_nxdomain_no_crash(self, mock_resolve):
        """NXDOMAIN exceptions are handled gracefully without crashing"""
        mock_resolve.side_effect = dns.resolver.NXDOMAIN
        with patch("builtins.open", mock_open(read_data="www\nmail")):
            try:
                self.make_tool().discover_subdomains("subdomains.txt")
            except Exception as e:
                self.fail(f"Unexpected exception raised: {e}")

    # ------------------------------------------------------------------ #
    #  4. VERSION DETECTION                                                #
    # ------------------------------------------------------------------ #

    @patch("Webenumeration.socket.socket")
    @patch("builtins.print")
    def test_version_timeout_error(self, mock_print, mock_sock):
        """Socket timeout prints an error message for the port"""
        mock_sock.return_value = self.make_socket_mock(connect_side_effect=socket.timeout)
        tool = self.make_tool()
        tool.discovered_ports = [80]
        tool.identify_service_versions()
        output = "-".join(str(c.args[0]) for c in mock_print.call_args_list)
        self.assertIn("Error detecting version on port 80:", output)

    @patch("Webenumeration.socket.socket")
    @patch("builtins.print")
    def test_version_banner_printed(self, mock_print, mock_sock):
        """Server banner is extracted and printed when found"""
        mock_sock.return_value = self.make_socket_mock(
            recv_data=b"HTTP/1.1 200 OK\r\nServer: nginx/1.24.0\r\n\r\n"
        )
        tool = self.make_tool()
        tool.discovered_ports = [80]
        tool.identify_service_versions()
        output = "-".join(str(c.args[0]) for c in mock_print.call_args_list)
        self.assertIn("nginx/1.24.0", output)

    @patch("Webenumeration.socket.socket")
    def test_version_skips_no_open_ports(self, mock_sock):
        """Version detection does nothing when discovered_ports is empty"""
        tool = self.make_tool()
        tool.discovered_ports = []
        tool.identify_service_versions()
        mock_sock.assert_not_called()


if __name__ == "__main__":
    unittest.main()