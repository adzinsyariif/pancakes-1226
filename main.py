import os

LINE = (
    "Mix 2c flour, 2tsp baking powder, ½tsp soda, ½tsp salt; add 1½c buttermilk "
    "(4:3 acid+soda), 2 yolks, 3T brown butter, rest 10min, fold 2 stiff whites, "
    "fry ¼c med-low till bubbles set, flip for 1min."
)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
