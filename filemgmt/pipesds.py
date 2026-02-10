import sys

print("Enter text (ctrl + d or ctrl + z to end):")
data = sys.stdin.read()

sys.stdout.write(f"You entered: {data}")