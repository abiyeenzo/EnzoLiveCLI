#!/usr/bin/env python3
import os
import subprocess
import sys

# --- CONFIGURATION ---
DEVELOPER = "Abiye Gebresilassie Enzo Emmanuel"
GITHUB = "https://github.com/abiyeenzo"
INSTAGRAM = "https://instagram.com/abiye_enzo"

def print_header():
    print("="*60)
    print(f"       🎥 ENZO LIVE CLI - YouTube Streamer")
    print(f"       Developed by: {DEVELOPER}")
    print(f"       GitHub: {GITHUB}")
    print(f"       Instagram: {INSTAGRAM}")
    print("="*60)

def start_stream(stream_key, mode, source=None):
    # YouTube RTMP URL
    rtmp_url = f"rtmp://a.rtmp.youtube.com/live2/{stream_key}"

    # Base FFmpeg command
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'info']

    if mode == "1": # Capture d'écran (X11)
        print("[!] Mode: Capture d'écran (X11)")
        cmd += [
            '-f', 'x11grab', '-s', '1280x720', '-r', '25', '-i', ':0.0',
            '-f', 'alsa', '-i', 'default'
        ]
    elif mode == "2": # Fichier Vidéo
        print(f"[!] Mode: Fichier Vidéo ({source})")
        if not os.path.exists(source):
            print(f"[X] Erreur : Le fichier '{source}' n'existe pas.")
            return
        # -re : Lire le fichier en temps réel (crucial pour le live)
        # -stream_loop -1 : Boucler la vidéo à l'infini
        cmd += ['-re', '-stream_loop', '-1', '-i', source]

    # Encodage optimisé pour 2Go RAM / Low CPU
    cmd += [
        '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '2500k',
        '-maxrate', '3000k', '-bufsize', '6000k', '-pix_fmt', 'yuv420p',
        '-g', '50', '-c:a', 'aac', '-b:a', '128k', '-ar', '44100',
        '-f', 'flv', rtmp_url
    ]

    print("\n[!] Connexion à YouTube... Appuyez sur Ctrl+C pour arrêter.")
    try:
        subprocess.run(cmd, check=True)
    except KeyboardInterrupt:
        print("\n[X] Live arrêté proprement par l'utilisateur.")
    except Exception as e:
        print(f"\n[!] Erreur FFmpeg : {e}")

if __name__ == "__main__":
    print_header()
    
    # 1. Choix du mode
    print("\nChoisissez le mode de diffusion :")
    print("1. Capture d'écran (nécessite une interface graphique X11)")
    print("2. Fichier vidéo local (boucle infinie)")
    mode = input("Votre choix (1 ou 2) : ").strip()

    source = None
    if mode == "2":
        source = input("Entrez le chemin complet du fichier vidéo : ").strip()
        if not source:
            print("[!] Aucun fichier spécifié. Annulation.")
            sys.exit(1)
    elif mode != "1":
        print("[!] Choix invalide. Annulation.")
        sys.exit(1)

    # 2. Clé de stream
    key = input("\nEntrez votre YouTube Stream Key : ").strip()
    if not key:
        print("[!] Clé de stream vide. Annulation.")
        sys.exit(1)
        
    start_stream(key, mode, source)
