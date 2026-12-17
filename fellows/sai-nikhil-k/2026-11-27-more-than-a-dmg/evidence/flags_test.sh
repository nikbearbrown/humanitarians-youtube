#!/bin/bash
# flags_test.sh — what "hardened runtime" does to a signature's flags, on a 1-line test program.
set -eu
D="$(mktemp -d)"; cd "$D"
printf 'int main(){return 0;}\n' > hello.c; clang -o plain hello.c; cp plain hardened
codesign -f -s - plain 2>/dev/null; codesign -f -s - -o runtime --timestamp=none hardened 2>/dev/null
echo "# $(date '+%Y-%m-%d %H:%M') · $(sw_vers -productVersion) · $(clang --version | head -1)"
for b in plain hardened; do echo "$b (codesign -s -$( [ $b = hardened ] && echo ' -o runtime')): $(codesign -dv $b 2>&1 | grep -o 'flags=[^ ]*')"; done
rm -rf "$D"
