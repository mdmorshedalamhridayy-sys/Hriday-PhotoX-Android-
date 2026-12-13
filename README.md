# Hriday PhotoX Pro — Android starter

This is a **separate Android/Kivy starter**, not a direct conversion of the Windows PyQt5 application.

## Current Android features
- Branded app header and launcher icon using the Hriday PhotoX Pro logo
- Open common image files using the in-app file browser
- Brightness, contrast, and saturation adjustments
- Reset and JPEG export to the app's private storage

## Build APK using GitHub Actions from an Android phone
1. Extract this ZIP.
2. Create a GitHub repository named `Hriday-PhotoX-Android`.
3. Upload the extracted project files and folders to the repository root.
4. Open the **Actions** tab and enable workflows if GitHub asks.
5. Select **Build Hriday PhotoX Pro APK** and tap **Run workflow**.
6. When the run succeeds, open it and download artifact `Hriday-PhotoX-Pro-Android-APK`.
7. Extract the artifact ZIP and install the APK on an Android device.

The first build can take several minutes. The APK is built on GitHub's Ubuntu runner; Android cannot build this Windows EXE directly.

## Important limitations
This is an initial Android port, not the full desktop feature set. It does not yet include Photoshop-style layers, masks, RAW development, LUTs, curves, retouching, or full color grading. The image browser and storage permissions can behave differently across Android versions; test on a real device. A release APK should be signed before public distribution.
