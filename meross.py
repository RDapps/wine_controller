import asyncio

from meross_iot.http_api import MerossHttpClient
from meross_iot.manager import MerossManager

import config


class MerossPlug:

    def __init__(self):
        self.http_client = None
        self.manager = None
        self.device = None

    async def connect(self):

        print("Connecting to Meross Cloud...")
        print(config.MEROSS_EMAIL)

        self.http_client = await MerossHttpClient.async_from_user_password(
            api_base_url=config.MEROSS_API_URL,
            email=config.MEROSS_EMAIL,
            password=config.MEROSS_PASSWORD
        )

        self.manager = MerossManager(http_client=self.http_client)

        await self.manager.async_init()

        await self.manager.async_device_discovery()

        plugs = self.manager.find_devices(device_type="mss110")

        for plug in plugs:

            print(f"Found plug: {plug.name}")

            if plug.name.lower() == config.MEROSS_PLUG_NAME.lower():

                self.device = plug
                break

        if self.device is None:
            raise RuntimeError(
                f"Could not find plug '{config.MEROSS_PLUG_NAME}'"
            )

        await self.device.async_update()

        print(f"Connected to '{self.device.name}'")

    async def turn_on(self):

        print("Turning heater ON")

        await self.device.async_turn_on(channel=0)

    async def turn_off(self):

        print("Turning heater OFF")

        await self.device.async_turn_off(channel=0)

    async def disconnect(self):

        if self.manager:
            self.manager.close()

        if self.http_client:
            await self.http_client.async_logout()