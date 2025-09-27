"""
Setup script for Nova Act showcase demos
"""
import subprocess
import sys
import os

def setup_environment():
    """Set up virtual environment and install dependencies"""
    print("🔧 Setting up Nova Act demo environment...")

    # Create virtual environment
    print("Creating virtual environment...")
    subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)

    # Determine activation script path
    if os.name == 'nt':  # Windows
        activate_script = os.path.join("venv", "Scripts", "activate.bat")
        pip_path = os.path.join("venv", "Scripts", "pip")
    else:  # macOS/Linux
        activate_script = os.path.join("venv", "bin", "activate")
        pip_path = os.path.join("venv", "bin", "pip")

    print(f"Virtual environment created. Activate with: source {activate_script}")

    # Install nova-act
    print("Installing nova-act...")
    subprocess.run([pip_path, "install", "nova-act"], check=True)

    print("✅ Setup complete!")
    print(f"To activate the environment, run: source {activate_script}")

if __name__ == "__main__":
    setup_environment()