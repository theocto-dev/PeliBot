import discord

from core.action_errors import ConfigError, ActionPermissionError, ActionCommunicationError


class DiscordClient(discord.Client):
    def __init__(self, handler, channels):
        intents = discord.Intents.none()
        intents.message_content = True
        intents.messages = True
        super().__init__(intents=intents)
        self.handler = handler
        self.channels = channels
        print(self.channels)


    async def on_message(self, message):
        if message.channel.id in self.channels:
            print(f'Message from {message.author}: {message.content}')
            keyword = message.content.strip()

            try:
                if keyword == "start":
                    await self.handler.start_server(str(message.channel.id))
                    await message.channel.send(content="Starting server...")
                elif keyword == "stop":
                    await self.handler.stop_server(str(message.channel.id))
                    await message.channel.send(content="Stopping server...")
                elif keyword == "restart":
                    await self.handler.restart_server(str(message.channel.id))
                    await message.channel.send(content="Restarting server...")
                elif keyword == "kill":
                    await self.handler.kill_server(str(message.channel.id))
                    await message.channel.send(content="Killing server...")

            except ActionPermissionError:
                await message.channel.send(content="This action is not authorized within this channel.")
            except ActionCommunicationError:
                await message.channel.send(content="Error while making request. Please retry or contact the admin.")
            except ConfigError:
                await message.channel.send(content="The bot seems to be misconfigured. Please contact the admin.")
            except Exception:
                await message.channel.send(content="Unknown error. Please contact the admin.")
