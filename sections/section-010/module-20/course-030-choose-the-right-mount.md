# Choose The Right Mount

Volumes, bind mounts and `tmpfs` mounts all put outside storage at a path in the container. They differ in where the data lives, who manages it, and how long it lasts. This part compares them, so you can pick one for each job.

## Volumes

Docker manages volumes in its own storage area. You refer to them by name, and Docker's own commands create, list, back up and remove them. They work the same on every host, including Docker Desktop on macOS and Windows, where they are also faster than bind mounts. An empty volume is filled with the image's files at that path.

Use a volume for data that a service produces and must keep: database files, uploaded files, the state of a queue.

## Bind mounts

A bind mount uses a host folder you choose. You can see and edit the files with any tool on the host, and so can every other program there. The path must exist on each host where you run the container, so a bind mount ties the container to that host's folder layout.

Use a bind mount when the host and the container must share files you work on: source code during development, a configuration file you keep in Git, or a folder where a container drops a report for you to pick up. Make it read-only when the container only needs to read.

## tmpfs mounts

A `tmpfs` mount lives in the host's memory. Nothing is written to disk, and the data is gone when the container stops:

```sh
docker run --rm --tmpfs /cache alpine:3.24.4 df -h /cache
```

```text
Filesystem                Size      Used Available Use% Mounted on
tmpfs                    10.9G         0     10.9G   0% /cache
```

The `--mount` form is `--mount type=tmpfs,target=/cache`. Use a `tmpfs` mount for scratch files that must be fast or must never touch the disk, such as a session cache or a secret a program writes out briefly. `tmpfs` mounts exist only on Linux.

## Side by side

| | Volume | Bind mount | `tmpfs` mount |
|---|---|---|---|
| Data lives in | Docker's storage area | A host folder you choose | Host memory |
| Survives container removal | Yes | Yes | No |
| `-v` form | `name:/path` | `/host/path:/path` | None, use `--tmpfs /path` |
| `--mount` type | `type=volume` | `type=bind` | `type=tmpfs` |
| Missing source | Created by Docker | `-v` creates the folder, `--mount` fails | Not applicable |
| Empty mount filled from image | Yes | No | No |
| Can be read-only | Yes | Yes | Yes |

![Diagram: a decision path: must the data outlive the container? no gives tmpfs; must you edit the files on the host? yes gives bind mount, no gives named volume](images/choose-a-mount.svg)

You can now choose a mount for each job and set it up with either option. The lab that follows asks you to serve a website from the host and to collect a report from a container.

## Common pitfalls

> [!WARNING]
> - A bind mount of a path like `/home/student/site` breaks on any host where that folder does not exist. Prefer volumes for data a service owns.
> - `tmpfs` data is lost when the container stops, not only when it is removed.
> - Mounting a host folder such as `/` or `/etc` read-write gives the container power over the host. Mount only the folder it needs, read-only when possible.
