# Keeping Data

A container is easy to throw away. You remove it, start a new one from the same image, and you are back to a clean state. That is great for programs and bad for data. A database, an upload folder or a log file written inside a container is gone the moment the container is removed.

Docker solves this with mounts. A mount connects a folder inside the container to storage that lives outside the container, so the data stays when the container goes. Docker offers two main kinds: named volumes, which Docker manages for you, and bind mounts, which connect a folder of the host machine.

In this section, you first learn why data inside a container disappears and how named volumes keep it. You then share host folders with bind mounts, protect them with read-only mounts, and learn when to use which kind.

## What you will learn

The section has two hands-on modules:

- **Keep Data In Named Volumes.** Why container data disappears, how to create, list, inspect and remove volumes, the `-v` and `--mount` options, and how to clean up unused volumes.
- **Share Host Files With Bind Mounts.** How to mount a host folder into a container, how to make a mount read-only, and how to choose between a bind mount and a named volume.

## How this section works

Each module has a private playground: an Ubuntu 24.04 virtual machine with Docker Engine and the images the module uses. Use it to follow the commands on each page. A graded lab follows the last part of each module, and a knowledge check closes it.

## By the end of this section

You will be able to:

- explain why data written inside a container is lost when the container is removed;
- create, list, inspect and remove named volumes, and mount them with `-v` or `--mount`;
- keep data across container removal and share it between containers;
- mount a host folder into a container, and make any mount read-only;
- choose between a named volume and a bind mount for a task.
