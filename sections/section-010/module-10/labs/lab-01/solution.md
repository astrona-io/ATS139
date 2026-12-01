# Keep The Notes Of A Service In A Named Volume — Solution

You solve this lab with `docker volume` commands and two containers that mount the same volume. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

```sh
docker volume ls
```

```text
DRIVER    VOLUME NAME
local     scratch-139-0101
```

Only the old test volume exists.

## Step 2: create the volume (check `volume-created`)

```sh
docker volume create notes-139-0101
docker volume inspect --format '{{.Driver}}' notes-139-0101
```

```text
notes-139-0101
local
```

`local` is the default driver, so you do not need `--driver`.

## Step 3: write the note and remove the writer (check `note-kept`)

```sh
docker run --name writer-139-0101 -v notes-139-0101:/data alpine:3.24.4 sh -c "echo kept-139-0101 > /data/note.txt; cat /data/note.txt"
docker rm writer-139-0101
```

```text
kept-139-0101
writer-139-0101
```

The container is gone, but the file lives on in the volume.

## Step 4: run the reader (check `reader-mounted`)

```sh
docker run -d --name reader-139-0101 --mount type=volume,source=notes-139-0101,target=/notes busybox:1.37.0 sleep infinity
```

Docker prints the long ID of the new container. Check that the reader sees the note, and how the volume is mounted:

```sh
docker exec reader-139-0101 cat /notes/note.txt
docker inspect --format '{{json .Mounts}}' reader-139-0101
```

```text
kept-139-0101
[{"Type":"volume","Name":"notes-139-0101","Source":"/var/lib/docker/volumes/notes-139-0101/_data","Destination":"/notes","Driver":"local","Mode":"z","RW":true,"Propagation":""}]
```

`-v notes-139-0101:/notes` works just as well as `--mount`.

## Step 5: remove the old volume (check `scratch-removed`)

```sh
docker volume rm scratch-139-0101
docker volume ls
```

```text
scratch-139-0101
DRIVER    VOLUME NAME
local     notes-139-0101
```

## Step 6: submit

Watch `astrona submit --watch` until every check is green, then stop it with Ctrl+C and grade for real:

```sh
astrona submit
```

`astrona submit` records the result and ends the attempt.
