#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
for suite in tests/*.cjs; do node "$suite"; done
