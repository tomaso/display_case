import asyncio
import json
import os
import tempfile
from pathlib import Path
from unittest import IsolatedAsyncioTestCase
from unittest.mock import ANY, MagicMock, call, patch

import main


class EndpointTests(IsolatedAsyncioTestCase):
    def setUp(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "dev.json"
            path.write_text(json.dumps({
                "neopixel_url": "http://localhost:8080/leds/",
                "dcc_host": "localhost",
                "dcc_port": 12560,
                "origins": ["http://localhost:3000"],
            }), encoding="utf-8")
            with patch.dict(os.environ, DISPLAY_CASE_CONFIG=str(path)):
                endpoints = main.load_endpoints()
        config = patch.object(main, "endpoints", endpoints)
        config.start()
        self.addCleanup(config.stop)

    async def test_neopixel_base_applies_to_every_group(self):
        with patch("aiohttp.ClientSession") as session, patch.object(
            main, "neopixels_data", {0: 0, 1: 0, 2: 255}
        ), patch.object(main, "NO_NEOPIXELS", 3):
            client = session.return_value.__aenter__.return_value = MagicMock()
            await main.update_neopixels()
            self.assertEqual(client.get.call_args_list, [
                call("http://localhost:8080/leds/0/0/0/0/1"),
                call("http://localhost:8080/leds/255/255/255/2"),
            ])

    async def test_dcc_host_and_port(self):
        async def connect(factory, host, port):
            protocol = factory()
            protocol.connection_lost(None)
            return MagicMock(), protocol

        loop = asyncio.get_running_loop()
        with patch.object(loop, "create_connection", side_effect=connect) as connection:
            await main.send_dcc_cmd_close("<1 MAIN>")
            connection.assert_awaited_once_with(ANY, "localhost", 12560)
