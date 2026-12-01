# Clean Up Volumes

Volumes stay until you remove them. That is the point of a volume, but it also means old volumes pile up and use disk space. This part removes volumes, explains why Docker sometimes refuses, and shows how anonymous volumes and `docker volume prune` work.

## Remove a volume

`docker volume rm` removes one or more volumes and prints their names. Docker refuses while any container, running or stopped, still uses the volume:

```sh
docker volume rm notes
```

```text
Error response from daemon: remove notes: volume is in use - [952a670a24def450838e62dab66d65b796f976cf7e7175aad044d4d17af42b5c]
```

The long ID in brackets is the container that holds the volume. Remove that container first, then the volume:

```sh
docker rm -f reader
docker volume rm notes
```

```text
reader
notes
```

`docker rm -f` stops and removes a running container in one step. Removing a volume deletes its data for good; there is no undo.

## Anonymous volumes

A volume made without a name is an anonymous volume. Docker creates one when `-v` names only a container path, or when an image declares a `VOLUME` and you do not mount anything there. Docker gives it a long random name:

```sh
docker run -d --name anon -v /cache alpine:3.24.4 sleep 1
docker volume ls
```

```text
DRIVER    VOLUME NAME
local     57baf90a14b5d84a08c5c1e02f552e8e4a97d09f5c59f66a6d4b09cdcb01b21b
local     html
local     site-cache
```

The volumes `html` and `site-cache` are left from the previous part. Anonymous volumes are hard to find again. When you remove the container with plain `docker rm`, the volume stays behind. `docker rm -v` removes the container together with its anonymous volumes, and `docker run --rm` does so automatically. Named volumes are never removed by either option.

## Prune unused volumes

`docker volume prune` removes unused volumes in one go. By default it removes only anonymous volumes that no container uses:

```sh
docker rm anon
docker volume prune -f
```

```text
anon
Deleted Volumes:
57baf90a14b5d84a08c5c1e02f552e8e4a97d09f5c59f66a6d4b09cdcb01b21b

Total reclaimed space: 0B
```

`-f` skips the "Are you sure?" question. To remove unused named volumes too, add `--all` (or `-a`). That deletes every volume no container uses, including data you may still want, so look first. `docker volume ls --filter dangling=true` lists the volumes that no container uses:

```sh
docker volume ls --filter dangling=true
```

```text
DRIVER    VOLUME NAME
local     html
local     site-cache
```

![Diagram: which volumes each clean-up command removes: docker rm -v and --rm remove the container's anonymous volumes, prune removes unused anonymous volumes, prune --all also removes unused named volumes](images/volume-cleanup.svg)

You can now create, use and remove volumes, and keep the disk tidy. The lab that follows asks you to do all of it for a small notes service.

## Common pitfalls

> [!WARNING]
> - "volume is in use" also counts stopped containers. `docker ps -a --filter volume=<name>` lists them.
> - `docker volume prune --all` removes every unused named volume, with all its data. Check `docker volume ls --filter dangling=true` first.
> - Plain `docker rm` leaves anonymous volumes behind. Use `--rm` or `docker rm -v` for containers that create them.
