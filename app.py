import streamlit as st

# Inisialisasi skor di session state
if "score" not in st.session_state:
    st.session_state.score = {
        "programmer": 0,
        "designer": 0,
        "data": 0,
        "fullstack": 0
    }
# Inisialisasi variabel konfirmasi kembali
    if "confirm_back" not in st.session_state:
        st.session_state.confirm_back = False

# Mengatur halaman
if "page" not in st.session_state:
    st.session_state.page = 1

# Fungsi untuk menampilkan judul aplikasi
def app_title():
    st.title("Career Finder Terbaik 😎 - Cari Profesi Digital yang Cocok Untukmu!!")

# Fungsi untuk menampilkan tombol kembali dengan konfirmasi
def back_button():
    if st.button("⬅ Back"):
        if not st.session_state.confirm_back:
            st.session_state.confirm_back = True
            st.error("Apakah kamu yakin ingin kembali ke halaman sebelumnya? Tindakan ini akan menyebabkan hilangnya jawaban yang sudah kamu isi sebelumnya sehingga kamu perlu mengisi kembali pertanyaan sebelumnya dan pertanyaan berikutnya. Jika iya, klik Back sekali lagi.")
        else:
            st.session_state.page -= 1
            st.session_state.confirm_back = False
            st.rerun()

#halaman 1: Input Nama dan Zodiak
if st.session_state.page == 1:
    app_title()
    st.header("Selamat datang di Career Finder Terbaik! :tada:")

    nama = st.text_input("Masukkan nama kamu:")
    zodiac = st.selectbox("Pilih zodiak kamu:", [
    "♈ Aries",
    "♉ Taurus",
    "♊ Gemini",
    "♋ Cancer",
    "♌ Leo",
    "♍ Virgo",
    "♎ Libra",
    "♏ Scorpio",
    "♐ Sagittarius",
    "♑ Capricorn",
    "♒ Aquarius",
    "♓ Pisces"])

    # Tombol untuk melanjutkan ke kuis
    if st.button("Lanjut ke Kuis"):
        if nama.strip() == "":
            st.warning("Nama tidak boleh kosong.")
        else:
            st.session_state.nama = nama
            st.session_state.zodiac = zodiac
            st.session_state.page = 2

    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExd3M3Z3YwMHFpMzBuMmJ6eHFwZWk5NHY0YTN4b3Zoandrdjh3YzV3bSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/Kf0OnhCss3AO0Kema1/giphy.gif", width=300)

#halaman 2: Pertanyaan 1
elif st.session_state.page == 2:
    app_title()
    st.header("1. Bagian mana yang paling kamu nikmati saat mengerjakan tugas digital?")
    q1 = st.radio("Pilih satu:", [ 
        "Menyusun logika dan memecahkan error",
        "Mendesain tampilan agar enak dilihat",
        "Menganalisis data untuk menemukan pola"
        ], key="q1")

    back_button()

    # Tombol untuk menambah skor dan melanjutkan ke pertanyaan berikutnya
    if st.button("Lanjut ke Pertanyaan 2"):
        if q1 == "Menyusun logika dan memecahkan error":
            st.session_state.score["programmer"] += 1
        elif q1 == "Mendesain tampilan agar enak dilihat":
            st.session_state.score["designer"] += 1
        elif q1 == "Menganalisis data untuk menemukan pola":
            st.session_state.score["data"] += 1

        st.session_state.page = 3


#halaman 3: Pertanyaan 2
elif st.session_state.page == 3:
    app_title()
    st.header("2. Jika diberi proyek aplikasi sederhana, kamu akan fokus pada?")
    q2 = st.radio("Pilih satu:", [
        "Fungsionalitas dan alur program",
        "Tampilan dan pengalaman pengguna",
        "Data yang dikumpulkan dan diolah"
        ], key="q2")
    
    back_button()

    # Tombol untuk menambah skor dan melanjutkan ke pertanyaan berikutnya
    if st.button("Lanjut ke Pertanyaan 3"):
        if q2 == "Fungsionalitas dan alur program":
            st.session_state.score["programmer"] += 1
        elif q2 == "Tampilan dan pengalaman pengguna":
            st.session_state.score["designer"] += 1
        elif q2 == "Data yang dikumpulkan dan diolah":
            st.session_state.score["data"] += 1

        st.session_state.page = 4


