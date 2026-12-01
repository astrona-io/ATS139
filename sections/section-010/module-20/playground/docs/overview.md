---
title: "Guided Practice: Bind Mounts"
---
# Guided Practice: Bind Mounts

Work in the playground terminal. It is a shell inside an Ubuntu 24.04 virtual machine with Docker Engine, logged in as `student`, who can run `docker` without `sudo`. Nothing here is graded, and you can break and retry as often as you like.

## Starting state

No containers exist yet. The images `nginx:1.30.8-alpine`, `alpine:3.24.4` and `busybox:1.37.0` are pulled. Your home folder is `/home/student`. Check it:

```sh
docker ps -a
docker image ls
```

## Suggested exercises

1. Make a folder with an `index.html`, serve it with nginx through a bind mount, and edit the page while nginx runs.
2. Mount the same folder with `-v` and with `--mount`, and compare `docker inspect --format '{{json .Mounts}}'` for both.
3. Mount a folder that does not exist, once with `--mount` and once with `-v`, and look at who owns the folder `-v` created.
4. Make the nginx mount read-only, try to write from inside the container, and then edit the page from the host.
5. Mount a named volume read-only into one container and writable into another.
6. Start a container with `--tmpfs /cache`, write a file there, stop and start the container, and look for the file again.
