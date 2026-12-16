#!/data/data/com.termux/files/usr/bin/bash
echo "=== Установка дистрибутива OnyxOS Freebird 0.1.2 ==="
pkg update -y && pkg upgrade -y
pkg install x11-repo -y
pkg install termux-x11-nightly xfce4 xfce4-terminal thunar python python-tkinter pulseaudio synaptic neofetch -y

cp start-onyx.sh onyx_boot.py onyx_game_creator.py ~/
chmod +x ~/start-onyx.sh

mkdir -p ~/.local/share/applications
cat << 'DESKTOP' > ~/.local/share/applications/onyx-game-creator.desktop
[Desktop Entry]
Name=Onyx Game Creator
Comment=Создатель игр для OnyxOS Freebird
Exec=python3 /data/data/com.termux/files/home/onyx_game_creator.py
Icon=applications-games
Terminal=false
Type=Application
Categories=Development;Game;
DESKTOP

echo "=== Установка завершена! Откройте Termux:X11 и введите: ~/start-onyx.sh ==="
