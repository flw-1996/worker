#b main.c:442
r -l 0-7,20-27 --log-level user1,debug -- -p 7 > $APP_NAME.log 2>&1
#r -l 1,3,5,7,9,11,13 --log-level user1,debug --trace=mln --trace-dir=. --trace-bufsz=200M -- -p 1
# r -l 1,3,5,7,9,11,13 --log-level debug -- -p 1
# r -l 1,3,5,7,9,11,13 --trace=mln --trace-dir=. --trace-bufsz=200M -- -p 1
