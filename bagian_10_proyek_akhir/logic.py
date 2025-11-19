def validasi_input(teks):
    return teks.strip() != ""

def hitung_statistik(data):
    total = len(data)
    selesai = sum(1 for _, _, status in data if status == "selesai")
    return total, selesai
