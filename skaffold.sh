#!/usr/bin/env bash

set -e

language="${1:?Please provide target language as first argument}"
path="${2:?Please provide target path as second argument}"

case $language in
  go)
    mkdir -p "$(dirname "${path}")"
    mkdir "${path}"
    cp 'template/main.go' "${path}/main.go"
    cp 'template/main_test.go' "${path}/main_test.go"
    sed --in-place "s,template,$path,g" "${path}/main.go"
    git add -A "${path}"
    ;;
  python)
    if [[ $path =~ ^([0-9]{4})/([0-9]{1,2})$ ]]; then
      path="y${BASH_REMATCH[1]}/d$(printf %02d "$((10#${BASH_REMATCH[2]}))")"
    fi
    mkdir -p "$(dirname "${path}")"
    mkdir "${path}"
    touch "$(dirname "${path}")/__init__.py" "${path}/__init__.py"
    cp 'template/solution.py' "${path}/solution.py"
    cp 'template/solution_test.py' "${path}/solution_test.py"
    git add "$(dirname "${path}")/__init__.py"
    ;;
  *)
    echo "Unsupported language: ${language}"
    exit 1
    ;;
esac

cp 'template/example.txt' "${path}"/example.txt
cp 'template/puzzle.txt' "${path}"/puzzle.txt
git add -A "${path}"