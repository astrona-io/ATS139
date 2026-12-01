---
title: Common Mistakes
order: 2
summary: What the checks reject and how to fix it.
---

# Common Mistakes

**`~` inside `--mount`.** `source=~/site-139-0201` is not expanded by the shell, and Docker answers `invalid mount path: '~/site-139-0201' mount path must be absolute`. Write `/home/student/site-139-0201` or `"$HOME"/site-139-0201`.

**`-v site-139-0201:/usr/share/nginx/html`.** Without a leading `/`, Docker creates a named volume called `site-139-0201` filled with nginx's default page. The check `site-read-only` wants a bind mount of the host folder.

**Forgetting `readonly`.** The page is served, but the check `site-read-only` fails because `docker inspect` shows the mount with `"RW":true`. Remove the container with `docker rm -f web-139-0201` and run it again with `readonly` or `:ro`.

**`:readonly` in `-v`.** Docker answers `invalid mode: readonly`. The `-v` option is `ro`; `readonly` belongs in `--mount`.

**Port 8139 not published.** Without `-p 8139:80`, `curl http://localhost:8139` gets no answer and `site-served` fails.

**Running the export container with `--rm`.** The file is written, but the container is gone and the check `export-written` cannot read its mount. Run it again without `--rm`.

**`report.txt` owned by root is fine.** busybox writes as `root`, so the file belongs to `root` on the host. The check reads it as root; you do not need to change the owner.
