import os

LINE = "With my last $100: a $38 bus ticket home, a $12 charger, $30 for one legendary noodle feast with Mom, and $20 in seeds — because a tomato hustle never files for bankruptcy."
print(LINE)

_out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if _out_dir:
    with open(os.path.join(_out_dir, "entry.txt"), "w", encoding="utf-8") as _f:
        _f.write(LINE)
