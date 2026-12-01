---
title: Common Mistakes
order: 2
summary: What the checks reject and how to fix it.
---

# Common Mistakes

**A typing mistake in the volume name.** `-v note-139-0101:/data` silently creates a second, empty volume. The check `note-kept` reads the file from `notes-139-0101` and does not find it. Remove the wrong volume and write the note again with the right name.

**The note holds more than one line.** `echo` writes one line. Writing the file twice with `>>` gives two lines, and the check `note-kept` fails. Write it again with `>`.

**The writer container still exists.** `docker run` without `--rm` keeps the stopped container. Remove it with `docker rm writer-139-0101`.

**The reader exits at once.** `docker run -d busybox:1.37.0` without a command runs `sh`, which exits right away with no terminal. Remove it with `docker rm reader-139-0101` and run it again with `sleep infinity`.

**`docker volume prune -a`.** It removes every unused volume. Before the reader runs, that includes `notes-139-0101` with the note. Remove only `scratch-139-0101` by name.
