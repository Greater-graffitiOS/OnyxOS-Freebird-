#!/data/data/com.termux/files/usr/bin/bash
killall -9 termux-x11 Xwayland pulseaudio 2>/dev/null

pulseaudio --start --load="module-native-protocol-tcp auth-ip-acl=127.0.0.1 auth-anonymous=1" --exit-idle-time=-1 &
termux-x11 :1 &
sleep 2
export DISPLAY=:1

python3 ~/onyx_boot.py
startxfce4 &
