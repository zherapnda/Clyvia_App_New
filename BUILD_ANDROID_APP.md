# Building Clyvia as a Native Android App

This guide will help you build and install Clyvia as a standalone Android app (APK) on your phone.

## Prerequisites

1. **Android Studio** installed
2. **Java JDK 11 or higher** installed
3. **Android SDK** installed (comes with Android Studio)
4. **Node.js** and npm installed

## Step 1: Build Your Web App

First, build your React app for production:

```bash
npm run build
```

This creates the `dist` folder with your optimized app.

## Step 2: Sync with Capacitor

Sync your web build with the Android project:

```bash
npm run cap:sync
```

This copies your `dist` folder to the Android project.

## Step 3: Open in Android Studio

Open the Android project in Android Studio:

```bash
npm run cap:android
```

Or manually:
1. Open Android Studio
2. Click "Open an Existing Project"
3. Navigate to `Clyvia_App/android` folder
4. Click "OK"

## Step 4: Build APK in Android Studio

### Option A: Debug APK (For Testing)

1. In Android Studio, wait for Gradle sync to complete
2. Go to **Build** → **Build Bundle(s) / APK(s)** → **Build APK(s)**
3. Wait for the build to complete
4. Click **locate** in the notification to find your APK
5. The APK will be at: `android/app/build/outputs/apk/debug/app-debug.apk`

### Option B: Release APK (For Distribution)

1. **Generate a keystore** (first time only):
   ```bash
   keytool -genkey -v -keystore clyvia-release-key.jks -keyalg RSA -keysize 2048 -validity 10000 -alias clyvia
   ```
   - Remember the password you set!

2. **Create signing config**:
   - In Android Studio, go to `android/app/build.gradle`
   - Add signing config (see below)

3. **Build Release APK**:
   - Go to **Build** → **Generate Signed Bundle / APK**
   - Select **APK**
   - Choose your keystore file
   - Enter password
   - Select release build variant
   - Click **Finish**

## Step 5: Install APK on Your Phone

### Method 1: Direct Transfer

1. Copy the APK file to your phone (via USB, email, or cloud storage)
2. On your phone, enable **"Install from Unknown Sources"** in Settings
3. Open the APK file on your phone
4. Tap **Install**

### Method 2: ADB Install (USB Debugging)

1. Connect your phone via USB
2. Enable USB debugging on your phone
3. Run:
   ```bash
   adb install android/app/build/outputs/apk/debug/app-debug.apk
   ```

### Method 3: Android Studio Direct Install

1. Connect your phone via USB
2. Enable USB debugging
3. In Android Studio, click the **Run** button (green play icon)
4. Select your device
5. The app will install and launch automatically

## Quick Build Commands

```bash
# Build web app and sync with Android
npm run cap:build

# Open Android Studio
npm run cap:android

# Or manually sync
npm run cap:sync
```

## Updating the App

After making changes to your React app:

1. **Rebuild the web app**:
   ```bash
   npm run build
   ```

2. **Sync with Android**:
   ```bash
   npm run cap:sync
   ```

3. **Rebuild APK** in Android Studio

## Troubleshooting

### Issue: "Gradle sync failed"

**Solution:**
- Make sure you have Android SDK installed
- Check that Java JDK is properly configured
- In Android Studio: **File** → **Invalidate Caches / Restart**

### Issue: "Build failed" or "SDK not found"

**Solution:**
- Open Android Studio
- Go to **Tools** → **SDK Manager**
- Install Android SDK Platform 33 or higher
- Install Android SDK Build-Tools

### Issue: Camera not working

**Solution:**
- Make sure you've granted camera permissions
- Check `android/app/src/main/AndroidManifest.xml` has camera permissions
- Test on a real device (emulator camera may not work)

### Issue: App crashes on launch

**Solution:**
- Check Android Studio's Logcat for error messages
- Make sure you ran `npm run build` before syncing
- Verify `dist` folder exists and has content

## Adding Signing Config (For Release APK)

Edit `android/app/build.gradle` and add:

```gradle
android {
    ...
    signingConfigs {
        release {
            storeFile file('../../clyvia-release-key.jks')
            storePassword 'YOUR_STORE_PASSWORD'
            keyAlias 'clyvia'
            keyPassword 'YOUR_KEY_PASSWORD'
        }
    }
    buildTypes {
        release {
            signingConfig signingConfigs.release
            ...
        }
    }
}
```

## App Permissions

The app requires these permissions (already configured):
- **Camera**: For scanning food items
- **Internet**: For API calls (if using backend)
- **Storage**: For saving images

These are automatically added by Capacitor Camera plugin.

## Distribution

### For Testing
- Use debug APK (no signing needed)
- Share via USB, email, or cloud storage

### For Production
- Use signed release APK
- Upload to Google Play Store (requires developer account)
- Or distribute via direct download

## Next Steps

1. **Test on real device**: Always test on a physical Android device
2. **Add app icon**: Update `android/app/src/main/res/` with your app icon
3. **Configure app name**: Already set to "Clyvia" in `capacitor.config.ts`
4. **Set version**: Update version in `package.json` and `android/app/build.gradle`

## Notes

- The app works **offline** (no localhost needed) once installed
- Camera uses native Android camera (better than web camera)
- All your React code runs inside a WebView
- Performance is native-like for most operations

---

**Need help?** Check the [Capacitor Documentation](https://capacitorjs.com/docs) or Android Studio's built-in help.


