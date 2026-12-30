#!/usr/bin/env bash
# Runs the tutorials in a machine of their own, a container with its own
# Docker, so they share no name, volume or image with anything outside.
#
#   e2e/in_docker.sh <directory for the logs> [arguments of run.py]
#
# It tests the committed HEAD of this repository. It needs Docker.
set -euo pipefail

here=$(cd "$(dirname "$0")/.." && pwd)
logs=$1
shift
box=splent-e2e-$$
home=/home/reader

trap 'docker rm --force --volumes "$box" > /dev/null 2>&1 || true' EXIT
docker run --detach --privileged --name "$box" docker:dind > /dev/null
docker exec "$box" apk add --quiet python3 git bash make openssh-client curl coreutils
docker exec "$box" timeout 90 sh -c 'until docker info > /dev/null 2>&1; do sleep 1; done'
docker exec "$box" sh -c 'adduser -D -u 1000 -s /bin/bash reader && chmod 666 /var/run/docker.sock'

git -C "$here" archive --prefix=splent_docs/ HEAD |
  docker exec --interactive "$box" tar -x -C "$home"
# This reader has no SSH key, so the clones it sees go over HTTPS.
docker exec "$box" sed -i \
  '/cloned successfully/s#ssh://git@git.splent.io:443/#https://git.splent.io/#' \
  "$home/splent_docs/tutorials/first-product.md"
docker exec "$box" chown -R reader: "$home"

as_reader=(docker exec --user reader --env HOME="$home" --workdir "$home/splent_docs" "$box")
"${as_reader[@]}" git config --global user.name "Tutorial Reader"
"${as_reader[@]}" git config --global user.email reader@example.com

code=0
"${as_reader[@]}" python3 -u e2e/run.py --root "$home/run" "$@" || code=$?
mkdir -p "$logs"
docker cp --quiet "$box:$home/run/logs/." "$logs" || true
exit "$code"
