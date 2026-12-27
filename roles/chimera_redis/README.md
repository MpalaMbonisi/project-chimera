# chimera_redis

Installs and configures Redis for Project Chimera.

## What it does

- Installs `redis-server`
- Deploys a custom `redis.conf`
- Listens on localhost and the host's internal IP
- Requires a password
- Starts Redis and enables it at boot

## Requirements

- Ubuntu hosts
- Privilege escalation (`become: true`)
- A Redis password stored in Ansible Vault

## Variables

| Variable | Default | Description |
|---|---|---|
| `chimera_redis_port` | `6379` | Port Redis listens on |
| `chimera_redis_password` | none (required) | Password clients must use |

The firewall rules that limit access to Redis are managed by `chimera_firewall`.

## Example

```yaml
- hosts: redisservers
  become: true
  roles:
    - chimera_redis
```