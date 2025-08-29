import streamlit as st

st.set_page_config(page_title="Aplikasi Multi-Fitur", page_icon="🧮", layout="centered")

st.title("🧮 Aplikasi Streamlit Multi-Fitur")
st.write("Aplikasi ini memiliki 3 fitur utama: **Kalkulator**, **Konversi Suhu**, dan **Deret Fibonacci**. Silakan pilih di menu sidebar.")

menu = st.sidebar.radio("📌 Pilih Fitur", ["Kalkulator ➕", "Konversi Suhu 🌡️", "Deret Fibonacci 🔢"])

if menu == "Kalkulator ➕":
    st.header("Kalkulator Sederhana")
    st.caption("Masukkan dua angka lalu pilih operator untuk menghitung.")

    col1, col2 = st.columns(2)
    with col1:
        a = st.number_input("🔢 Angka Pertama", value=0.0)
    with col2:
        b = st.number_input("🔢 Angka Kedua", value=0.0)

    operator = st.selectbox("⚙️ Pilih Operator", ["+", "-", "*", "/"])

    if st.button("Hitung", use_container_width=True):
        if operator == "+":
            hasil = a + b
        elif operator == "-":
            hasil = a - b
        elif operator == "*":
            hasil = a * b
        elif operator == "/":
            hasil = a / b if b != 0 else "Error: Pembagian dengan nol!"
        st.success(f"✅ Hasil: **{hasil}**")

elif menu == "Konversi Suhu 🌡️":
    st.header("Konversi Suhu")
    st.caption("Masukkan nilai suhu, pilih satuan asal dan tujuan, lalu klik konversi.")

    nilai = st.number_input("🌡️ Masukkan Nilai Suhu", value=0.0)
    col1, col2 = st.columns(2)
    with col1:
        satuan_asal = st.selectbox("Dari Satuan", ["Celcius", "Reamur", "Fahrenheit"])
    with col2:
        satuan_tujuan = st.selectbox("Ke Satuan", ["Celcius", "Reamur", "Fahrenheit"])

    def konversi_suhu(nilai, asal, tujuan):
        if asal == "Celcius":
            if tujuan == "Reamur":
                return (4/5) * nilai
            elif tujuan == "Fahrenheit":
                return (9/5) * nilai + 32
            else:
                return nilai
        elif asal == "Reamur":
            if tujuan == "Celcius":
                return (5/4) * nilai
            elif tujuan == "Fahrenheit":
                return (9/4) * nilai + 32
            else:
                return nilai
        elif asal == "Fahrenheit":
            if tujuan == "Celcius":
                return (5/9) * (nilai - 32)
            elif tujuan == "Reamur":
                return (4/9) * (nilai - 32)
            else:
                return nilai

    if st.button("Konversi", use_container_width=True):
        hasil = konversi_suhu(nilai, satuan_asal, satuan_tujuan)
        st.info(f"🌡️ Hasil: **{hasil:.2f} {satuan_tujuan}**")

elif menu == "Deret Fibonacci 🔢":
    st.header("Deret Fibonacci")
    st.caption("Masukkan jumlah n untuk menampilkan n angka pertama dalam deret Fibonacci.")

    n = st.number_input("Masukkan jumlah n", min_value=1, max_value=100, step=1)

    def fibonacci(n):
        deret = [0, 1]
        for i in range(2, n):
            deret.append(deret[i-1] + deret[i-2])
        return deret[:n]

    if st.button("Generate", use_container_width=True):
        deret = fibonacci(int(n))
        st.write("🔢 Deret Fibonacci:")
        st.success(deret)
