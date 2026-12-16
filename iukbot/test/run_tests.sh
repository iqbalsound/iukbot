#!/bin/bash

iukbot_dir="$( realpath "$(dirname "$(dirname "${BASH_SOURCE[0]}")")")"
echo -e "[+] IUKBOT dir: $iukbot_dir\n"

echo "[+] Checking code formatting with ruff"
echo "======================================="
ruff format "$iukbot_dir" || exit 1
echo

echo "[+] Linting with ruff"
echo "======================="
ruff check "$iukbot_dir" || exit 1
echo

if [ "${1}x" != "x" ] ; then
  MODULES=`echo ${1} | sed -e 's/,/ /g'`
  for MODULE in ${MODULES} ; do
    echo "[+] Testing ${MODULE} with pytest"
    pytest --exitfirst --disable-warnings --log-cli-level=ERROR "$iukbot_dir" --cov=iukbot/test/test_step_2/test_cli.py --cov-report="term-missing" --cov-config="$iukbot_dir/test/coverage.cfg" -k ${MODULE}
  done
else
  echo "[+] Testing all modules with pytest"
  pytest --exitfirst --disable-warnings --log-cli-level=ERROR "$iukbot_dir" --cov=iukbot/test/test_step_2/test_cli.py --cov-report="term-missing" --cov-config="$iukbot_dir/test/coverage.cfg"
fi
