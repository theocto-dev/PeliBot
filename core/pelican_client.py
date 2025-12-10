import requests

from core.action_errors import ActionCommunicationError, ConfigError


class PelicanClient:
    def __init__(self, fqdn, api_token, server_uuids):
        self.fqdn = fqdn
        # server_ids is a dictionnary that associates a server name (key defined in config) to a pelican server uuid
        self.server_ids = server_uuids
        self.api_token = api_token

    def get_server_uuid_from_name(self, server_name):
        return self.server_ids.get(server_name, None)

    async def send_power_action(self, server_name, power_action):
        uuid = self.get_server_uuid_from_name(server_name)
        if not uuid is None :
            body = {"signal": power_action}
            headers = {'Accept': 'application/json', 'Authorization': f"Bearer {self.api_token}", 'Content-Type': 'application/json'}
            r = requests.post(f"https://{self.fqdn}/api/client/servers/{self.server_ids[server_name]}/power", params=body, headers=headers)

            if not r.status_code == 204:
                raise ActionCommunicationError(f"Error while starting server {server_name}. Request details :\n{r.text}")
        else:
            raise ConfigError(f"Error : no server {server_name} in configured servers")

    async def start_server(self, server_name):
        await self.send_power_action(server_name, "start")

    async def stop_server(self, server_name):
        await self.send_power_action(server_name, "stop")

    async def restart_server(self, server_name):
        await self.send_power_action(server_name, "restart")

    async def kill_server(self, server_name):
        await self.send_power_action(server_name, "kill")