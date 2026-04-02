# Akıllı Öğrenci Analizi

ogrenciler = {}

while True:
	print("\n--- Öğrenci Not Sistemi ---")
	print("1 - Öğrenci Ekle")
	print("2 - Öğrencileri Listele")
	print("3 - Ortlama Hesapla")
	print("4 - Dosyaya Kaydet")
	print("5 - Dosyadan Yükle")
	print("6 - Çıkış")

	secim =input("Seçiminiz: ")

	if secim == "1": 
		isim = input("Öğrenci adi: ")
		notu = int(input("Öğrenci Notu: "))
		ogrenciler[isim] = notu
		print("Öğrenci eklendi")

	elif secim == "2":
		if len(ogrenciler) == 0:
			print("Henüz Öğrenci Yok")
		else:
			for isim, notu in ogrenciler.items():
				print(isim, ":", notu)
	
	elif secim == "3":
		if len(ogrenciler) == 0:
			print("Ortlama Hesaplamak için öğrenci yok.")
		else:
			toplam = 0
			for notu in ogrenciler.values():
				toplam += notu

			ortalama = toplam / len(ogrenciler)
			print("Ortlama:", ortalama)
	
	elif secim == "4":
		with open("ogrenciler.txt", "w", encoding="utf-8") as dosya:
			for isim, notu in ogrenciler.items():
				dosya.write(isim + "," + str(notu) + "\n")
		print("Veriler Dosyaya kaydedildi")
	
	elif secim == "5":
		try:
			with open("ogrenciler.txt", "r", encoding="utf-8") as dosya:
				for satir in dosya:
					satir = satir.strip()
					isim, notu = satir.split(",")
					ogrenciler[isim] = int(notu)
			print("Veriler dosyadan yüklendi")
		except FileExistsError:
			print("Dosya Bulunulmadı.")
			
	elif secim == "6":
		print("Program Kapatılıyor...")
		break
	else:
		print("Geçersiz Seçim")
