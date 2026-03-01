# Running Clyvia App on Android Emulator

This guide will help you run your React web app in an Android emulator.

## Prerequisites

1. **Android Studio** installed with Android SDK
2. **Android Emulator** set up and running
3. **Node.js** and npm installed

## Method 1: Access via Network IP (Recommended)

### Step 1: Start Your Development Server

First, make sure your Vite dev server is configured to accept network connections. Your `vite.config.ts` should have:

```typescript
server: {
  host: "0.0.0.0", // or "::" for IPv6
  port: 8080,
}
```

Start the dev server:
```bash
npm run dev
```

The server should show something like:
```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:8080/
  ➜  Network: http://192.168.x.x:8080/
```

### Step 2: Find Your Computer's IP Address

**On Windows:**
```powershell
ipconfig
```
Look for "IPv4 Address" under your active network adapter (usually something like `192.168.1.x` or `10.0.2.x`)

**On Mac/Linux:**
```bash
ifconfig | grep "inet "
```
or
```bash
ip addr show
```

### Step 3: Configure Android Emulator Network

The Android emulator uses a special IP address to access your host machine:
- **10.0.2.2** - This is the special IP that the Android emulator uses to refer to your host machine's localhost

### Step 4: Access from Android Emulator

1. **Start your Android Emulator** (from Android Studio)
2. **Open Chrome browser** in the emulator
3. **Navigate to**: `http://10.0.2.2:8080`

**Note**: If `10.0.2.2` doesn't work, try using your actual local network IP (e.g., `http://192.168.1.100:8080`)

## Method 2: Using ADB Port Forwarding

If Method 1 doesn't work, you can use ADB to forward the port:

```bash
# Forward port 8080 from emulator to your local machine
adb reverse tcp:8080 tcp:8080
```

Then access: `http://localhost:8080` in the emulator's browser.

## Method 3: Access via Network IP (Same Network)

1. Make sure your dev server is running and accessible on your network
2. Find your computer's local IP (as shown in Step 2)
3. In the Android emulator browser, navigate to: `http://YOUR_IP:8080`

**Example**: If your IP is `192.168.1.100`, use `http://192.168.1.100:8080`

## Troubleshooting

### Issue: "Connection Refused" or "Can't Reach Page"

**Solutions:**
1. **Check firewall**: Make sure Windows Firewall allows connections on port 8080
2. **Verify server is running**: Check that `npm run dev` is still running
3. **Check Vite config**: Ensure `host: "0.0.0.0"` is set in `vite.config.ts`
4. **Try different IP**: 
   - Try `10.0.2.2:8080` (emulator's special IP)
   - Try your actual network IP
   - Try `localhost:8080` with ADB port forwarding

### Issue: Camera Not Working

The camera in Android emulator may not work properly. For testing camera features:
- Use a physical Android device connected via USB
- Enable USB debugging
- Access the app via your network IP

### Issue: Backend API Not Accessible

If you're also running the FastAPI backend:
1. Start the backend: `cd backend && uvicorn main:app --reload --host 0.0.0.0`
2. In your frontend code, update the API URL to use `10.0.2.2:8000` instead of `localhost:8000`
3. Or use ADB port forwarding: `adb reverse tcp:8000 tcp:8000`

## Quick Start Commands

```bash
# Terminal 1: Start frontend
npm run dev

# Terminal 2: Start backend (if needed)
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0

# Terminal 3: Forward ports (optional)
adb reverse tcp:8080 tcp:8080
adb reverse tcp:8000 tcp:8000

# Then in Android emulator browser:
# http://10.0.2.2:8080
```

## Testing on Physical Android Device

If you want to test on a real Android device:

1. Connect device via USB
2. Enable USB debugging
3. Find your computer's IP address on the same WiFi network
4. Access `http://YOUR_IP:8080` from the device's browser
5. Make sure both devices are on the same WiFi network

## Next Steps: Converting to Native App

If you want to create a native Android app instead of running in a browser, consider:

1. **Capacitor** - Wrap your React app as a native app
2. **React Native** - Rewrite using React Native (more work)
3. **PWA** - Make it a Progressive Web App (can be installed on Android)

Let me know if you'd like help setting up any of these options!


