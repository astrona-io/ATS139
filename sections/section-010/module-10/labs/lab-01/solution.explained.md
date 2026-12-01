---
title: Why Each Step Works
order: 1
summary: How the volume keeps the note after the writer is gone, and why each command is needed.
---

# Why Each Step Works

**`docker volume create` before the first container.** Docker would also create the volume on first use, but creating it on purpose makes a typing mistake visible: a wrong name in `-v` then shows up as a second volume in `docker volume ls`.

**Writing through the mount.** `/data` in the writer is the volume, not the container's writable layer. The file lands in Docker's storage for the volume, so `docker rm writer-139-0101` deletes the container and leaves the file.

**`-v` and `--mount` give the same mount.** Both name the volume as the source and a container path as the target. The grader reads the mount from `docker inspect`, where both look alike.

**`sleep infinity` keeps the reader running.** A container lives as long as its main process. `busybox` has no long-running service of its own, so `sleep infinity` gives it one.

**`docker volume rm` works on the old volume.** No container uses `scratch-139-0101`, so Docker removes it at once. The notes volume would be refused while `reader-139-0101` uses it.
