#!/usr/bin/env bash
# Starting state of ats-139-lab-010-02-01. vm/install.sh runs this file inside the lab VM
# as the VM administrator user, from /opt/astrona-lab.
set -euo pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/helpers.sh"
prepare_vm
install_docker
preload nginx:1.30.8-alpine busybox:1.37.0
# The draft page the learner must update and serve.
echo '<h1>draft-139-0201</h1>' | student_file site-139-0201/index.html
