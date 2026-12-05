# Android APK Security Basics

Android apps are distributed as `.apk` files (essentially ZIP archives containing compiled DEX bytecode, native `.so` libraries, `AndroidManifest.xml`, and resources).

---

## 1. Essential Toolkit
- **ADB (Android Debug Bridge)**: Communicate with emulators or rooted test devices:
  ```bash
  adb devices
  adb shell
  adb logcat | grep -i "token\|password"     # Check for sensitive data leaked to system logs
  adb install target.apk
  ```
- **APKTool**: Unpack resources and decode `AndroidManifest.xml` into readable XML:
  ```bash
  apktool d target.apk -o unpacked/
  ```
- **JADX-GUI**: Decompile `.dex` files back into readable Java/Kotlin source code.
- **MobSF (Mobile Security Framework)**: Automated static & dynamic analyzer for APK/IPA.
- **Frida & Objection**: Dynamic instrumentation to hook Java/native functions at runtime (e.g., bypassing SSL Pinning or Root Detection during authorized pentests).

---

## 2. Core Security Checklist
- **`AndroidManifest.xml`**:
  - `android:debuggable="true"` (must be `false` in release builds).
  - `android:allowBackup="true"` (allows `adb backup` extraction of app data).
  - **Exported Components** (`android:exported="true"`): Check if Activities, Services, BroadcastReceivers, or ContentProviders can be invoked by malicious third-party apps without permissions.
- **Hardcoded Secrets**: Search decompiled code for `AIza` (Google API), `AWS`, private keys, or staging endpoints.
- **Insecure Local Storage**: Check `/data/data/<package>/shared_prefs/` and `databases/` for plaintext tokens (use Android Keystore / `EncryptedSharedPreferences`).
