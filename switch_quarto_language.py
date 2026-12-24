from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent

def main():
    files = list(ROOT.rglob("*.qmd"))

    # Exclude already translated English files
    files = [
        f for f in files
        if not f.name.endswith(".en.qmd")
        and not f.name.endswith(".temp.qmd")
    ]

    originals = [
        f for f in files
        if not f.name.endswith(".zh-TW.qmd")
    ]

    translations = [
        f for f in files
        if f.name.endswith(".zh-TW.qmd")
    ]

    # Stage 1: Original .qmd -> .temp.qmd
    for f in originals:
        target = f.with_name(f.stem + ".temp.qmd")

        if target.exists():
            raise FileExistsError(target)

    # Stage 2: Verify all final destinations
    for f in originals:
        target = f.with_name(f.stem + ".en.qmd")

        if target.exists():
            raise FileExistsError(target)

    # Stage 3: Original -> temporary
    for f in originals:
        target = f.with_name(f.stem + ".temp.qmd")
        f.rename(target)
        print(f"TEMP: {f} -> {target}")

    # Stage 4: Chinese translations -> primary
    for f in translations:
        target = f.with_name(
            f.name.removesuffix(".zh-TW.qmd") + ".qmd"
        )

        f.rename(target)
        print(f"ZH-TW: {f} -> {target}")

    # Stage 5: Temporary -> English
    for f in originals:
        temp = f.with_name(f.stem + ".temp.qmd")
        target = f.with_name(f.stem + ".en.qmd")

        temp.rename(target)
        print(f"EN: {temp} -> {target}")

    print("\nLanguage switch completed.")


if __name__ == "__main__":
    main()