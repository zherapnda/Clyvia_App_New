# Quick Start: Build Android App

## Fastest Way to Get APK on Your Phone

### Step 1: Build and Sync (One Command)
```bash
npm run cap:build
```

### Step 2: Open Android Studio
```bash
npm run cap:android
```

### Step 3: Build APK
1. Wait for Android Studio to open and sync
2. Click **Build** → **Build Bundle(s) / APK(s)** → **Build APK(s)**
3. Wait for build (first time takes a few minutes)
4. Click **locate** in the notification
5. APK is at: `android/app/build/outputs/apk/debug/app-debug.apk`

### Step 4: Install on Phone
**Option A - USB:**
```bash
adb install android/app/build/outputs/apk/debug/app-debug.apk
```

**Option B - Transfer:**
1. Copy APK to phone (USB, email, etc.)
2. Enable "Install from Unknown Sources" in phone settings
3. Open APK file on phone
4. Tap Install

## That's It! 🎉

Your app is now installed and works **without localhost** - it's a real native app!

## After Making Changes

1. `npm run build` - Build your React app
2. `npm run cap:sync` - Sync to Android
3. Rebuild APK in Android Studio

## Need More Details?

See [BUILD_ANDROID_APP.md](BUILD_ANDROID_APP.md) for complete guide.


