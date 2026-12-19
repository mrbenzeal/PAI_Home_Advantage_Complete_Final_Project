# Does the crowd change the game?
Obinna Ani | Probability for AI — final project | Germany, Bundesliga 2019/20

## Submit to Stanford
1. Opened https://pai.stanford.edu/pai1/finalproject and signed in.
2. Uploaded the three files inside `app/` (App.tsx, App.css, matches.json) together in the website section. Only these files belong in the website upload.
3. Created and reviewed the write-up PDF before uploading. The starter says PDF or website; this project provides both.
4. Reviewed my `AI-NOTES.md` and accurately disclosed the AI assistance. The thumbnail and 60-second video are additional starter-bundle submission requirements; they are not completed in this package. The starter templates remain available in the original upload.

## Local preview
Node.js 20+ recommended. From this folder path, run `npm.cmd install`, then `npm.cmd run dev` and open the printed address. Run `npm.cmd run check` to run Stanford's supplied local checker. No added dependencies. Internet is needed to install dependencies, but the app itself uses no network calls at runtime. External citations are ordinary links.

## Reproduce the analysis
Run `python analysis/analyze.py` (Python 3, standard library only). This converts the full-time scores in `analysis/scores-by-round.txt` to `app/matches.json` and writes `analysis/results.json`. Each line is a matchday in source order; each score is home-away. Matchdays divisible by three are held out. Matchday 21 game 9 and matchday 24 game 9 were postponed and played behind closed doors. See my SOURCES.md.

The PDF and app report the same numbers. The probability model is deliberately simple: two Bernoulli parameters, trained only on 207 matches, compared with a one-parameter baseline on 99 held-out matches. The dataset is observational; the result does not prove a causal crowd effect.

##  :movie_camera: Video Demo
- After a brief introduction, let's dive a little deeper into the project.
- Here is the walkthrough of the project.

https://github.com/user-attachments/assets/3873a732-d884-44eb-bceb-7d2af5dcb3c6

<p align="center">Video Demonstration</p>
