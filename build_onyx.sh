#!/data/data/com.termux/files/usr/bin/bash

VERSION="0.1.1"
CODENAME="Freebird"
BRAND="EPS"
IMG_NAME="OnyxOS_${CODENAME}_${VERSION}_arm64.img"
ZIP_NAME="OnyxOS_${CODENAME}_${VERSION}_flashable.zip"

echo "[1/5] Создаём структуру разделов OnyxOS (87% Core / 9% Linux / 4% Android 1 UI)..."
mkdir -p rootfs/system/bin
mkdir -p rootfs/system/etc
mkdir -p rootfs/system/media
mkdir -p rootfs/system/app/OnyxLauncher
mkdir -p rootfs/onyx_core/kernel
mkdir -p rootfs/linux_env

echo "[2/5] Записываем системный паспорт (build.prop) в стиле Android 1.0..."
cat <<EOF > rootfs/system/build.prop
ro.build.display.id=OnyxOS ${CODENAME} ${VERSION}
ro.product.brand=${BRAND}
ro.product.model=EPS CyberDevice
ro.build.version.release=1.0-Onyx
ro.onyx.architecture=87_OnyxCore_9_Linux_4_Android
ro.onyx.ui.style=Android_1_Classic
EOF

echo "[3/5] Добавляем твой boot-экран и стартовый скрипт ядра..."
# Если у тебя уже есть файл bootanimation.zip, положи его в папку ~/OnyxOS_Freebird_ROM перед запуском
if [ -f "bootanimation.zip" ]; then
    cp bootanimation.zip rootfs/system/media/bootanimation.zip
    echo " -> Твой bootanimation.zip успешно вшит!"
else
    echo "EPS OnyxOS Freebird 0.1.1 Boot Screen" > rootfs/system/media/boot_logo.txt
fi

cat <<'EOF' > rootfs/system/bin/onyx_init
#!/system/bin/sh
echo "========================================="
echo "   EPS HARDWARE | OnyxOS Freebird 0.1.1  "
echo "   Core: 87% | Linux: 9% | Android: 4%   "
echo "========================================="
EOF
chmod 755 rootfs/system/bin/onyx_init

echo "[4/5] Собираем системный образ ${IMG_NAME}..."
dd if=/dev/zero of=${IMG_NAME} bs=1M count=128 status=none
mkfs.ext4 -F -L "onyx_system" -d rootfs ${IMG_NAME} > /dev/null 2>&1

echo "[5/5] Упаковываем прошивку в архив ${ZIP_NAME} для GitHub..."
mkdir -p flash_pkg/META-INF/com/google/android
cat <<EOF > flash_pkg/META-INF/com/google/android/updater-script
ui_print("Installing OnyxOS Freebird 0.1.1 by EPS...");
ui_print("Architecture: 87% Onyx Core / 9% Linux / 4% Android");
package_extract_file("${IMG_NAME}", "/dev/block/by-name/system");
ui_print("Done!");
EOF

cp ${IMG_NAME} flash_pkg/
cd flash_pkg && zip -r ../${ZIP_NAME} . > /dev/null && cd ..
rm -rf flash_pkg rootfs

echo "Готово! Файлы созданы:"
ls -lh ${IMG_NAME} ${ZIP_NAME}

