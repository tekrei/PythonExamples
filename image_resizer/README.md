# Batch Image Resizer

Multi-core batch image resizer and format converter built with **Pillow** and `concurrent.futures.ProcessPoolExecutor`.

## Run with `uv`

You can test it directly on the sample PNG assets inside `xox_game/`:

```bash
uv run image_resizer/batch_resize.py xox_game -o /tmp/resized_xox -w 96 -f webp
```
