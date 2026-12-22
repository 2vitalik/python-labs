#!/bin/sh
# On vv3, next to back.js and forth.js:  sudo sh data.sh python-labs|ods-labs back|forth [GO=1]
# Runs the script on the site's own base: the address comes from the site's env, so the password is in no command line.
[ -f "$2.js" ] && [ -f "/srv/$1/shared/env" ] || { sed -n 2p "$0"; exit 2; }
exec systemd-run -q --wait --pipe --collect -p "EnvironmentFile=/srv/$1/shared/env" -E "${3:-GO=0}" mongosh --nodb --quiet "$PWD/$2.js"
