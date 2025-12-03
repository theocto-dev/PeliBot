import core.pelican_client



class DiscordHandler:
    def __init__(self, pelican_client, channel_server_mapping):
        self.pelican_client = pelican_client
        self.channel_server_mapping = channel_server_mapping

    async def start_server(self, channel_id):
        server_name = self.channel_server_mapping[channel_id]
        await self.pelican_client.start_server(server_name)

    async def stop_server(self, channel_id):
        server_name = self.channel_server_mapping[channel_id]
        await self.pelican_client.stop_server(server_name)

    async def restart_server(self, channel_id):
        server_name = self.channel_server_mapping[channel_id]
        await self.pelican_client.restart_server(server_name)