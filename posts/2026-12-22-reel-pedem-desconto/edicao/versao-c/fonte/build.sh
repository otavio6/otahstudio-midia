set -e
export NODE_PATH=$(npm root -g); rm -rf ov$1; node rend.js $1 $2 ov$1; python3 rgba.py ov$1; python3 monta.py $1
ffmpeg -v error -y -t 15 -i final$1.mp4 -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 192k desconto_$1.mp4
