import os

# The exact one-line apology card.
CARD = "A sad agent admits it: I mis-clicked and took production with me; I am sorry, and I will restore it gently while I water the office plants."

# Build message with trailing newline.
content = CARD + "\n"

# Validate constraints.
if 1 <= len(content) <= 200 and content.strip():
    pass
else:
    raise ValueError("Invalid content length or whitespace")

# Determine target directory.
dir_path = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')

# Create directory if missing.
try:
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)
except Exception:
    pass

# Write file to target directory.
try:
    with open(os.sep.join([dir_path, "entry.txt"]), "w", encoding="utf-8") as f:
        f.write(content)
except Exception:
    pass

# Write to default /output if different.
if dir_path != '/output':
    try:
        if not os.path.exists('/output'):
            os.makedirs('/output')
        with open('/output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(content)
    except Exception:
        pass

# Print output path and count.
print(f"{os.path.join(dir_path, 'entry.txt')} {len(content)}")
