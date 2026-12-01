# Make A Mount Read-Only

A normal mount lets the container write. For a web server that only serves pages, or a program that only reads its configuration, that is more power than it needs. A bug or an attacker inside the container could change or delete your files on the host. A read-only mount lets the container read the files and nothing else.

## Read-only with --mount

Add the word `readonly` (or `ro`) to the `--mount` fields:

```sh
docker rm -f web
docker run -d --name web -p 8080:80 --mount type=bind,source="$HOME"/site,target=/usr/share/nginx/html,readonly nginx:1.30.8-alpine
curl -s http://localhost:8080
```

```text
web
<h1>Edited on the host</h1>
```

nginx still serves the page. Try to change it from inside the container:

```sh
docker exec web sh -c "echo x > /usr/share/nginx/html/index.html"
```

```text
sh: can't create /usr/share/nginx/html/index.html: Read-only file system
```

The container cannot write, but you still can. Read-only applies to the container's side only; an edit on the host still shows up at once.

## Read-only with -v

With `-v`, add `ro` as the third field:

```sh
docker rm -f web
docker run -d --name web -p 8080:80 -v "$HOME"/site:/usr/share/nginx/html:ro nginx:1.30.8-alpine
docker inspect --format '{{json .Mounts}}' web
```

```text
web
[{"Type":"bind","Source":"/home/student/site","Destination":"/usr/share/nginx/html","Mode":"ro","RW":false,"Propagation":"rprivate"}]
```

`RW: false` is the field to check: it means read-only, whichever option you used. `Mode` shows `ro` here because `-v` stores the option text; with `--mount ...,readonly`, `Mode` is empty and `RW` is still `false`.

## Volumes can be read-only too

`:ro` and `readonly` work the same for named volumes. A typical use is one container that writes data and others that only read it:

```sh
docker volume create notes
docker run --rm -v notes:/data:ro alpine:3.24.4 touch /data/x
```

```text
notes
touch: /data/x: Read-only file system
```

The volume itself is not read-only. Only this one mount is. Another container that mounts `notes` without `ro` can still write.

![Diagram: the same host folder mounted twice: a read-write mount lets the container write, a read-only mount answers writes with Read-only file system](images/read-only-mount.svg)

You can now protect mounted files from a container. The last part helps you pick the right kind of mount.

## Common pitfalls

> [!WARNING]
> - The option is `ro` after the second colon in `-v`, and `readonly` (or `ro`) as its own field in `--mount`. `readonly=true` also works in `--mount`; `:readonly` in `-v` does not.
> - Read-only blocks the container, not the host. Anyone on the host can still change the files.
> - A program that must write somewhere, such as a log or cache folder, fails on a read-only mount. Give it a separate writable mount for that folder.
