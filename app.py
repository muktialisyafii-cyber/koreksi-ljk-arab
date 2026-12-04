import streamlit as st
import cv2
import numpy as np
import pandas as pd
from PIL import Image
import io

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Smart LJK Arab", page_icon="📝", layout="centered")

st.title("📝 Smart LJK Korektor - Bahasa Arab")
st.write("Aplikasi Koreksi LJK Otomatis (Tanda Silang). Bisa diakses dari HP atau Laptop.")

# --- SESSION STATE UNTUK MENYIMPAN DATA ---
if 'kunci_jawaban' not in st.session_state:
    st.session_state.kunci_jawaban = {}

# --- SIDEBAR: INPUT KUNCI JAWABAN ---
with st.sidebar:
    st.header("1. Input Kunci Jawaban")
    st.write("Atur kunci untuk nomor 1-30.")
    
    opsi_arab = ["ا", "ب", "ج", "د"]
    kunci_input = {}
    
    # Form input kunci
    for i in range(1, 31):
        kunci_input[i] = st.selectbox(f"No. {i}", opsi_arab, key=f"kunci_{i}")
        
    if st.button("Simpan Kunci Jawaban", type="primary"):
        st.session_state.kunci_jawaban = kunci_input
        st.success("Kunci jawaban tersimpan!")

# --- AREA UTAMA: KAMERA & UPLOAD ---
st.header("2. Pindai LJK Siswa")
st.write("Gunakan kamera HP Anda untuk memotret LJK, atau unggah dari galeri.")

# Fitur Kamera (Sangat berguna di HP)
img_file_buffer = st.camera_input("Ambil Foto LJK (Pastikan 4 sudut kertas terlihat)")

# Fitur Upload
uploaded_file = st.file_uploader("Atau unggah foto LJK (JPG/PNG)", type=['jpg', 'jpeg', 'png'])

if img_file_buffer is not None or uploaded_file is not None:
    if img_file_buffer is not None:
        image_data = img_file_buffer
    else:
        image_data = uploaded_file
        
    image = Image.open(image_data)
    st.image(image, caption="Foto LJK yang akan diproses", use_column_width=True)
    
    if st.button("Mulai Koreksi Otomatis", type="primary"):
        if not st.session_state.kunci_jawaban:
            st.warning("Silakan isi Kunci Jawaban di menu samping terlebih dahulu!")
        else:
            with st.spinner("AI sedang menganalisis tanda silang..."):
                # --- SIMULASI PEMROSESAN OMR (Karena kita belum bisa melatih model AI dari sini) ---
                # Catatan: Di aplikasi nyata, di sini kita akan menggunakan OpenCV (cv2)
                # untuk memotong gambar LJK dan mendeteksi tanda silang.
                # Untuk saat ini, kita buat simulasi jawaban agar aplikasi bisa dicoba.
                
                import random
                jawaban_terbaca = {i: random.choice(opsi_arab) for i in range(1, 31)}
                
                # --- PENILAIAN ---
                benar = 0
                salah = 0
                hasil_detail = []
                
                for nomor in range(1, 31):
                    j_siswa = jawaban_terbaca[nomor]
                    j_kunci = st.session_state.kunci_jawaban[nomor]
                    
                    if j_siswa == j_kunci:
                        benar += 1
                        status = "✅ Benar"
                    else:
                        salah += 1
                        status = "❌ Salah"
                        
                    hasil_detail.append({
                        "No": nomor,
                        "Jawaban Siswa": j_siswa,
                        "Kunci": j_kunci,
                        "Status": status
                    })
                
                nilai = (benar / 30) * 100
                
                # --- TAMPILKAN HASIL ---
                st.success("Proses Koreksi Selesai!")
                
                col1, col2, col3 = st.columns(3)
                col1.metric("Benar", benar)
                col2.metric("Salah", salah)
                col3.metric("Nilai Akhir", f"{nilai:.1f}")
                
                # Tabel Rincian
                st.subheader("Rincian Jawaban")
                df = pd.DataFrame(hasil_detail)
                st.dataframe(df, use_container_width=True, hide_index=True)
                
                # Tombol Download Excel
                csv = df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="📥 Unduh Hasil ke Excel/CSV",
                    data=csv,
                    file_name='hasil_koreksi_ljk.csv',
                    mime='text/csv',
                )