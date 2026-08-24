"""
Setup script for local development.

Installs dependencies and sets up the development environment.
"""

import subprocess
import sys
from pathlib import Path


def run_command(command: list, description: str):
    """Run a shell command with error handling."""
    print(f"\n{'='*60}")
    print(f"{description}")
    print(f"{'='*60}")
    
    try:
        subprocess.run(command, check=True)
        print(f"✓ {description} completed successfully")
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} failed: {e}")
        sys.exit(1)


def main():
    """Main setup function."""
    root_dir = Path(__file__).parent
    
    print("\n" + "="*60)
    print("Multimodal AI Agent Platform - Setup Script")
    print("="*60)
    
    # Step 1: Create virtual environment (optional)
    venv_dir = root_dir / "venv"
    if not venv_dir.exists():
        choice = input("\nCreate a virtual environment? (y/n): ").lower()
        if choice == 'y':
            run_command(
                [sys.executable, "-m", "venv", str(venv_dir)],
                "Creating virtual environment"
            )
            print(f"Virtual environment created at: {venv_dir}")
            print("Please activate it with:")
            print(f"  source {venv_dir}/bin/activate  # Linux/Mac")
            print(f"  {venv_dir}\\Scripts\\activate    # Windows")
            return
    
    # Step 2: Install Python dependencies
    run_command(
        [sys.executable, "-m", "pip", "install", "--upgrade", "pip"],
        "Upgrading pip"
    )
    
    requirements_file = root_dir / "requirements.txt"
    if requirements_file.exists():
        run_command(
            [sys.executable, "-m", "pip", "install", "-r", str(requirements_file)],
            "Installing Python dependencies"
        )
    else:
        print("⚠ requirements.txt not found, skipping dependency installation")
    
    # Step 3: Copy environment file
    env_example = root_dir / ".env.example"
    env_file = root_dir / ".env"
    
    if env_example.exists() and not env_file.exists():
        import shutil
        shutil.copy(env_example, env_file)
        print(f"\n✓ Created .env file from .env.example")
        print("  Please update the .env file with your configuration")
    elif env_file.exists():
        print(f"\nℹ .env file already exists")
    else:
        print(f"\n⚠ .env.example not found")
    
    # Step 4: Create necessary directories
    data_dirs = [
        "data/storage",
        "data/faiss_index",
        "data/chroma",
        "logs"
    ]
    
    for dir_path in data_dirs:
        full_path = root_dir / dir_path
        if not full_path.exists():
            full_path.mkdir(parents=True, exist_ok=True)
            print(f"✓ Created directory: {dir_path}")
    
    # Step 5: Print next steps
    print("\n" + "="*60)
    print("Setup Complete! Next Steps:")
    print("="*60)
    print("""
1. Update the .env file with your configuration:
   - Set your LLM API key (LLM_API_KEY)
   - Configure database URLs if using external services
   - Adjust any other settings as needed

2. Start the infrastructure with Docker Compose:
   docker-compose up -d postgres redis qdrant

3. Run the application:
   uvicorn app.main:app --reload

4. Access the API documentation:
   http://localhost:8000/docs

5. Run tests:
   pytest tests/

For production deployment, see the README.md file.
    """)


if __name__ == "__main__":
    main()
