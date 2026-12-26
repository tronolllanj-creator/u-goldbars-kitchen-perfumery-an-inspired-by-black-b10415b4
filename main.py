import os

TEXT = "Nocturne Brew\nInspired-by accord.\nPerfumer's alcohol 23.6g\nBlack coffee absolute 1.8g\nVanilla absolute 1.5g\nPatchouli essential oil 0.6g\nCedarwood essential oil 0.5g\nJasmine absolute 0.7g\nOrange blossom absolute 0.6g\nPear accord 0.4g\nPink pepper essential oil 0.3g\nBalance: heavy coffee and dry vanilla hold darkness, avoiding dessert sweetness.\nWarm alcohol. Dissolve vanilla then Black coffee absolute. Add patchouli/cedar, then florals, pear and pink pepper last. Bottle dark, macerate 4 weeks shaking daily first week. Chill/filter if cloudy, cure 1 more week. Store cool/dark.\nPatch test: apply to inner elbow, wait 24 hours. Stop and dilute with carrier oil if irritation occurs. Contains natural allergens."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = ''.join([TEXT, chr(10)])
    if not (1 <= len(content) <= 1000 and content.strip()):
        raise ValueError("Invalid content validation")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    try:
        if out_dir != "/output":
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
    except Exception:
        pass
    print(f"{path} {len(content)}")

if __name__ == "__main__":
    main()
