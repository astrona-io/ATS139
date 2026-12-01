---
title: "Guided Practice: Named Volumes"
---
# Guided Practice: Named Volumes

Work in the playground terminal. It is a shell inside an Ubuntu 24.04 virtual machine with Docker Engine, logged in as `student`, who can run `docker` without `sudo`. Nothing here is graded, and you can break and retry as often as you like.

## Starting state

No volumes and no containers exist yet. The images `alpine:3.24.4`, `busybox:1.37.0` and `nginx:1.30.8-alpine` are pulled. Check it:

```sh
docker volume ls
docker image ls
```

## Suggested exercises

1. Write a file inside a container, remove the container, and look for the file in a new container from the same image.
2. Create a volume, write a file into it with `-v`, and read it back from a `busybox:1.37.0` container that uses `--mount`.
3. Run `docker inspect --format '{{json .Mounts}}'` on a container with a volume, and find the type, name and path of the mount.
4. Mount a misspelled volume name and list the volumes again. Then remove the extra volume.
5. Try to remove a volume that a stopped container uses, read the error, and remove the container first.
6. Create an anonymous volume with `-v /cache`, remove its container with plain `docker rm`, and clean up with `docker volume prune`.
