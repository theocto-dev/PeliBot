import core.pelican_client
from core.action_errors import ActionPermissionError


class DiscordHandler:
    def __init__(self, pelican_client, channels_config):
        self.pelican_client = pelican_client
        self.channels_config = channels_config

    def action_authorized(self, channel_id, action):
        print(self.channels_config[channel_id]['permissions'].split(','))
        return action in self.channels_config[channel_id]['permissions'].split(',')

    async def start_server(self, channel_id):
        server_name = self.channels_config[channel_id]['server_name']
        if not self.action_authorized(channel_id, 'start'):
            raise ActionPermissionError(f"Unauthorized 'start' action for channel {channel_id}.")
        await self.pelican_client.start_server(server_name)

    async def stop_server(self, channel_id):
        server_name = self.channels_config[channel_id]['server_name']
        if not self.action_authorized(channel_id, 'stop'):
            raise ActionPermissionError(f"Unauthorized 'stop' action for channel {channel_id}.")
        await self.pelican_client.stop_server(server_name)

    async def restart_server(self, channel_id):
        server_name = self.channels_config[channel_id]['server_name']
        if not self.action_authorized(channel_id, 'restart'):
            raise ActionPermissionError(f"Unauthorized 'restart' action for channel {channel_id}.")
        await self.pelican_client.restart_server(server_name)

    async def kill_server(self, channel_id):
        server_name = self.channels_config[channel_id]['server_name']
        if not self.action_authorized(channel_id, 'kill'):
            raise ActionPermissionError(f"Unauthorized 'kill' action for channel {channel_id}.")
        await self.pelican_client.kill_server(server_name)