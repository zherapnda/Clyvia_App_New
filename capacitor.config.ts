import type { CapacitorConfig } from '@capacitor/cli';

const config: CapacitorConfig = {
  appId: 'com.clyvia.app',
  appName: 'Clyvia',
  webDir: 'dist',
  server: {
    androidScheme: 'https'
  },
  plugins: {
    Camera: {
      permissions: {
        camera: 'This app needs access to your camera to scan food items.',
        photos: 'This app needs access to your photos to upload images.'
      }
    }
  }
};

export default config;
