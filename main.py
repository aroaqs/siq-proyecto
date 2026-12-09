from datetime import date


def main():
    print(f"Hola, Aroa. Hoy es {date.today():%d/%m/%Y}.")


if __name__ == "__main__":
    main()