# md2html.py
import markdown
import argparse
import os

def convert_md_to_html(input_file, output_file=None):
    if not os.path.exists(input_file):
        print(f"File non trovato: {input_file}")
        return

    with open(input_file, "r", encoding="utf-8") as f:
        md_text = f.read()

    html = markdown.markdown(md_text, extensions=["fenced_code", "tables", "toc"])

    # Template base semplice
    full_html = f"""<!DOCTYPE html>
<html lang="it">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{os.path.basename(input_file)}</title>
    <style>
        body {{ font-family: system-ui, sans-serif; max-width: 800px; margin: 40px auto; line-height: 1.6; padding: 0 20px; }}
        pre {{ background: #f4f4f4; padding: 15px; border-radius: 6px; overflow-x: auto; }}
        code {{ background: #f4f4f4; padding: 2px 5px; border-radius: 3px; }}
    </style>
</head>
<body>
{html}
</body>
</html>"""

    out = output_file or input_file.rsplit(".", 1)[0] + ".html"
    with open(out, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"✓ Convertito → {out}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Markdown → HTML")
    parser.add_argument("file", help="File .md da convertire")
    parser.add_argument("-o", "--output", help="Nome file HTML di output (opzionale)")
    args = parser.parse_args()
    convert_md_to_html(args.file, args.output)
