# Share Host Files With Bind Mounts

A named volume hides its data inside Docker's own storage. Sometimes you want the opposite: a container that works on files you can see and edit on the host, such as a web page you are writing or a configuration file you keep in Git. A bind mount connects a host folder to a path in the container, so both sides see the same files.

## What you will learn

After this module, you can:

- mount a host folder into a container with `-v` and with `--mount type=bind`;
- explain what happens when the host folder does not exist yet;
- make a bind mount or a volume read-only with `:ro` or `readonly`;
- check the type, source and `RW` state of a mount with `docker inspect`;
- choose between a named volume, a bind mount and a `tmpfs` mount for a task.

## How the module is laid out

**Mount A Host Folder** shares a folder between the host and a container and shows how edits on one side appear on the other. **Make A Mount Read-Only** protects mounted files from the container. **Choose The Right Mount** compares volumes, bind mounts and `tmpfs` mounts. After that part, a graded lab asks you to serve a website from the host and collect a report from a container.

## Before you start

You should know how to run a container with `docker run`, publish a port with `-p`, and create and mount a named volume. The commands in this module run as `student`, a normal user in the `docker` group, from the home folder `/home/student`.

## Your playground

The playground is an Ubuntu 24.04 virtual machine with Docker Engine 29.10.1. You are logged in as `student`, who can run `docker` without `sudo`. The images `nginx:1.30.8-alpine`, `alpine:3.24.4` and `busybox:1.37.0` are already pulled. Use it to run the commands on each page.

<!-- astrona:playground -->
