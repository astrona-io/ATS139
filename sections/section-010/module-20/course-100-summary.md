# Summary

A bind mount puts a host folder at a path in the container. Both sides see the same files, so an edit on the host shows up in the container at once. Mount one with `--mount type=bind,source=<absolute host path>,target=<path>` or with `-v <absolute host path>:<path>`. The mount hides whatever the image had at that path, and an empty host folder gives an empty path.

When the host folder is missing, `--mount` fails with "bind source path does not exist", while `-v` creates the folder, owned by `root`. Files a root process in the container writes into a bind mount also belong to `root` on the host.

Any mount can be read-only: add `:ro` as the third field of `-v`, or `readonly` to the `--mount` fields. The container then gets "Read-only file system" on every write, while the host can still change the files. Read-only applies to one mount, not to the volume or folder itself.

Choose a named volume for data a service owns, a bind mount for files you share with the host, and a `tmpfs` mount for scratch data that must stay in memory.

Key facts to remember:

- In `-v`, a first field starting with `/` is a bind mount; a plain name is a volume.
- `docker inspect --format '{{json .Mounts}}' <container>` shows `"Type":"bind"`, the `Source` folder and `"RW":false` for a read-only mount.
- Prefer `--mount` for bind mounts, so a wrong path fails instead of creating an empty folder.
- `tmpfs` data is gone when the container stops.

<!-- astrona:playground:destroy -->
