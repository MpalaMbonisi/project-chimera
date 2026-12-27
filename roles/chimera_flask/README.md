# chimera_flask

Deploys the Project Chimera Flask app behind Gunicorn.

## What it does

- Creates a service user
- Installs Flask, Gunicorn and the Redis client in a virtual environment
- Deploys the app and its environment file
- Runs the app as a systemd service that starts at boot

## Requirements

- Ubuntu hosts
- Privilege escalation (`become: true`)
- A running Redis server in the `redisservers` group
- `chimera_redis_password` stored in Ansible Vault

## Variables

| Variable | Default | Description |
|---|---|---|
| `chimera_flask_app_port` | `5000` | Port Gunicorn listens on |
| `chimera_flask_app_user` | `chimera` | User that runs the app |
| `chimera_flask_app_dir` | `/opt/flaskapp` | Application directory |
| `chimera_flask_app_name` | `chimera-app` | systemd service name |
| `chimera_flask_venv_dir` | `/opt/flaskapp/venv` | Virtual environment path |

## Example

```yaml
- hosts: flaskservers
  become: true
  roles:
    - chimera_flask
```