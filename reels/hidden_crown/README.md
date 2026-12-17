# Hidden crown reel (laser-etched coronet), 17 Dec 2026

- Concept from a reference reel the owner sent; script rewritten in our own words (same facts and order), our visuals.
- Watches: Submariner No-Date 124060 (AED 51,500, product 7305671311431), Daytona 126500LN Panda, GMT 126710BLRO Pepsi (official renders, same as the store photos).
- Milgauss: not stocked. Photo `img/milgauss.jpg` by Mweavil, Wikimedia Commons, CC BY-SA 3.0; credit is shown on screen.
- Avatar: HeyGen look Pool & sofa (A) 7d666e0f6fd515b776637a8da01d1d53, voice Dji Mini 1802f0d2ffc84b868c07e11288abca8b, speed 1.1, video 0736a7457aca08bcf141e9c52a3f75e7 (1 credit, owner OK).
- Steps: download the HeyGen mp4 as src.mp4, voice.wav from it; `python3 align.py` (whisper -> words.json); cut-out with
  `BOX=120,560,1000,1460 MODEL=selfie_multiclass_256x256.tflite python3 ../remakes/cutout_mp.py src.mp4 av`; `python3 render.py OUT.mp4`.
- Output: reels/publish/hidden_crown_reel_9x16.mp4 (35.5 s, voice only, no music). Not posted yet.
