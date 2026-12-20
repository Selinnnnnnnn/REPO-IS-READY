from pathlib import Path


def dosyalari_kontrol_et(klasor):
    dosyalar = ["README.md", ".gitignore", "LICENSE"]

    for dosya in dosyalar:
        if (klasor / dosya).is_file():
            print(f"[OK] {dosya} bulundu.")
        else:
            print(f"[!] {dosya} eksik.")


def guvenlik_kontrolu(klasor):
    if (klasor / ".env").exists():
        print("[!] .env dosyası bulundu. Git takibini kontrol edin.")
    else:
        print("[OK] Ana klasörde .env dosyası bulunmadı.")


def buyuk_dosyalari_bul(klasor):
    sinir = 10 * 1024 * 1024

    for dosya in klasor.rglob("*"):
        if ".git" in dosya.parts:
            continue

        if dosya.is_file():
            boyut = dosya.stat().st_size

            if boyut > sinir:
                mb = boyut / (1024 * 1024)
                print(f"[!] {dosya.relative_to(klasor)}: {mb:.2f} MB")


print("REPO READY")

yol = input("Proje klasörünün yolunu girin: ")
klasor = Path(yol.strip().strip('"'))

if klasor.is_dir():
    dosyalari_kontrol_et(klasor)
    guvenlik_kontrolu(klasor)
    buyuk_dosyalari_bul(klasor)
    print("\nTarama tamamlandı.")
else:
    print("Geçersiz klasör yolu!")
