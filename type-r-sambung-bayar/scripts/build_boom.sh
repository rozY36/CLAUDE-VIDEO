#!/bin/sh
# assets/sfx/boom.mp3: two bundled bass impacts layered, one pitched down. Run from the project folder.
cd assets/sfx && ffmpeg -v error -y -i impact-bass-1.mp3 -i impact-bass-2.mp3 -filter_complex "[0:a]aresample=44100,asetrate=44100*0.62,aresample=44100[a];[0:a]aresample=44100,atrim=0.04,asetpts=PTS-STARTPTS,adelay=20|20,volume=.7[b];[1:a]aresample=44100,volume=.8[c];[a][b][c]amix=3:normalize=0,alimiter=limit=0.95,afade=t=out:st=1.5:d=0.9,atrim=0:2.4" boom.mp3
