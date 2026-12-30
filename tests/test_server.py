# Copyright (c) 2026 Roman Miroshnychenko
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.

import asyncio
import os
import queue
import socket
import sys
from threading import Event, Thread
from unittest import TestCase, main

basedir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, basedir)

from web_pdb.asyncio_server import AsyncioServer  # noqa: E402


class WebSocketOriginTestCase(TestCase):
    """
    The debugger console must be available only to the page from this server
    """
    @classmethod
    def setUpClass(cls):
        cls.server = AsyncioServer('127.0.0.1', 0, None, queue.Queue())
        started = Event()
        cls.thread = Thread(target=lambda: asyncio.run(cls.server.run(
            lambda: False, lambda name, port: started.set(), lambda: None)))
        cls.thread.start()
        started.wait(10)

    @classmethod
    def tearDownClass(cls):
        cls.server.stop()
        cls.thread.join(10)

    def _handshake(self, host, origin=None):
        """Open a WebSocket like a browser does and return the HTTP status"""
        request = (
            'GET /ws HTTP/1.1\r\n'
            f'Host: {host}\r\n'
            'Upgrade: websocket\r\n'
            'Connection: Upgrade\r\n'
            'Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\n'
            'Sec-WebSocket-Version: 13\r\n'
        )
        if origin is not None:
            request += f'Origin: {origin}\r\n'
        with socket.create_connection(('127.0.0.1', self.server.server_port), 10) as sock:
            sock.sendall(request.encode() + b'\r\n')
            return int(sock.recv(1024).split()[1])

    def test_same_origin(self):
        for host in ('localhost:5555', '127.0.0.1:5555', '[::1]:5555', 'MyMachine:5555',
                     'debug.test'):
            with self.subTest(host=host):
                self.assertEqual(self._handshake(host, f'http://{host.lower()}'), 101)

    def test_https_proxy(self):
        self.assertEqual(self._handshake('debug.test', 'https://debug.test'), 101)

    def test_not_a_browser(self):
        self.assertEqual(self._handshake('localhost:5555'), 101)

    def test_other_origin(self):
        for origin in ('http://example.com', 'http://localhost', 'http://localhost:8000',
                       'http://127.0.0.1:5555', 'http://localhost:5555.example.com', 'null', ''):
            with self.subTest(origin=origin):
                self.assertEqual(self._handshake('localhost:5555', origin), 403)


if __name__ == '__main__':
    main()
