#!/usr/bin/env python3
# Sonsuz Trafik Sıkışması Simülatörü
# Bu kod gerçekten çalışır. Sonsuza kadar.

import time
import random
import sys

def sonsuz_sikisma():
    print("\n🚗🚗🚗 SONSUNZ TRAFİK SIKIŞMASI BAŞLADI 🚗🚗🚗")
    print("İlerleme: 0.000000 metre. Tahmini varış: asla.")
    print("Çıkmak için Ctrl+C'ye basabilirsin ama o da sıkışır.\n")
    
    sikayetler = [
        "Hala buradayız kardeşim.",
        "Öndeki araba neden hareket etmiyor?",
        "Kornaya bastım, evren cevap verdi: hayır.",
        "Bir sonraki çıkış 847 yıl sonra.",
        "GPS diyor ki 'dön', ben diyorum ki 'nasıl?'.",
        "Bu sıkışma benim kişisel gelişimim için mi?",
        "Arkadaki araba da sıkışmış. Hepimiz bir aileyiz artık.",
    ]
    
    ilerleme = 0.0
    while True:
        print(random.choice(sikayetler))
        yeni_ilerleme = random.uniform(0.000001, 0.00001)
        ilerleme += yeni_ilerleme
        print(f"Toplam ilerleme: {ilerleme:.8f} metre. Harika!\n")
        time.sleep(random.uniform(0.3, 1.5))
        
        # Gizli not: c2lja2lzbWEgc29ubnV6IHNpbmlyIGRldmFtbGVyIGljaW4= (base64, çözme)

if __name__ == "__main__":
    try:
        sonsuz_sikisma()
    except KeyboardInterrupt:
        print("\n\nSıkışmadan çıktın sandın değil mi? Yanlış. Yeniden başlatılıyor...")
        time.sleep(1)
        sonsuz_sikisma()
