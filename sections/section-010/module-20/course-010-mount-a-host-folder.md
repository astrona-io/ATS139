# Mount A Host Folder

A bind mount puts a folder of the host at a path in the container. It is not a copy: the container reads and writes the very same files you see on the host. Change a file on one side and the other side sees the change at once.

## Serve a folder from the host

Create a small web page in your home folder:

```sh
mkdir -p ~/site
echo "<h1>Hello from the host</h1>" > ~/site/index.html
```

Run nginx with that folder mounted where nginx looks for its pages. With `--mount`, `type=bind` makes it a bind mount, `source` is the host path and `target` is the path in the container:

```sh
docker run -d --name web -p 8080:80 --mount type=bind,source="$HOME"/site,target=/usr/share/nginx/html nginx:1.30.8-alpine
curl -s http://localhost:8080
```

```text
<h1>Hello from the host</h1>
```

The `source` of a bind mount must be an absolute path. `"$HOME"/site` expands to `/home/student/site`; a bare `~` is not expanded inside `--mount`, because it is not at the start of a word.

Now edit the file on the host, and ask nginx again:

```sh
echo "<h1>Edited on the host</h1>" > ~/site/index.html
curl -s http://localhost:8080
```

```text
<h1>Edited on the host</h1>
```

No restart, no rebuild. That is why bind mounts are popular during development: you edit source files with your own editor, and the program in the container sees them right away.

![Diagram: the host folder /home/student/site and the container path /usr/share/nginx/html point at the same files; an edit on the host shows up in the container](images/bind-mount.svg)

## The same mount with -v

With `-v`, a first field that starts with `/` is a host path, so Docker makes a bind mount:

```sh
docker rm -f web
docker run -d --name web -p 8080:80 -v "$HOME"/site:/usr/share/nginx/html nginx:1.30.8-alpine
docker inspect --format '{{json .Mounts}}' web
```

```text
web
[{"Type":"bind","Source":"/home/student/site","Destination":"/usr/share/nginx/html","Mode":"","RW":true,"Propagation":"rprivate"}]
```

`Type` is `bind` and `Source` is the host folder. Compare this with a volume, where `Type` is `volume` and `Name` holds the volume name.

## The mounted folder hides what the image had

A bind mount always covers the container path completely. The image's own files at that path are hidden while the mount is there. An empty host folder gives an empty path in the container:

```sh
mkdir ~/empty
docker run --rm -v "$HOME"/empty:/usr/share/nginx/html nginx:1.30.8-alpine ls -A /usr/share/nginx/html
```

The command prints nothing. A new, empty named volume would have been filled with nginx's default pages first; a bind mount never is.

## When the host folder does not exist

The two options behave differently when the source is missing. `--mount` refuses to start the container:

```sh
docker run --rm --mount type=bind,source="$HOME"/missing,target=/out alpine:3.24.4 true
```

```text
docker: Error response from daemon: invalid mount config for type "bind": bind source path does not exist: /home/student/missing

Run 'docker run --help' for more information
```

`-v` creates the missing folder on the host instead. The Docker daemon runs as `root`, so the new folder, and every file a root process in the container writes there, belongs to `root`:

```sh
docker run --rm -v "$HOME"/out:/out alpine:3.24.4 sh -c "echo report > /out/report.txt"
ls -ld ~/out; ls -l ~/out
```

```text
drwxr-xr-x 2 root root 4096 Dec  1 11:49 /home/student/out
total 4
-rw-r--r-- 1 root root 7 Dec  1 11:49 report.txt
```

`student` can read `report.txt` but cannot change or delete it. Create the folder yourself first, so it belongs to you, and prefer `--mount` so a typing mistake in the path fails loudly.

You can now share a host folder with a container. The next part stops the container from changing it.

## Common pitfalls

> [!WARNING]
> - A relative path such as `site:/data` in `-v` is not a bind mount. Without a leading `/` it is a volume called `site`.
> - `-v` silently creates a missing host folder, owned by `root`. A typing mistake then gives the container an empty folder instead of your files.
> - Files a container writes as `root` into a bind mount belong to `root` on the host as well.
