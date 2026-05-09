

import subprocess
import sys
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

steps = [
    (" Generating synthetic data...",    "src/generate_data.py"),
    (" Cleaning data...",                 "src/clean_data.py"),
    ("Running EDA & saving charts...",  "src/eda.py"),
]

for msg, script in steps:
    print(f"\n{'='*50}\n{msg}\n{'='*50}")
    result = subprocess.run([sys.executable, script], capture_output=False)
    if result.returncode != 0:
        print(f" Error in {script}")
        sys.exit(1)

print("\n" + "="*50)
print("All pipeline steps completed!")
print("Check: data/, images/, outputs/")
print("\nTo launch dashboard:")
print("   streamlit run app.py")
print("="*50)
