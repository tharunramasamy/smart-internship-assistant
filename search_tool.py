import os
import site
import sys

# Get site-packages from the current environment
site_packages = [p for p in sys.path if "site-packages" in p]
if not site_packages:
    print("No site-packages found in sys.path")
    sys.exit(1)

google_dir = os.path.join(site_packages[0], "google")
print(f"Searching in {google_dir}")

if not os.path.exists(google_dir):
    print(f"Directory not found: {google_dir}")
    sys.exit(1)

found = False
for root, dirs, files in os.walk(google_dir):
    for file in files:
        if file.endswith(".py"):
            path = os.path.join(root, file)
            try:
                with open(path, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
                    if "def tool(" in content:
                        print(f"Found 'def tool(' in {path}")
                        found = True
                    if "class tool(" in content:
                        print(f"Found 'class tool(' in {path}")
                        found = True
                    if "tool =" in content:
                        # This matches too many things, maybe be more specific
                        pass
            except Exception as e:
                print(f"Error reading {path}: {e}")

if not found:
    print("No 'def tool(' or 'class tool(' found.")
