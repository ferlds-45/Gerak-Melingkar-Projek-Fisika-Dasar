import math
import csv
import os
import tkinter as tk

def input_angka(pesan):
    while True:
        teks = input(pesan).strip().replace(",", ".")
        try:
            nilai = float(teks)
        except ValueError:
            print("Input bukan angka, coba lagi.")
            continue
        if nilai <= 0:
            print("Nilai harus lebih dari 0.")
            continue
        return nilai


def hitung_gmb(r, T, m):
    f = 1 / T                 # frekuensi (Hz)
    w = 2 * math.pi / T       # kecepatan sudut (rad/s)
    v = w * r                 # kecepatan linear (m/s)
    a = v ** 2 / r            # percepatan sentripetal (m/s^2)
    F = m * a                 # gaya sentripetal (N)
    return {
        "Frekuensi (Hz)": f,
        "Kecepatan sudut (rad/s)": w,
        "Kecepatan linear (m/s)": v,
        "Percepatan sentripetal (m/s^2)": a,
        "Gaya sentripetal (N)": F,
    }


def tampilkan_hasil(hasil):
    print("\n--- HASIL PERHITUNGAN ---")
    for nama in hasil:
        print(nama + " : " + str(round(hasil[nama], 2)))


def hitung_posisi(r, T, jumlah_titik):
    w = 2 * math.pi / T
    data = []
    for i in range(jumlah_titik + 1):
        t = i * T / jumlah_titik          # waktu dibagi rata dalam 1 putaran
        sudut = w * t
        data.append({
            "t (s)": round(t, 2),
            "sudut (derajat)": round(math.degrees(sudut), 1),
            "x (m)": round(r * math.cos(sudut), 2),
            "y (m)": round(r * math.sin(sudut), 2),
        })
    return data


def tampilkan_posisi(data):
    print("\n--- POSISI BENDA DALAM 1 PUTARAN ---")
    print("t (s)\tsudut\tx (m)\ty (m)")
    for baris in data:
        print(str(baris["t (s)"]) + "\t" + str(baris["sudut (derajat)"]) + "\t"
              + str(baris["x (m)"]) + "\t" + str(baris["y (m)"]))


def simpan_csv(data, nama_file):
    with open(nama_file, "w", newline="", encoding="utf-8") as f:
        penulis = csv.DictWriter(f, fieldnames=list(data[0].keys()))
        penulis.writeheader()
        penulis.writerows(data)
    print("Data disimpan ke file '" + nama_file + "'.")


def simulasi_gmb_tkinter(r_meter, T, fps=30, durasi_putaran=2):
    w = 2 * math.pi / T
    total_waktu = durasi_putaran * T
    dt = 1 / fps

    lebar, tinggi = 500, 500
    cx, cy = lebar // 2, tinggi // 2
    # Skala piksel agar lintasan muat di layar
    skala = min(lebar, tinggi) * 0.35 / r_meter
    r_px = r_meter * skala

    root = tk.Tk()
    root.title("Simulasi Gerak Melingkar Beraturan (GMB)")

    canvas = tk.Canvas(root, width=lebar, height=tinggi, bg="white")
    canvas.pack()

    # Gambar lintasan lingkaran dan pusat
    canvas.create_oval(cx - r_px, cy - r_px, cx + r_px, cy + r_px, outline="gray", dash=(4, 4))
    canvas.create_oval(cx - 4, cy - 4, cx + 4, cy + 4, fill="black")

    # Gambar benda (titik merah) dan jari-jari
    radius_benda = 8
    garis_r = canvas.create_line(cx, cy, cx + r_px, cy, fill="blue")
    benda = canvas.create_oval(
        cx + r_px - radius_benda, cy - radius_benda,
        cx + r_px + radius_benda, cy + radius_benda,
        fill="red", outline="red"
    )
    teks_info = canvas.create_text(15, 15, anchor="nw", text="", fill="black")

    t_sekarang = 0.0

    def perbarui():
        nonlocal t_sekarang
        if t_sekarang > total_waktu:
            canvas.itemconfig(teks_info, text=f"Selesai ({durasi_putaran} putaran)")
            return

        sudut = w * t_sekarang
        x_m = r_meter * math.cos(sudut)
        y_m = r_meter * math.sin(sudut)

        # Koordinat canvas: sumbu y ke bawah, jadi tanda y dibalik
        px = cx + x_m * skala
        py = cy - y_m * skala

        canvas.coords(garis_r, cx, cy, px, py)
        canvas.coords(
            benda,
            px - radius_benda, py - radius_benda,
            px + radius_benda, py + radius_benda
        )
        canvas.itemconfig(
            teks_info,
            text=f"t = {t_sekarang:.2f} s | sudut = {math.degrees(sudut) % 360:.1f}° | (x={x_m:.2f} m, y={y_m:.2f} m)"
        )

        t_sekarang += dt
        root.after(int(dt * 1000), perbarui)

    perbarui()
    root.mainloop()

def main():
    print("=== PROGRAM GERAK MELINGKAR BERATURAN ===")
    while True:
        print("\nMenu:")
        print("1. Hitung besaran GMB")
        print("2. Tabel posisi benda (1 putaran)")
        print("3. Simulasi Gerak Melingkar")
        print("4. Keluar")
        pilihan = input("Pilih menu (1/2/3): ").strip()

        if pilihan == "1":
            r = input_angka("Jari-jari (m)    : ")
            T = input_angka("Periode (s)      : ")
            m = input_angka("Massa benda (kg) : ")
            tampilkan_hasil(hitung_gmb(r, T, m))

        elif pilihan == "2":
            r = input_angka("Jari-jari (m) : ")
            T = input_angka("Periode (s)   : ")
            data = hitung_posisi(r, T, 8)
            tampilkan_posisi(data)
            simpan = input("\nSimpan ke CSV? (y/n): ").strip().lower()
            if simpan == "y":
                folder = os.path.dirname(os.path.abspath(__file__))
                simpan_csv(data, os.path.join(folder, "posisi.csv"))

        elif pilihan == "3":
             r = input_angka("Jari-jari (m) : ")
            T = input_angka("Periode (s)   : ")
            simulasi_gmb_tkinter(r, T)

        elif pilihan == "4":
            print("Terima kasih!")
            break
            
        else:
            print("Pilihan tidak valid.")


main()
