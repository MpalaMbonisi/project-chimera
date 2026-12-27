# Project Chimera

Deploys a three-tier web app with Ansible: Nginx, Flask and Redis on separate servers.

```
client --HTTPS--> Nginx --> Gunicorn/Flask --> Redis
```

| Host | Role | Open ports |
|---|---|---|
| `vm-nginx` | Reverse proxy with self-signed TLS | 22, 80, 443 |
| `vm-flask` | Flask app behind Gunicorn | 22, 5000 (Nginx only) |
| `vm-redis` | Visit counter storage | 22, 6379 (Flask only) |

## Requirements

- Ansible on your machine
- Three Ubuntu servers
- A user on each server with SSH key access and passwordless sudo (the bootstrap user)
- An SSH key pair at `~/.ssh/id_ed25519`

## Setup

1. Set your server IP addresses in `hosts`.
2. Set `chimera_bootstrap_user` in `group_vars/all/vars.yml` to your bootstrap user.
3. Install the dependencies:

   ```bash
   ansible-galaxy role install -r requirements.yml -p ./roles
   ansible-galaxy collection install -r requirements.yml
   ```

4. Create your own vault. The included one can't be decrypted without the original password.

   ```bash
   rm group_vars/all/vault.yml
   openssl rand -hex 24 > .vault_pass
   chmod 600 .vault_pass
   ansible-vault create group_vars/all/vault.yml
   ```

   Add this line to the vault:

   ```yaml
   vault_redis_password: "choose-a-long-random-password"
   ```

## Deploy

**Before the first run,** change `remote_user` in `ansible.cfg` to your bootstrap user. Otherwise the connection is rejected, because `chimera_admin` doesn't exist yet.

```ini
remote_user = your_bootstrap_user
```

Then run:

```bash
ansible-playbook deploy_chimera.yml
```

After the first run, you can set `remote_user` to `chimera_admin`.

## Verify

```bash
curl -k https://<NGINX_IP>
```

Expected output, with the count rising on each request:

```
Chimera Node vm-flask: Visits 1
```

## Roles

| Role | Purpose |
|---|---|
| `chimera_common` | Admin user, SSH key and sudo |
| `geerlingguy.security` | SSH hardening and automatic updates |
| `chimera_firewall` | UFW rules |
| `chimera_redis` | Redis |
| `chimera_flask` | Flask app and systemd service |
| `chimera_nginx` | HTTPS reverse proxy |