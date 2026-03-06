import site
import os
import sys


def is_inside_env() -> None:
    """check is inside virtual env or raise ValueError if not"""
    if sys.prefix == sys.base_prefix:
        raise ValueError("Virtual Environment: None detected")


def main():
    """main function"""
    try:
        env_path = os.environ.get('VIRTUAL_ENV')
        is_inside_env()
        print("\nMATRIX STATUS: Welcome to the construct\n")
        print("Current Python:", sys.executable)
        print("Virtual Environment:", os.path.basename(env_path))
        print("Environment Path:", env_path)
        print("\nSUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting")
        print("the global system.")
        print("\nPackage installation path:")
        print(site.getusersitepackages())
    except ValueError as e:
        print("\nMATRIX STATUS: You're still plugged in\n")
        print("Current Python:", sys.executable)
        print(e)
        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install.\n")
        print("To enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env")
        print("Scripts")
        print("activate     # On Windows\n")
        print("Then run this program again.")


if __name__ == "__main__":
    main()
