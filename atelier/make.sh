#!/bin/bash
# Usage, depuis le dossier de travail : ./make.sh NOM NB_IMAGES SORTIE.mp4
# Il faut NOM.html (dessin), NOM.wav (son), lib.js et render.py dans ce dossier. 30 images par seconde.
set -e; n=$1; f=$2; o=$3; h=$((f/2))
python3 render.py $n go 0 $h ${n}_a.mp4 & python3 render.py $n go $h $f ${n}_b.mp4 & wait
printf "file '${n}_a.mp4'\nfile '${n}_b.mp4'\n" > $n.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $n.txt -c copy ${n}_v.mp4
ffmpeg -y -loglevel error -i ${n}_v.mp4 -i $n.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.2:LRA=9,aresample=44100 -c:a aac -b:a 192k -shortest -movflags +faststart tmp_$o && mv tmp_$o $o