#halaman 4: Pertanyaan 3
elif st.session_state.page == 4:
    app_title()
    st.header("3. Kamu merasa paling nyaman bekerja dengan?")
    q3 = st.radio("Pilih satu:", [
       "Kode dan struktur logika",
       "Warna, layout, dan visual",
       "Angka, grafik, dan statistik"
        ], key="q3")
    
    back_button()

    # Tombol untuk melihat hasil
    if st.button("Lihat Hasil"):
        if q3 == "Kode dan struktur logika":
            st.session_state.score["programmer"] += 1
        elif q3 == "Warna, layout, dan visual":
            st.session_state.score["designer"] += 1
        elif q3 == "Angka, grafik, dan statistik":
            st.session_state.score["data"] += 1
        
        st.session_state.page = 5

#halaman 5: Menampilkan Hasil
elif st.session_state.page == 5:
    st.balloons()
    app_title()
    st.header("Hasil Kuis Kamu!!")

    # Menentukan hasil berdasarkan skor tertinggi
    if st.session_state.score["programmer"] > st.session_state.score["designer"] and st.session_state.score["programmer"] > st.session_state.score["data"]:
        hasil = "programmer"
    elif st.session_state.score["designer"] > st.session_state.score["programmer"] and st.session_state.score["designer"] > st.session_state.score["data"]:
        hasil = "designer"
    elif st.session_state.score["data"] > st.session_state.score["programmer"] and st.session_state.score["data"] > st.session_state.score["designer"]:
        hasil = "data"
    else:
        hasil = "fullstack"

    # Menampilkan hasil kepada pengguna
    st.write(f"Halo, {st.session_state.nama} ({st.session_state.zodiac})!")
    st.write("Berikut adalah hasil kuis kamu setelah melihat hasil jawaban kamu:")

    if hasil == "programmer":
        st.success("Profesi Cocok --> Programmer / Software Engineer:"
                   " Kamu memiliki logika yang kuat dan suka memecahkan masalah!")
        st.image("https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExNTMwdWVub284Y3QzNGdzemt4NWxnMDV1czllaWpkdjhzMDN2OXZqcyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/3oKIPnAiaMCws8nOsE/giphy.gif")

    elif hasil == "designer":
        st.success("Profesi Cocok --> UI/UX Designer:"
                   " Kamu memiliki jiwa seni dan kreativitas yang tinggi!")
        st.image("https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExaWt6M3U5b3lsMTZrNWJ0YmsyNnlsZm95M2dtemYzbWVocTNqa2F5OCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/kAirKdxRPUdOw/giphy.gif")
    elif hasil == "data":
        st.success("Profesi Cocok --> Data Analyst / Data Scientist:"
                   " Kamu memiliki ketertarikan yang kuat pada analisis data dan statistik!")
        st.image("https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExNmt2ZXFwaHZhaXllenN3ZXdiOGFwN2xvand6b283Nng0eTB5ZmtidCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/wUbpJHrrnNgUpOkYbS/giphy.gif")
    elif hasil == "fullstack":
        st.success("Profesi Cocok --> Fullstack Developer:"
                   " Kamu memiliki minat yang seimbang di berbagai bidang digital!")
        st.image("https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExNTN2Z2p1ZmowMjc3eGs3YzVvNHQ1Y3l0bXI4OWE4NXk0eXJmNWV2biZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/QpVUMRUJGokfqXyfa1/giphy.gif")