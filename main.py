import core
import discord_bot
import asyncio


class Main:
    def __init__(self):
        print("Starting...")
        self.config = core.config.Config("config.yaml")

        # Initialize Pelican Client
        server_uuids = {server_name:self.config.get_pelican_uuid_from_server_name(server_name) for server_name in self.config.get_server_list()}
        self.pelican_client = core.pelican_client.PelicanClient(self.config.get_pelican_fqdn(), self.config.get_pelican_token(), server_uuids)

        self.discord_client = self.init_discord_bot()

        self.running = False

    def init_discord_bot(self):
        # Initialize Discord Actions Handler
        channel_server_mapping = {channel: self.config.get_server_name_from_discord_channel(channel) for channel in self.config.get_discord_channel_id_list()}
        discord_handler = discord_bot.discord_handler.DiscordHandler(self.pelican_client, channel_server_mapping)

        # Initialize and return Discord Client
        return discord_bot.discord_client.DiscordClient(discord_handler)

    def run_discord_bot(self):
        self.discord_client.run(self.config.get_discord_token())

    async def run(self):
        self.running = True
        """Run all bots concurrently."""
        await asyncio.gather(
            self.discord_client.start(self.config.get_discord_token())
        )




if __name__ == "__main__" :
    asyncio.run(Main().run())


