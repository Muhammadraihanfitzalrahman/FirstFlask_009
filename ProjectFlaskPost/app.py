from flask import Flask, render_template, request

app = Flask(__name__)

# List untuk menampung data mahasiswa (Database sementara)
data_mahasiswa = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Mengambil data dari form berdasarkan atribut 'name' di HTML
        nama_input = request.form.get('nama')
        nim_input = request.form.get('nim')
        jurusan_input = request.form.get('jurusan')
        
        # Simpan data hanya jika input Nama dan NIM tidak kosong
        if nama_input and nim_input:
            data_mahasiswa.append({
                "nama": nama_input,
                "nim": nim_input,
                "jurusan": jurusan_input
            })

    return render_template("index.html", mahasiswa=data_mahasiswa)

if __name__ == '__main__':
    app.run(debug=True)