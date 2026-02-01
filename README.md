# R1 Stream Deck

Control your PC shortcuts directly from your Rabbit R1 (or any mobile browser). This project creates a real-time, context-aware "Stream Deck" experience using a lightweight Python server and a Firebase cloud relay.

![R1 Deck Preview](https://github.com/user-attachments/assets/placeholder.png)

## Features
*   **Context Aware**: Automatically detects the active window on your PC (e.g., Chrome, Photoshop, Spotify) and shows relevant buttons.
*   **Zero-Latency**: Uses optimized HTTP streaming for instant button response.
*   **Auto-Discovery**: "Scan" button automatically finds shortcuts in your program's menus.
*   **Cloud Relay**: Works across networks (no local IP/port forwarding needed) using secure Firebase connection.
*   **Customizable**: Create your own layouts and color schemes.

## Architecture
1.  **PC Server**: Python app runs on your computer. It listens to Firebase for commands and simulates keystrokes.
2.  **R1 App**: Web app (HTML/JS) runs on your R1/Phone. It sends commands to Firebase.
3.  **Firebase Realtime Database**: Acts as the high-speed bridge between the two.

## Setup Guide

### 1. Firebase Setup (The Bridge)
This project uses Firebase (Free Tier) to connect devices securey.
1.  Go to [Firebase Console](https://console.firebase.google.com/) and create a new project.
2.  **Realtime Database**: Create a database (Start in **Test Mode** or set Rules to read/write: true).
3.  **Project Settings**: Go to General settings and copy your "web app" configuration (API Key, DatabaseURL, etc.).

### 2. PC Server (The Receiver)
1.  Install Python 3.x.
2.  Clone this repo.
3.  Install dependencies:
    ```bash
    cd r1-stream-deck-server
    pip install -r requirements.txt
    ```
4.  **Configuration**:
    *   Rename `firebase_config.example.py` to `firebase_config.py`.
    *   Paste your Firebase credentials inside.
5.  Run the server:
    ```bash
    python gui.py
    ```

### 3. R1 App (The Remote)
1.  **Configuration**:
    *   Go to `r1-stream-deck-app`.
    *   Rename `firebase-config.example.js` to `firebase-config.js`.
    *   Paste your Firebase credentials inside.
2.  **Hosting**:
    *   Host the `r1-stream-deck-app` folder on any HTTPS provider (Netlify, Vercel, or GitHub Pages works great).
    *   **Note**: Rabbit R1 requires an HTTPS URL to load web apps via QR code.

## Usage
1.  Start the PC Server (`python gui.py`). You will see a **Session ID** (e.g., `A1B2`).
2.  Open your hosted R1 App URL (or scan QR code).
3.  Enter the **Session ID**.
4.  **Scan Mode**:
    *   Select a profile in the PC GUI (e.g., "Notepad").
    *   Click "🔍 Scan".
    *   Quickly click on the Notepad window.
    *   The app will automatically find shortcuts like "Save (Ctrl+S)" and add them!

## License
MIT License. Free to use and modify.
