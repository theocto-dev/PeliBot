import yaml
import re
from yaml import SafeLoader
import os

class EnvVarLoader(SafeLoader):
    def __init__(self, stream):
        super().__init__(stream)

    def construct_scalar(self, node):
        value = super().construct_scalar(node)
        if isinstance(value, str):
            # Pattern to match ${VARIABLE_NAME}
            pattern = r'\$\{([^}^{]+)\}'
            matches = re.finditer(pattern, value)
            for match in matches:
                env_var = match.group(1)
                value = value.replace(f'${{{env_var}}}', os.environ.get(env_var, ''))
        return value


class Config:
    def __init__(self, path):
        self.config = None
        with open(path, "r") as conf_file:
            self.config = yaml.load(conf_file, Loader=EnvVarLoader)

        if self.config is None:
            print(f"Error while parsing config file at path : {path}")


    def get_config(self):
        return self.config

    def get_pelican_token(self):
        return self.config["pelican"]["token"]

    def get_pelican_fqdn(self):
        return self.config["pelican"]["domain_name"]

    def get_discord_token(self):
        return self.config["discord"]["token"]

    def get_discord_channel_id_list(self):
        return [int(channel) for channel in self.config["discord"]["channels"].keys()]

    def get_server_name_from_discord_channel(self, channel_id):
        return self.config["discord"]["channels"][channel_id]["server_name"]

    def get_discord_channels_info(self):
        return self.config["discord"]["channels"]

    def get_server_list(self):
        return list(self.config["servers"].keys())

    def get_pelican_uuid_from_server_name(self, server_name):
        return self.config["servers"][server_name]["pelican_uuid"]

    def get_discord_channel_permission(self, channel_id):
        return self.config["discord"]["channels"][channel_id]["permissions"].split()


