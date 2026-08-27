from config import SOURCES


def main():
    print("Configured Sources")
    print("=" * 50)

    for source in SOURCES:
        print()
        print(f"Brand:       {source.brand}")
        print(f"Series:      {source.series}")
        print(f"Access mode: {source.access_mode}")
        print(f"URL:         {source.url}")


if __name__ == "__main__":
    main()