# Keep The Notes Of A Service In A Named Volume

You are logged in as `student`, who can run `docker` without `sudo`. A notes service will store its data in a named volume, and an old volume is left over from a test. The images `alpine:3.24.4` and `busybox:1.37.0` are already pulled.

1. Create a named volume `notes-139-0101` with the `local` driver.
2. Run a container named `writer-139-0101` from `alpine:3.24.4` with the volume mounted at `/data`, and write the file `/data/note.txt` holding only the line `kept-139-0101`. Then remove the container `writer-139-0101`.
3. Run a container named `reader-139-0101` from `busybox:1.37.0` in the background that keeps running (for example with `sleep infinity`), with the volume `notes-139-0101` mounted at `/notes`.
4. Remove the unused volume `scratch-139-0101`.

You are done when `docker exec reader-139-0101 cat /notes/note.txt` prints `kept-139-0101`, the container `writer-139-0101` no longer exists, and `docker volume ls` no longer shows `scratch-139-0101`.

Do not use a bind mount for the notes, and do not remove any other volume.
