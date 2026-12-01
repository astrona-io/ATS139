# Serve A Site From The Host And Collect A Report

You are logged in as `student`, who can run `docker` without `sudo`. A draft web page is in `/home/student/site-139-0201/index.html`. The images `nginx:1.30.8-alpine` and `busybox:1.37.0` are already pulled.

1. Change `/home/student/site-139-0201/index.html` on the host so the page contains the text `updated-139-0201`.
2. Run a container named `web-139-0201` from `nginx:1.30.8-alpine` in the background. Publish container port `80` on host port `8139`, and bind-mount `/home/student/site-139-0201` at `/usr/share/nginx/html` read-only.
3. Run a container named `export-139-0201` from `busybox:1.37.0` with a writable bind mount of `/home/student/export-139-0201` at `/out`. The container writes the file `/out/report.txt` holding only the line `export-139-0201`, then exits.

You are done when `curl -s http://localhost:8139` prints a page containing `updated-139-0201`, nginx cannot write to `/usr/share/nginx/html`, and `/home/student/export-139-0201/report.txt` on the host holds `export-139-0201`.

Use bind mounts, not named volumes. Keep the container `export-139-0201` after it exits.
