import sys

path = 'compose.haiberdyn.yml'
with open(path, 'r') as f:
    content = f.read()

new_content = content.replace('$i', '$$i')

with open(path, 'w') as f:
    f.write(new_content)

print(f"Updated {path}")
