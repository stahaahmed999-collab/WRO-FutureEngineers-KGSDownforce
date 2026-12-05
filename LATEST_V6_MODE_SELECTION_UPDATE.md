# Latest V6 mode-selection update (5 December 2026)

## Authoritative source

`code/latest-submitted/WRO26v6.py` is the current source. The **only program modification** relative to the prior V6 is the first button-A handler, which now selects a challenge using front ultrasonic port 2:

```python
@event.is_press("a")
def on_button_a():
    if mbuild.ultrasonic2.get(FRONT_SENSOR) >= 15:
        khula()
    else:
        band()
```

The team reports physically testing this mode selector successfully. This validates the reported selection behavior, **not** the entire Obstacle Challenge. The second button-A line-counter handler is unchanged; the `band()` routine does not itself initialize `oppsensor` (which starts at `0`), and blocking yaw loops have no timeout. These are remaining integration limitations.

The Engineering Journal and compiled technical PDFs in this package were produced **before** this one-line-of-functionality update; their earlier source-code audit descriptions must be read in conjunction with this current update and the corrected Markdown source audit. All hardware, testing, and team observations remain unchanged.
