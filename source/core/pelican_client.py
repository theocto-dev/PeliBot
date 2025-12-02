import requests

class PelicanClient:
    def __init__(self, fqdn, api_token, servers):
        self.fqdn = fqdn
        self.servers = servers
        self.api_token = api_token

    def send_power_action(self, server_id, power_action):
        if server_id in self.servers:
            body = {"signal": power_action}
            headers = {'Accept': 'application/json', 'Authorization': f"Bearer {self.api_token}", 'Content-Type': 'application/json'}
            r = requests.post(f"https://{self.fqdn}/api/client/servers/{server_id}/power", params=body, headers=headers)
            if r.status_code == 204:
                return True
            else:
                print(f"Error while starting server {server_id}. Request details :\n{r.text}")
                return False
        else:
            print(f"Error : no server {server_id} in configured servers")
            return False

    def start_server(self, server_id):
        self.send_power_action(server_id, "start")

    def stop_server(self, server_id):
        self.send_power_action(server_id, "stop")

    def restart_server(self, server_id):
        self.send_power_action(server_id, "restart")