#!/bin/sh
folder=/usr/share/prong
exec java -cp "${folder}/prong.jar:${folder}/core.jar" prong "$@"
