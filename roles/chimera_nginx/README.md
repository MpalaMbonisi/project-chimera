# chimera_nginx

Configures Nginx as an HTTPS reverse proxy for Project Chimera.

## What it does

- Installs Nginx
- Generates a self-signed TLS certificate
- Redirects HTTP to HTTPS
- Proxies requests to the Flask servers
- Starts Nginx and enables it at boot

## Requirements

- Ubuntu hosts
- The `community.crypto` collection
- Privilege escalation (`become: true`)
- At least one host in the `flaskservers` group

## Variables

| Variable | Default | Description |
|---|---|---|
| `chimera_nginx_backend_port` | `chimera_flask_app_port` | Port of the Flask app |
| `chimera_nginx_listen_port` | `80` | HTTP port that redirects to HTTPS |
| `chimera_nginx_config_path` | `/etc/nginx/nginx.conf` | Nginx config file |
| `chimera_nginx_ssl_dir` | `/etc/nginx/ssl` | Certificate and key directory |

## Example

```yaml
- hosts: nginxservers
  become: true
  roles:
    - chimera_nginx
```