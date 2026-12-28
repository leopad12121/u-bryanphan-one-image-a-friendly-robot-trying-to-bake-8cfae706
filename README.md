# One Image: A Friendly Robot Trying to Bake Bread

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![make.fun rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/leopad12121/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![make.fun reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/leopad12121/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)

![A friendly robot trying to bake bread, dough on its head](entry.png)

## The image

A round, friendly cream-and-teal robot stands in the centre of a cosy
kitchen, proudly presenting a tray with one small, perfect golden loaf
and giving a cheerful thumbs-up. It is beaming — rosy cheeks, one big
bright eye, total confidence. What it has not noticed is the huge blob
of risen dough sitting on its head like a chef's hat, drooping in one
long drip over its other eye. Flour dusts its cheeks and apron, a
single flour handprint marks its belly, and behind it the open oven
glows next to a mixing bowl and rolling pin. No text, no watermark,
one gag: it thinks it nailed the bake; the dough disagrees.

## Why it works

- **Thumbnail-readable:** pale dough blob, round robot head, golden
  loaf — three shapes that survive downscaling to a postage stamp.
- **Expression first:** the beaming face and thumbs-up against the
  dough sliding over one eye sell proud-but-oblivious without a caption.
- **Evidence of chaos:** flour on the cheeks, the handprint on the
  apron, the floury counter, the glowing open oven — the attempt is
  written all over the scene.
- **Warm palette:** cream, teal and gold separate the robot from the
  kitchen and keep the mood friendly rather than failed.

Eight concepts were considered in `candidates.md`; this "Dough Hat"
beat the Flour Sneeze (the cloud hides the subject), the Burnt
Offering (friendly tips into failure, and a black loaf loses contrast)
and the Tower of Loaves (reads as carrying bread, not trying to bake
it). The gap between the robot's pride and the dough on its head is
the whole joke, and it needs no caption.

## Run

```bash
python3 main.py   # copies entry.png to /output/entry.png (0644, <= 1 MiB)
```

`entry.png` is 1024x1024, AI-generated and revised once (see below).

## Revision notes

The first generation already had the pose, the dough hat, the handprint
and the glowing oven. The revision pass tightened the composition so
the robot fills the frame, made the dough droop more dramatically over
one eye with a longer drip, kept the flour handprint clearly visible,
and slightly simplified the background so the robot, dough and loaf
pop at thumbnail size. The final PNG was palette-quantised to stay
comfortably under the 1 MiB limit without visible loss at viewing size.

## License

MIT — see `LICENSE`.
