---
title: Why Each Step Works
order: 1
summary: Why the host edit shows up in nginx, what readonly changes, and how the report reaches the host.
---

# Why Each Step Works

**Editing on the host.** A bind mount is not a copy. nginx reads `/usr/share/nginx/html/index.html`, which is the very file in `/home/student/site-139-0201`. An edit before or after the container starts shows up in the next request.

**`readonly` on the site mount.** nginx only reads the pages. With a read-only mount, nothing in the container can change them, while you can still edit them on the host.

**`-p 8139:80`.** nginx listens on port 80 inside the container. The option forwards host port 8139 to it, so `curl http://localhost:8139` reaches nginx.

**Creating the export folder first.** With `--mount type=bind`, Docker refuses a missing source. With `-v`, Docker would create the folder as `root`, and `student` could not change the report later.

**A writable mount for the report.** The container writes `/out/report.txt`, which is the host file `/home/student/export-139-0201/report.txt`. It stays after the container exits, and would stay after `docker rm` too.
