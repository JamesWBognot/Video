# st.sh "t1,t2,.." [cols] : look at a few moments
cd /home/user/max; python3 ${EP:-ep2}.py stills $1 || exit 1; rm -rf /tmp/q; node film.js /tmp/q.json /tmp/q; ffmpeg -v error -y -pattern_type glob -i '/tmp/q/*.jpg' -vf scale=330:-1,tile=${2:-6}x${3:-3} -frames:v 1 /tmp/ck.jpg
