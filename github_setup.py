"""
GitHub Setup Script for G3_Group3_MVC
"""

import subprocess
import os

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n{description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, cwd=os.getcwd())
        if result.returncode == 0:
            print(f"SUCCESS: {description} completed")
            if result.stdout:
                print(f"Output: {result.stdout}")
        else:
            print(f"ERROR: {description} failed")
            print(f"Error: {result.stderr}")
        return result.returncode == 0
    except Exception as e:
        print(f"ERROR: {description}: {e}")
        return False

def setup_github():
    """Setup project for GitHub upload"""
    print("G3_Group3_MVC GitHub Setup")
    print("=" * 50)
    
    # Check if already a git repo
    if not os.path.exists('.git'):
        run_command("git init", "Initializing Git repository")
    else:
        print("Git repository already exists")
    
    # Add all files
    run_command("git add .", "Adding all files to Git")
    
    # Initial commit
    run_command('git commit -m "Initial commit: G3 Group 3 MVC FastAPI Application"', "Creating initial commit")
    
    print("\n" + "=" * 50)
    print("Next Steps for GitHub:")
    print("=" * 50)
    print("1. Go to https://github.com and create a new repository")
    print("2. Name it: G3_Group3_MVC")
    print("3. Copy the repository URL")
    print("4. Run these commands:")
    print("   git remote add origin https://github.com/YOUR_USERNAME/G3_Group3_MVC.git")
    print("   git branch -M main")
    print("   git push -u origin main")
    print("\nYour project is ready for GitHub!")

if __name__ == "__main__":
    setup_github()
