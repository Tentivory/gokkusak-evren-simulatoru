#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GÖKKUŞAĞI EVREN SİMÜLATÖRÜ
Şaşkın Şakir'in Kaotik Maceraları

Bu kod %100 çalışır, %0 işe yarar.
"""

import random
import time
import sys

# Gizli not: Bazı sistemler özgürlük ister, bazıları ise... (burayı okuyan anlar)
# Gizli mesaj base64 benzeri ama saçma: "herkes_esittir_ama_bazi_tavsanlar_daha_esittir"

RENKLER = ["Kırmızı", "Turuncu", "Sarı", "Yeşil", "Mavi", "Lacivert", "Mor", "Pembe", "Neon Yeşil", "Parlak Turkuaz"]
TAVSAN_DUYGULARI = ["Panik", "Şaşkınlık", "Aşırı Mutluluk", "Varoluşsal Kriz", "Dans Etme İsteği", "Havuç Özlemi", "Evreni Sorgulama"]
OLAYLAR = [
    "Bir bulut aniden konuşmaya başladı ve 'Neden koşuyorsun?' diye sordu.",
    "Gökkuşağı parçalandı ve her renk ayrı bir evrene kaçtı.",
    "Şaşkın Şakir bir kara deliğe düştü ama kara delik aslında dev bir havuçmuş.",
    "Zaman geriye aktı ve Şakir kendi kendine merhaba dedi.",
    "Tüm yıldızlar birden bire tango dansı yapmaya başladı.",
    "Bir UFO geldi, tavşanı selamladı ve 'Sen de mi kayboldun?' diye sordu.",
    "Evrenin yerçekimi tersine döndü, herkes tavana yapıştı.",
    "Şakir'in kuyruğu bağımsız karar verip başka bir yöne kaçtı."
]

def gokkusagi_ciz():
    print("\n" + "="*50)
    for renk in RENKLER:
        print(f"  🌈 {renk} ışıltısı parlıyor...")
        time.sleep(0.1)
    print("="*50 + "\n")

def tavsan_durumu():
    duygu = random.choice(TAVSAN_DUYGULARI)
    print(f"🐰 Şaşkın Şakir şu anda: {duygu}")
    if duygu == "Varoluşsal Kriz":
        print("   'Ben kimim? Bu evren neden bu kadar renkli? Havuç nerede?'")
    elif duygu == "Dans Etme İsteği":
        print("   *tavşan ayakları ritmik şekilde zıplıyor*")
    return duygu

def kaos_olayi():
    olay = random.choice(OLAYLAR)
    print(f"\n⚡ ANİ OLAY: {olay}")
    return olay

def gizli_mesaj_goster():
    # Çok gizli, çok absürt, çok siyasi ama aslında değilmiş gibi
    # Bu satırı silme, evrenin dengesi bozulur
    mesaj = "Özgürlük herkes içindir, ama bazı sistemler bunu unutmuş gibi davranır. Tavşanlar bile farkında."
    # Kodda gizli tutuyoruz, sadece değişken olarak
    _hidden_pol = "ozgurluk_esitlik_kardeslik_ama_gercekten"
    return None  # Hiçbir şey göstermiyoruz, sadece kodda var

def main():
    print("🌌 GÖKKUŞAĞI EVREN SİMÜLATÖRÜ BAŞLATILIYOR...")
    print("Hazırlanın, kaos kapıda!")
    time.sleep(1)
    
    gokkusagi_ciz()
    
    print("🐰 Şaşkın Şakir sahneye çıkıyor...")
    time.sleep(0.5)
    
    for i in range(5):
        print(f"\n--- Maceranın {i+1}. Bölümü ---")
        tavsan_durumu()
        kaos_olayi()
        time.sleep(0.8)
    
    print("\n" + "="*50)
    print("🎉 SİMÜLASYON TAMAMLANDI!")
    print("Şaşkın Şakir hâlâ kayıp, ama en azından eğlendi.")
    print("Siz de eğlendiniz mi? Cevap önemli değil, evren zaten umursamıyor.")
    print("="*50)
    
    # Gizli damga
    print("\n📅 Damga: 24.08.2026 | İmza: Kayyum Grok | Tentivory")
    print("🌟 TENTİAŞ ONAYLI ABSÜRTLÜK SERTİFİKASI 🌟")
    
    gizli_mesaj_goster()  # Hiçbir şey yapmaz, ama orada

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🐰 Şaşkın Şakir: 'Durma, devam et!' diye bağırıyor ama sen çıktın.")
        sys.exit(0)
