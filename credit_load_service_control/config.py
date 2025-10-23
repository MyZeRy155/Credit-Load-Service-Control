import os

from dynaconf import Dynaconf

HERE = os.path.dirname(os.path.abspath(__file__))

settings = Dynaconf(
    envvar_prefix="credit_load_service_control",
    preload=[os.path.join(HERE, "default.toml")],
    settings_files=["settings.toml", ".secrets.toml"],
    environments=["development", "production", "testing"],
    env_switcher="credit_load_service_control_env",
    load_dotenv=False,
)


"""
# How to use this application settings

```
from credit_load_service_control.config import settings
```

## Acessing variables

```
settings.get("SECRET_KEY", default="sdnfjbnfsdf")
settings["SECRET_KEY"]
settings.SECRET_KEY
settings.db.uri
settings["db"]["uri"]
settings["db.uri"]
settings.DB__uri
```

## Modifying variables

### On files

settings.toml
```
[development]
KEY=value
```

### As environment variables
```
export credit_load_service_control_KEY=value
export credit_load_service_control_KEY="@int 42"
export credit_load_service_control_KEY="@jinja {{ this.db.uri }}"
export credit_load_service_control_DB__uri="@jinja {{ this.db.uri | replace('db', 'data') }}"
```

### Switching environments
```
credit_load_service_control_ENV=production credit_load_service_control run
```

Read more on https://dynaconf.com
"""
