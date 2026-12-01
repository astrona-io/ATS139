# Serve A Site From The Host And Collect A Report — Solution

You solve this lab with two bind mounts: a read-only one that serves the host's page, and a writable one that brings a file from a container back to the host. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

```sh
cat ~/site-139-0201/index.html
docker ps -a
```

```text
<h1>draft-139-0201</h1>
CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES
```

## Step 2: update the page and serve it read-only (checks `site-served` and `site-read-only`)

Edit the page on the host, then mount its folder into nginx with `readonly`:

```sh
echo "<h1>updated-139-0201</h1>" > ~/site-139-0201/index.html
docker run -d --name web-139-0201 -p 8139:80 --mount type=bind,source=/home/student/site-139-0201,target=/usr/share/nginx/html,readonly nginx:1.30.8-alpine
```

Docker prints the long ID of the new container. Ask nginx for the page, and check the mount:

```sh
curl -s http://localhost:8139
docker inspect --format '{{json .Mounts}}' web-139-0201
```

```text
<h1>updated-139-0201</h1>
[{"Type":"bind","Source":"/home/student/site-139-0201","Destination":"/usr/share/nginx/html","Mode":"","RW":false,"Propagation":"rprivate"}]
```

`"RW":false` shows the mount is read-only. Prove it from inside the container:

```sh
docker exec web-139-0201 touch /usr/share/nginx/html/x
```

```text
touch: /usr/share/nginx/html/x: Read-only file system
```

`-v /home/student/site-139-0201:/usr/share/nginx/html:ro` gives the same mount.

## Step 3: collect the report (check `export-written`)

Create the host folder first, so it belongs to `student` and `--mount` finds it:

```sh
mkdir -p ~/export-139-0201
docker run --name export-139-0201 --mount type=bind,source=/home/student/export-139-0201,target=/out busybox:1.37.0 sh -c "echo export-139-0201 > /out/report.txt"
cat ~/export-139-0201/report.txt
docker inspect --format '{{json .Mounts}}' export-139-0201
```

```text
export-139-0201
[{"Type":"bind","Source":"/home/student/export-139-0201","Destination":"/out","Mode":"","RW":true,"Propagation":"rprivate"}]
```

The container has exited, and the file stays on the host.

## Step 4: submit

Watch `astrona submit --watch` until every check is green, then stop it with Ctrl+C and grade for real:

```sh
astrona submit
```

`astrona submit` records the result and ends the attempt.
