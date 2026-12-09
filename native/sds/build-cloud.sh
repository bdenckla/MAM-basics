#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-only
# Run from the repository root; all outputs and caches stay under .novc.
set -eu
case "${1-}" in
  ""|--native-only) ;;
  *) echo "usage: sh native/sds/build-cloud.sh [--native-only]" >&2; exit 2 ;;
esac
[ "$#" -le 1 ] || exit 2
python=${PYTHON:-python3}
"$python" py/main_sds_yyjson.py fetch
if [ "${1-}" = --native-only ]; then
  exec make -f native/sds/Makefile PYTHON="$python"
fi
mkdir -p .novc/sds-deps .novc/sds-build/java
curl -fsSL https://repo.maven.apache.org/maven2/com/google/code/gson/gson/2.13.1/gson-2.13.1.jar -o .novc/sds-deps/gson-2.13.1.jar
curl -fsSL https://repo.maven.apache.org/maven2/com/google/errorprone/error_prone_annotations/2.38.0/error_prone_annotations-2.38.0.jar -o .novc/sds-deps/error_prone_annotations-2.38.0.jar
classpath=.novc/sds-deps/gson-2.13.1.jar:.novc/sds-deps/error_prone_annotations-2.38.0.jar
if [ -n "${SDS_JAVA_HOME-}" ]; then
  "$SDS_JAVA_HOME/bin/javac" --release 21 -Xlint:all -Werror -cp "$classpath" -d .novc/sds-build/java java/org/mam/sds/*.java
else
  java -m jdk.compiler/com.sun.tools.javac.Main --release 21 -Xlint:all -Werror -cp "$classpath" -d .novc/sds-build/java java/org/mam/sds/*.java
fi
make -f native/sds/Makefile PYTHON="$python"
npm install --prefix .novc/sds-deps/typescript --cache .novc/sds-deps/npm-cache --no-audit --no-fund typescript@5.9.3 @types/node@24.19.4
.novc/sds-deps/typescript/node_modules/.bin/tsc --strict --module NodeNext --moduleResolution NodeNext --target ES2022 --types node --typeRoots .novc/sds-deps/typescript/node_modules/@types --outDir .novc/sds-build/typescript js/sds-consumer.mts
cp js/sds.mjs .novc/sds-build/typescript/sds.mjs
