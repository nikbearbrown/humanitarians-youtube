# Frictional log — This week

## Project review + preprocessing demo

Work for this whole week. I worked on the project review through the week, I worked on understanding AICR access, and I ran the preprocessing demo and eval test.

What I tried:
- I reviewed the project documentation and existing results.
- Tried to run the preprocessing demo on my MacBook.

Where it resisted:
- `cd ~/Desktop/radiotherapy_project` failed: `no such file or directory`. The folder was not on my Mac yet. I had not downloaded it yet.
  - Fixed by: downloading the files from chat, making the folder with `mkdir radiotherapy_project`, `mkdir radiotherapy_project/scripts`, `mkdir radiotherapy_project/docs`, and moving the files with `mv ~/Downloads/...`.
  - Then `cd ~/Desktop/radiotherapy_project` and `ls` worked.
- `python3 scripts/run_week1_demo.py` failed: `ModuleNotFoundError: No module named 'numpy'`.
  - Fixed by: `python3 -m pip install numpy` (installed numpy 2.0.2). Then the demo ran.

What worked:
- Demo ran: fake CT 256 x 256 x 80, before windowing HU -1501.4 to 1268.8, mean 36.2; after windowing -100 to 300 HU, scale 0-1: 0.000 to 1.000, mean 0.393.
- Report written to the preprocessing demo report and `.csv`.

What I did:
- I checked the key numbers against the project documentation (129 patients, 90/13/26, 23 held-out, prostate Dice 0.898).
- I wrote the demo script and ran it myself on my Mac and saw the output.
