#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ANTLR_JAR="$SCRIPT_DIR/../antlr-4.13.2-complete.jar"

PYTHON=python3
"$PYTHON" -c "" 2>/dev/null || PYTHON=python

cd "$SCRIPT_DIR"
"$PYTHON" transformGrammar.py
echo "Generating lexer and parser"
java -jar "$ANTLR_JAR" -Dlanguage=Python3 -visitor *.g4
echo "Done!"
