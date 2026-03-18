#!/usr/bin/env python3
import subprocess

def list_audio_devices():
    print("\n--- 🎤 Périphériques AUDIO (ALSA) ---")
    try:
        subprocess.run(['arecord', '-l'], check=True)
    except Exception:
        print("[!] Erreur lors de la détection audio (ALSA non trouvé ?)")

def list_video_devices():
    print("\n--- 📷 Périphériques VIDÉO (V4L2) ---")
    try:
        # Tente de lister les caméras USB ou intégrées
        subprocess.run(['v4l2-ctl', '--list-devices'], check=True)
    except Exception:
        # Alternative via ffmpeg si v4l2-utils n'est pas là
        print("[!] v4l2-utils non trouvé, tentative via FFmpeg...")
        subprocess.run(['ffmpeg', '-f', 'v4l2', '-list_devices', 'true', '-i', 'dummy'], stderr=subprocess.STDOUT)

if __name__ == "__main__":
    print("="*60)
    print("🔍 ENZO LIVE CLI - Diagnostic Matériel")
    print("="*60)
    list_audio_devices()
    list_video_devices()
    print("\n[!] Conseil: Si vous ne voyez aucun micro, branchez-en un ou activez-le dans votre OS.")
