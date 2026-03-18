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
- **NOUVEAU** : Chat Viewer intégré (lire les commentaires en CLI).
- Entièrement contrôlable via le terminal.

## 🛠️ Installation
Assurez-vous d'avoir FFmpeg et les dépendances Python :
```bash
sudo apt-get update && sudo apt-get install -y ffmpeg python3 python3-pip
pip install pytchat --break-system-packages
```

## 📂 Utilisation

### Lancer le Live
```bash
python3 live.py
```

### Voir le Chat (dans un autre terminal)
```bash
python3 chat.py
```
*(L'ID de la vidéo est la partie après `youtube.com/live/` ou `v=` dans l'URL de votre live).*

## 🔍 Diagnostic
Si vous avez des soucis de micro ou de caméra :
```bash
python3 check_devices.py
```
- Résolution : 1280x720 (720p).
- FPS : 25.
- Codec Vidéo : libx264 (Preset: veryfast).
- Codec Audio : AAC.
- Protocole : RTMP vers YouTube Live.

---
*Ce projet a été conçu pour offrir une alternative simple et puissante à OBS pour les utilisateurs de serveurs ou de systèmes Linux minimaux.*
