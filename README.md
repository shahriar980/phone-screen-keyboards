# 📱 Phone Screen Keyboard

Use your Android phone as a full-screen Bluetooth keyboard for Windows.

## ⚙️ How it works
- The Android app connects to your PC over Bluetooth.
- A small Windows helper receives the keystrokes and types them into Windows.

## 🧱 Build Automation
This repository includes GitHub Actions that automatically build:
- ✅ **Android APK** (app-debug.apk)
- ✅ **Windows Helper EXE** (bt_keyboard_helper.exe)

### To trigger builds
1. Push this repo to GitHub.
2. Go to **Actions** tab → Run **Build Android APK** or **Build Windows Helper EXE**.

After the workflow completes:
- Click the **Artifacts** section to download:
  - `phone-screen-keyboard-apk` → Android app (.apk)
  - `phone-screen-keyboard-helper-windows` → Windows helper (.exe)

Enjoy your Phone Screen Keyboard! 🚀
