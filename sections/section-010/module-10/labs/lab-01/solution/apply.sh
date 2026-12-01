#!/usr/bin/env bash
# Reference solution. It runs the learner's commands as the student user
# (as_student), so files and containers look as if the learner made them.
set -euo pipefail
[[ "$(cat /etc/astrona-lab-name 2>/dev/null)" == "ats-139-lab-010-01-01" ]] || { echo 'Refusing to run outside the lab VM ats-139-lab-010-01-01' >&2; exit 1; }
source "$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/bootstrap/helpers.sh"
as_student docker volume create notes-139-0101
as_student docker run --name writer-139-0101 -v notes-139-0101:/data alpine:3.24.4 sh -c 'echo kept-139-0101 > /data/note.txt'
as_student docker rm writer-139-0101
as_student docker run -d --name reader-139-0101 --mount type=volume,source=notes-139-0101,target=/notes busybox:1.37.0 sleep infinity
as_student docker volume rm scratch-139-0101
