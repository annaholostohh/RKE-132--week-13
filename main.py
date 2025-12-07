from animal import Cat, Dog

# Loome loomad 
minu_kass = Cat("Miisu")
minu_koer = Dog("Muki")
naabri_koer = Dog("Pauka")

print("--- 1. Koer näeb teist koera ---")
minu_koer.dog_sees(naabri_koer)

print("\n--- 2. Koer näeb kassi ---")
minu_koer.dog_sees(minu_kass)

print("\n--- 3. Kass näeb koera (ÜLESANNE) ---")
# Siin peab kass sisisema 
minu_kass.cat_sees(minu_koer)