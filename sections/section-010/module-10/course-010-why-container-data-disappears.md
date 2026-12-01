# Why Container Data Disappears

Every container gets its own thin, writable layer on top of the read-only image. Whatever the program writes, it writes into that layer. The layer belongs to the container, so it lives exactly as long as the container does.

## See the problem

Run a container that writes a file, remove the container, and look for the file in a new container from the same image:

```sh
docker run --name scratch alpine:3.24.4 sh -c "echo important > /data.txt"
docker rm scratch
docker run --rm alpine:3.24.4 cat /data.txt
```

```text
scratch
cat: can't open '/data.txt': No such file or directory
```

The first container wrote `/data.txt` into its own writable layer. `docker rm` deleted the container and its layer with it. The new container starts from the untouched image, so the file is not there. (`--rm` on the last command removes that container as soon as it exits.)

This is fine for temporary files. It is a problem for anything you want to keep: database files, uploaded pictures, or the settings a program saves. Writing a lot of data into the writable layer is also slower than writing to a mount, because it goes through the storage driver that stacks the image layers.

## Three kinds of mounts

A mount puts storage from outside the container at a path inside it. Writes to that path skip the writable layer and go to the mounted storage, which outlives the container. Docker knows three kinds:

| Kind | Where the data lives | Typical use |
|---|---|---|
| Volume | In storage that Docker manages, on Linux under `/var/lib/docker/volumes/` | Data of databases and other services |
| Bind mount | In a folder of the host that you choose | Source code, configuration files, sharing files with the host |
| `tmpfs` mount | In the host's memory only, never on disk | Temporary or secret data that must not be written to disk |

![Diagram: a container with its writable layer on top of the image; a volume, a bind mount and a tmpfs mount attach from outside, each to its own path in the container](images/mount-types.svg)

Docker's documentation recommends volumes for data that containers produce and must keep. Docker creates them, names them, and can list and remove them with its own commands. You do not need to know where they are on the host. This module covers volumes; the next one covers bind mounts.

You now know why data written inside a container is lost, and which tools keep it. The next part creates a volume and uses it.

## Common pitfalls

> [!WARNING]
> - Stopping a container keeps its writable layer. Only removing it, with `docker rm` or `--rm`, deletes the data. Do not rely on that: a new image version always needs a new container.
> - A file you write into a container with `docker exec` or `docker cp` also lands in the writable layer, unless the path is a mount.
> - `tmpfs` mounts keep data only while the container runs. They are not a way to keep data.
