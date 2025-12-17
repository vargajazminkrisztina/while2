def main():
    szavak = []
    print("Adjon meg szavakat! Csak 'a' betűvel kezdődő szavakat tárolok.")
    print("Üres bevitellel kilép.")
    while True:
        szo = input("Szó: ").strip()
        if szo == "":
            break
        if szo.lower().startswith('a'):
            szavak.append(szo)
    print("\nElfogadott szavak:")
    if szavak:
        for szo in szavak:
            print(f"- {szo}")
    else:
        print("Nincs elfogadott szó.")
if __name__ == "__main__":
    main()