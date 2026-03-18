#!/usr/bin/env python3
import pytchat
import time
import sys
import os

# --- CONFIGURATION ---
DEVELOPER = "Abiye Gebresilassie Enzo Emmanuel"
GITHUB = "https://github.com/abiyeenzo"

def print_header():
    os.system('clear')
    print("="*60)
    print(f"       💬 ENZO CHAT VIEWER - YouTube Live Chat")
    print(f"       Developed by: {DEVELOPER}")
    print(f"       GitHub: {GITHUB}")
    print("="*60)
    print("Instructions: Entrez l'ID de votre vidéo YouTube.")
    print("Exemple: Si l'URL est https://youtube.com/live/dQw4w9WgXcQ")
    print("L'ID est: dQw4w9WgXcQ")
    print("="*60)

def start_chat(video_id):
    try:
        chat = pytchat.create(video_id=video_id)
        print(f"\n[!] Connexion au chat de la vidéo {video_id}...")
        
        while chat.is_alive():
            for c in chat.get().sync_items():
                # Format: [HH:MM] Pseudo: Message
                print(f"[{c.datetime[11:16]}] \033[1;32m{c.author.name}\033[0m: {c.message}")
                sys.stdout.flush()
            time.sleep(1) # Petite pause pour le CPU (2Go RAM friendly)
            
    except KeyboardInterrupt:
        print("\n[X] Chat fermé.")
    except Exception as e:
        print(f"\n[!] Erreur lors de la lecture du chat : {e}")

if __name__ == "__main__":
    print_header()
    vid_id = input("\nEntrez le VIDEO_ID de votre Live : ").strip()
    
    if not vid_id:
        print("[!] ID manquant. Fermeture.")
        sys.exit(1)
        
    start_chat(vid_id)
