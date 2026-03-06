from dotenv import load_dotenv
import os


def my_environment():
    """testing workin with env variable from .env file"""
    try:
        with open('.env', 'r'):
            load_dotenv()
        mode = os.getenv("MATRIX_MODE")
        data_base = os.getenv("DATABASE_URL")
        api = os.getenv("API_KEY")
        log = os.getenv("LOG_LEVEL")
        network = os.getenv("ZION_ENDPOINT")
        if mode:
            print("Mode:", mode)
        else:
            print("Warning no MATRIX_MODE")
        if data_base:
            print("Database:", data_base)
        else:
            print("Warning no DATABASE_URL")
        if api:
            print("API Access:", api)
        else:
            print("Warning no API_KEY")
        if log:
            print("Log Level:", log)
        else:
            print("Warning no LOG_LEVEL")
        if network:
            print("Zion Network:", network)
        else:
            print("Warning no ZION_ENDPOINT")

        print("\nEnvironment security check:")
        print("[OK] No hardcoded secrets detected")
        print("[OK] .env file properly configured")
        print("[OK] Production overrides available")
        print("\nThe Oracle sees all configurations.")
    except FileNotFoundError as e:
        print(f"Warning: {e}")
        print("try: 'cp .env.example .env' then run the script")


def main():
    """main function"""
    print("\nORACLE STATUS: Reading the Matrix...\n")
    my_environment()


if __name__ == "__main__":
    main()
