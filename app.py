import os
import subprocess

def run_command(cmd):
    """
    Secure execution without shell=True
    """
    allowed_commands = ["ls", "pwd"]
    if cmd not in allowed_commands:
        raise ValueError("Command not allowed")

    result = subprocess.run(
        [cmd],
        capture_output=True,
        text=True,
        check=True
    )
    return result.stdout

def get_password():
    # ✅ Secure: load from environment variable
    return os.getenv("APP_PASSWORD")

if __name__ == "__main__":
    user_input = input("Enter safe command: ")
    print(run_command(user_input))
