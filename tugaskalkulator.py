import streamlit as st

st.title("Aplikasi Multi-Fitur dengan Streamlit")
menu = st.sidebar.selectbox("Pilih Fitur:", ["Kalkulator", "Konversi Suhu", "Fibonacci"])

if menu == "Kalkulator":
    st.header("Kalkulator Sederhana")

    a = st.number_input("Masukkan angka pertama", value=0)
    b = st.number_input("Masukkan angka kedua", value=0)

    operasi = st.selectbox("Pilih operator", ["+", "-", "*", "/"])

    if st.button("Hitung"):
        if operasi == "+":
            hasil = a + b
        elif operasi == "-":
            hasil = a - b
        elif operasi == "*":
            hasil = a * b
        elif operasi == "/":
            if b != 0:
                hasil = a / b
            else:
                hasil = "Error: Pembagian dengan nol!"
        st.success(f"Hasil: {hasil}")

if menu == "Konversi Suhu":
    st.header("Konversi Suhu")

    nilai = st.number_input("Masukkan nilai suhu", value=0)
    satuan_asal = st.selectbox("Dari", ["celcius", "reamur", "fahrenheit"])
    satuan_tujuan = st.selectbox("ke", ["celcius", "reamur", "fahrenheit"]) 

    if st.button("konversi"):
        hasil = None 

        # konversi ke celcius dulu
        if satuan_asal == "celcius":
            c = nilai 
        elif satuan_asal == "reamur": 
            c = nilai * 5/4
        elif satuan_asal == "fahrenheit":
            c = (nilai - 32) * 5/9

        # lalu konversi dari celcius ke tujuan
        if satuan_tujuan == "celcius":
            hasil = c
        elif satuan_tujuan == "reamur":
            hasil = c * 4/5
        elif satuan_tujuan == "fahrenheit":
            hasil = (c * 9/5) +32

        st.success(f"Hasil: {hasil:.2f} {satuan_tujuan}")

if menu == "Fibonacci":
    st.header("Deret Fibonacci")

    n = st.number_input("masukkan jumlah bilangan", min_value=1, step=1)

    if st.button("Tampilkan"):
        fib = [0,1]
        for i in range(2, int(n)):
            fib.append(fib[i-1] + fib[i-2])

        st.write(f"Deret Fibonacci {n} bilangan:")
        st.success(fib)    