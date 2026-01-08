from src.framework.config.settings import CONFIG


def main():
    print("Framework started 🚀")
    print(f"Environment: {CONFIG['env']}")
    print(f"Base dir: {CONFIG['base_dir']}")


if __name__ == "__main__":
    main()
