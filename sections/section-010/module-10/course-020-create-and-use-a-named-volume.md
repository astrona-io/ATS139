# Create And Use A Named Volume

A named volume is a piece of storage with a name you choose. Docker keeps it until you remove it, no matter how many containers use it or come and go. This part creates one, writes into it from one container, and reads the data back from others.

## Create, list and inspect a volume

`docker volume create` makes an empty volume and prints its name:

```sh
docker volume create notes
```

```text
notes
```

`docker volume ls` lists all volumes. `DRIVER` is the volume driver; `local` stores the data on the host's own disk:

```sh
docker volume ls
```

```text
DRIVER    VOLUME NAME
local     notes
```

`docker volume inspect` shows the details as JSON:

```sh
docker volume inspect notes
```

```text
[
    {
        "CreatedAt": "2026-12-01T11:46:01Z",
        "Driver": "local",
        "Labels": null,
        "Mountpoint": "/var/lib/docker/volumes/notes/_data",
        "Name": "notes",
        "Options": null,
        "Scope": "local"
    }
]
```

`Mountpoint` is the folder on the host that holds the data. Only `root` can read it, and you normally never touch it: you use the volume through containers.

A volume can carry labels, key and value pairs that help you find it later. Add them at create time with `--label`, and filter on them with `--filter`:

```sh
docker volume create --label team=web site-cache
docker volume ls --filter label=team=web
```

```text
site-cache
DRIVER    VOLUME NAME
local     site-cache
```

## Mount a volume with -v

The `-v` (or `--volume`) option of `docker run` takes up to three fields split by colons: the volume name, the path in the container, and options. This container writes into the volume at `/data`, then lists the folder:

```sh
docker run --rm -v notes:/data alpine:3.24.4 sh -c "echo kept > /data/note.txt; ls -l /data"
```

```text
total 4
-rw-r--r--    1 root     root             5 Dec  1 11:46 note.txt
```

The container is gone after this command, because of `--rm`. The file is not: it was written into the volume.

## Mount a volume with --mount

`--mount` does the same job with named fields, written as `key=value` pairs split by commas. It is longer but easier to read, and Docker's documentation recommends it:

```sh
docker run --name writer --mount type=volume,source=notes,target=/data alpine:3.24.4 sh -c "echo second >> /data/note.txt"
docker rm writer
```

`type=volume` is the default, `source` (or `src`) is the volume name, and `target` (or `dst`) is the path in the container. A third container, from another image, reads what both earlier containers wrote:

```sh
docker run --rm -v notes:/data busybox:1.37.0 cat /data/note.txt
```

```text
kept
second
```

The data survived the removal of two containers. Any number of containers can mount the same volume at the same time, at any path they like.

![Diagram: the volume notes outlives three containers: writer writes, is removed, and busybox reads the same file later](images/volume-lifecycle.svg)

## See the mounts of a container

`docker inspect` shows which mounts a container has. A Go template picks just the `Mounts` field:

```sh
docker run -d --name reader --mount type=volume,source=notes,target=/notes busybox:1.37.0 sleep infinity
docker inspect --format '{{json .Mounts}}' reader
```

```text
[{"Type":"volume","Name":"notes","Source":"/var/lib/docker/volumes/notes/_data","Destination":"/notes","Driver":"local","Mode":"z","RW":true,"Propagation":""}]
```

`Type` is `volume`, `Name` is the volume, `Destination` is the path in the container and `RW: true` means the container may write.

## A missing volume is created for you

If the volume named in `-v` or `--mount` does not exist yet, Docker creates it. That is convenient, and it also hides typing mistakes: `-v note:/data` silently creates a second, empty volume called `note`. Create volumes on purpose with `docker volume create` and check `docker volume ls` when data seems to be missing.

When a new, empty volume is mounted on a folder that already holds files in the image, Docker first copies those files into the volume:

```sh
docker run --rm -v html:/usr/share/nginx/html nginx:1.30.8-alpine ls /usr/share/nginx/html
```

```text
50x.html
index.html
```

The volume `html` now holds nginx's default pages. A volume that already has data is mounted as it is, without the copy.

You can now create a volume, write into it and read the data back from any container. The last part removes what you no longer need.

## Common pitfalls

> [!WARNING]
> - In `-v`, a first field without a leading `/` is a volume name. With a leading `/` it is a host path, and Docker makes a bind mount instead.
> - A typing mistake in the volume name creates a new, empty volume. The container then starts without your data, and without an error.
> - Mounting a volume on a path hides whatever the image had at that path, once the volume already holds data.
