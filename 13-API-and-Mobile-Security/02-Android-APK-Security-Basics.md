# Android APK Security Basics

## Essential Tools
- **ADB (Android Debug Bridge)**: `adb devices`, `adb shell`, `adb logcat`, `adb pull /data/app/...`
- **APKTool**: Decompile resources & `AndroidManifest.xml` (`apktool d app.apk`)
- **JADX / JADX-GUI**: Decompile DEX bytecode into readable Java/Kotlin source.
- **Frida & Objection**: Dynamic instrumentation to bypass SSL pinning or root detection in authorized tests.

## Common Android Security Checks
- Inspect `AndroidManifest.xml` for `android:debuggable="true"`, `android:allowBackup="true"`, and exported Activities/Services/BroadcastReceivers.
- Search decompiled code for hardcoded API keys, secrets, or insecure HTTP endpoints.
- Verify Certificate Pinning & encrypted local storage (`EncryptedSharedPreferences` instead of plaintext XML/SQLite).
