
from settings import Settings

def main():
    settings = Settings()
    print("App Name:", settings.app_name)
    print("Debug:", settings.debug)
    print("Port:", settings.port)

if __name__ == "__main__":
    main()
