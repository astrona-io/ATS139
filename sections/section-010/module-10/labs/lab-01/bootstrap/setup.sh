#!/usr/bin/env bash
# Starting state of ats-139-lab-010-01-01. vm/install.sh runs this file inside the lab VM
# as the VM administrator user, from /opt/astrona-lab.
set -euo pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/helpers.sh"
prepare_vm
install_docker
preload alpine:3.24.4 busybox:1.37.0
# An old, unused volume that the learner must remove.
sudo docker volume create scratch-139-0101 >/dev/null
