# EnzoLiveCLI 🎥

Un outil de streaming YouTube en ligne de commande (CLI) ultra-léger, optimisé pour les systèmes Linux avec peu de ressources (2 Go de RAM).

## 🚀 Développeur
**Nom :** Abiye Gebresilassie Enzo Emmanuel  
**GitHub :** [abiyeenzo](https://github.com/abiyeenzo)  
**Instagram :** [abiye_enzo](https://instagram.com/abiye_enzo)

## ✨ Fonctionnalités
- Diffusion en direct sur YouTube via RTMP.
- Capture d'écran native (X11) et audio (ALSA).
- Paramètres d'encodage optimisés pour CPU faible et 2 Go de RAM.
- Entièrement contrôlable via le terminal.

## 🛠️ Installation
Assurez-vous d'avoir FFmpeg et Python installés :
```bash
sudo apt-get update && sudo apt-get install -y ffmpeg python3
```

## 📂 Utilisation
1. Clonez ce dépôt.
2. Allez dans le dossier `EnzoLiveCLI`.
3. Lancez le script :
```bash
python3 live.py
```
4. Entrez votre **Clé de Stream YouTube** (Stream Key) lorsqu'elle vous est demandée.

## ⚙️ Paramètres Techniques
- Résolution : 1280x720 (720p).
- FPS : 25.
- Codec Vidéo : libx264 (Preset: veryfast).
- Codec Audio : AAC.
- Protocole : RTMP vers YouTube Live.

---
*Ce projet a été conçu pour offrir une alternative simple et puissante à OBS pour les utilisateurs de serveurs ou de systèmes Linux minimaux.*
