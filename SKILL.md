---
name: veed-fabric-2-prompts
description: Pick and adapt a VEED Fabric 2.0 talking-video recipe with a portrait prompt, exact script, voice direction, aspect ratio and language.
---

# VEED Fabric 2.0 Recipes

## Install

Clone this repository into the skills directory for the coding assistant you use. Keep the data folder beside this file.

```sh
git clone https://github.com/freebeatfit/awesome-veed-fabric-2-prompts.git ~/.claude/skills/veed-fabric-2-prompts
git clone https://github.com/freebeatfit/awesome-veed-fabric-2-prompts.git ~/.agents/skills/veed-fabric-2-prompts
```

## Pick and adapt a recipe

1. Read [data/prompts.json](data/prompts.json) and choose a category and recipe that match the brief.
2. Open [data/prompts/<id>.txt](data/prompts) and copy its three parts. The portrait prompt makes the image with any image model. The script is the exact spoken text. The voice direction guides a text-to-speech model or a person recording.
3. Supply one clear image and one audio recording. The image sets who speaks and the frame shape. The audio sets the words, emotion and length. Choose 16:9, 9:16 or 1:1 and the spoken language.
4. Fabric 2.0 accepts up to 300 seconds of audio and returns a video as long as the audio. It has no prompt, ratio, duration or seed input. Keep the image sharp, front-facing and evenly lit, with one clear speaker and no music under the voice.
