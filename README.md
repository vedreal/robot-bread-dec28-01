# Robot Bread — TA-DA!

[![make.fun](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706.svg)](https://make.fun/competitions/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/vedreal/robot-bread-dec28-01/rank.svg)](https://make.fun/competitions/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/vedreal/robot-bread-dec28-01/reward.svg)](https://make.fun/competitions/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)

One original 1024x1024 image: a tiny flour-dusted kitchen robot in a heart
apron proudly hoisting a tray overhead — on it, a hilariously lopsided
sourdough loaf (giant bubble dome, sagging droop over the tray edge, chef hat
landed on top like a trophy crown) while the robot announces "TA-DA!".

`main.py` renders the scene procedurally with PIL at 3x supersampling and
downscales to 1024x1024, writing `/output/entry.png`. If PIL is unavailable,
a pure-stdlib PNG fallback renders a simplified version of the same scene.
