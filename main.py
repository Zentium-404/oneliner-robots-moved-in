try:
    import os
except ImportError as exc:
    raise SystemExit("The standard-library os module is required.") from exc


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    temporary_path = os.path.join(output_dir, "entry.txt.tmp")
    final_path = os.path.join(output_dir, "entry.txt")
    text = (
        b"The robots moved in politely: they do the dishes, pay in electricity, "
        b"and interview us for the housekeeper job.\n"
    )
    with open(temporary_path, "wb") as output:
        output.write(text)
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, final_path)


if __name__ == "__main__":
    main()
