import yaml
import re
from yaml import SafeLoader
import os
from cerberus import Validator
from core.action_errors import ConfigError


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


def split_permissions(value):
    if isinstance(value, str):
        return [p.strip() for p in value.split(",") if p.strip()]
    return value


class ConfigValidator(Validator):

    def _check_with_server_exists(self, field, value):
        """
        Checks that the referenced server exists in the 'servers' section.
        """
        servers = self.root_document.get("servers", {})
        if value not in servers.keys():
            self._error(field, f"Referenced server '{value}' does not exist in 'servers'")


class Config:

    SCHEMA = {
        'pelican': {
            'type': 'dict',
            'required': True,
            'schema': {
                'domain_name': {
                    'type': 'string',
                    'required': True,
                    'empty': False
                },
                'token': {
                    'type': 'string',
                    'required': True,
                    'empty': False
                }
            }
        },
        'servers': {
            'type': 'dict',
            'required': True,
            'keysrules': {'type': 'string'},
            'valuesrules': {
                'type': 'dict',
                'schema': {
                    'pelican_uuid': {
                        'type': 'string',
                        'required': True,
                        'empty': False
                    }
                }
            }
        },
        'discord': {
            'type': 'dict',
            'schema': {
                'token': {
                    'type': 'string',
                    'required': True,
                    'empty': False
                },
                'channels': {
                    'type': 'dict',
                    'required': True,
                    'keysrules': {'type': 'string', 'regex': '^[0-9]+$'},
                    'valuesrules': {
                        'type': 'dict',
                        'schema': {
                            'server_name': {
                                'type': 'string',
                                'check_with': 'server_exists',
                                'required': True
                            },
                            'permissions': {
                                'type': 'list',
                                'required': True,
                                'minlength': 1,
                                'coerce': split_permissions,
                                'schema': {
                                    'type': 'string',
                                    'allowed': ['start', 'stop', 'restart', 'kill']
                                }
                            }
                        }
                    }
                }
            }
        }
    }

    def __init__(self, path):
        self.config = None
        with open(path, "r") as conf_file:
            # Configuation loading
            self.config = yaml.load(conf_file, Loader=EnvVarLoader)

        if self.config is None:
            raise ConfigError(f"Error while parsing config file at path : {path}")

        # Configuartion validation
        v = ConfigValidator(self.SCHEMA)
        #v.schema = self.SCHEMA
        if not v.validate(self.config):
            raise ConfigError(f"Validation errors in config file :\n{v.errors}")

    def get_config(self):
        return self.config

    def get_pelican_token(self):
        return self.config["pelican"]["token"]

    def get_pelican_fqdn(self):
        return self.config["pelican"]["domain_name"]

    def get_discord_token(self):
        return self.config["discord"]["token"]

    def get_discord_channel_id_list(self):
        return self.config["discord"]["channels"].keys()

    def get_server_name_from_discord_channel(self, channel_id):
        return self.config["discord"]["channels"][channel_id]["server_name"]

    def get_discord_channels_info(self):
        return self.config["discord"]["channels"]

    def get_server_list(self):
        return self.config["servers"].keys()

    def get_pelican_uuid_from_server_name(self, server_name):
        return self.config["servers"][server_name]["pelican_uuid"]

    def get_discord_channel_permission(self, channel_id):
        return split_permissions(self.config["discord"]["channels"][channel_id]["permissions"])


