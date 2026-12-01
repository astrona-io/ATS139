#!/usr/bin/env bash
# Reference solution. It runs the learner's commands as the student user
# (as_student), so files and containers look as if the learner made them.
set -euo pipefail
[[ "$(cat /etc/astrona-lab-name 2>/dev/null)" == "ats-139-lab-010-02-01" ]] || { echo 'Refusing to run outside the lab VM ats-139-lab-010-02-01' >&2; exit 1; }
source "$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/bootstrap/helpers.sh"
as_student sh -c 'echo "<h1>updated-139-0201</h1>" > site-139-0201/index.html'
as_student docker run -d --name web-139-0201 -p 8139:80 --mount type=bind,source=/home/student/site-139-0201,target=/usr/share/nginx/html,readonly nginx:1.30.8-alpine
as_student mkdir -p export-139-0201
as_student docker run --name export-139-0201 --mount type=bind,source=/home/student/export-139-0201,target=/out busybox:1.37.0 sh -c 'echo export-139-0201 > /out/report.txt'
