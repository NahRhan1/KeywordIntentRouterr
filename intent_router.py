import re

class IntentRouter:
    def __init__(self):
        self.aturan_intent = {
            "KALKULATOR": {"hitung", "tambah", "kurang", "kali", "bagi", "persen", "berapa"},
            "PENCARIAN_DOKUMEN": {"cari", "dokumen", "sop", "catatan", "materi", "penjelasan", "definisi"},
            "CEK_STATUS": {"status", "stok", "pesanan", "jadwal", "ketersediaan", "ready"}
        }

    def deteksi_intent(self, prompt: str) -> dict:
        kata_kata = set(re.findall(r'\b[a-z]+\b', prompt.lower()))
        skor_tertinggi = 0
        intent_terpilih = "OBROLAN_UMUM"

        for nama_intent, kata_kunci in self.aturan_intent.items():
            cocok = len(kata_kata & kata_kunci)
            if cocok > skor_tertinggi:
                skor_tertinggi = cocok
                intent_terpilih = nama_intent

        return {
            "input_user": prompt,
            "route_tujuan": intent_terpilih,
            "confidence_score": skor_tertinggi
        }

if __name__ == "__main__":
    router = IntentRouter()
    daftar_uji = [
        "Tolong cari penjelasan materi overfitting di dokumen kuliah",
        "Hitung berapa total kalau beli 3 porsi?",
        "Cek stok pesanan hari ini masih ready atau habis?",
        "Halo selamat malam, apa kabar?"
    ]

    for teks in daftar_uji:
        print(router.deteksi_intent(teks))