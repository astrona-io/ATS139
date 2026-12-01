# Keep Data In Named Volumes

Containers are meant to be replaced. You stop one, remove it, and start a fresh one from a newer image. Any file the old container wrote inside itself is lost on the way. A named volume is Docker's answer: storage that Docker manages outside every container, which you attach to the containers that need it.

## What you will learn

After this module, you can:

- explain why a file written inside a container disappears when the container is removed;
- name the three kinds of mounts: volumes, bind mounts and `tmpfs` mounts;
- create, list and inspect a named volume;
- mount a volume with `-v` and with `--mount`, and share it between containers;
- remove volumes, including volumes that are still in use, and clean up anonymous volumes.

## How the module is laid out

**Why Container Data Disappears** shows the problem and the kinds of mounts that solve it. **Create And Use A Named Volume** creates a volume, writes data into it and keeps that data across containers. **Clean Up Volumes** removes volumes and explains anonymous volumes and `docker volume prune`. After that part, a graded lab asks you to manage volumes for a small notes service.

## Before you start

You should know how to run a container with `docker run`, give it a name with `--name`, and remove it with `docker rm`. The commands in this module run as a normal user in the `docker` group.

## Your playground

The playground is an Ubuntu 24.04 virtual machine with Docker Engine 29.10.1. You are logged in as `student`, who can run `docker` without `sudo`. The images `alpine:3.24.4`, `busybox:1.37.0` and `nginx:1.30.8-alpine` are already pulled. Use it to run the commands on each page.

<!-- astrona:playground -->
