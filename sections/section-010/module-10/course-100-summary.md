# Summary

A container writes into its own writable layer, which is deleted together with the container. To keep data, you mount storage from outside the container. Docker has three kinds of mounts: volumes, managed by Docker under `/var/lib/docker/volumes/`; bind mounts, which use a host folder you choose; and `tmpfs` mounts, which live in memory only. Volumes are the recommended way to keep the data of a service.

`docker volume create <name>` makes a named volume, `docker volume ls` lists volumes, and `docker volume inspect` shows the driver, labels and mount point. Mount a volume with `-v <name>:<path>` or with `--mount type=volume,source=<name>,target=<path>`. Data in the volume survives the removal of every container that used it, and many containers can share one volume. A missing volume is created on first use, and an empty volume is filled with the files the image has at that path.

`docker volume rm` removes a volume once no container, running or stopped, uses it. Anonymous volumes get random names; `docker run --rm` and `docker rm -v` remove them with their container. `docker volume prune` removes unused anonymous volumes, and `--all` also removes unused named volumes.

Key facts to remember:

- In `-v`, a name means a volume and a path starting with `/` means a bind mount.
- `docker inspect --format '{{json .Mounts}}' <container>` shows the type, source, target and `RW` of each mount.
- "volume is in use" counts stopped containers too.
- Removing a volume deletes its data for good.

<!-- astrona:playground:destroy -->
