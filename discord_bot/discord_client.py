import discord



class DiscordClient(discord.Client):
    def __init__(self, handler):
        intents = discord.Intents.none()
        intents.message_content = True
        intents.messages = True
        super().__init__(intents=intents)
        self.handler = handler


    async def on_message(self, message):
        print(f'Message from {message.author}: {message.content}')
        keyword = message.content.strip()

        if keyword == "start":
            await self.handler.start_server(str(message.channel.id))
        elif keyword == "stop":
            await self.handler.stop_server(str(message.channel.id))
        elif keyword == "restart":
            await self.handler.restart_server(str(message.channel.id))


