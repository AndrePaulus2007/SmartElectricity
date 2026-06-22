from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    hasil = []
    total_energi = 0
    total_biaya = 0
    perangkat_terboros = None
    sisa_token = None

    hari = 30
    tarif = 1444.70
    token_awal = ""

    data_input = [
        {"nama": "", "daya": "", "jam": ""}
    ]

    if request.method == "POST":

        hari = int(request.form["hari"])
        tarif = float(request.form["tarif"])

        token_awal = request.form.get("token_awal", "")

        nama_list = request.form.getlist("nama[]")
        daya_list = request.form.getlist("daya[]")
        jam_list = request.form.getlist("jam[]")

        data_input = []

        biaya_terbesar = 0

        for nama, daya, jam in zip(
            nama_list,
            daya_list,
            jam_list
        ):

            data_input.append({
                "nama": nama,
                "daya": daya,
                "jam": jam
            })

            if nama and daya and jam:

                daya = float(daya)
                jam = float(jam)

                energi = (
                    daya * jam * hari
                ) / 1000

                biaya = energi * tarif

                item = {
                    "nama": nama,
                    "energi": round(energi, 2),
                    "biaya": round(biaya, 0)
                }

                hasil.append(item)

                total_energi += energi
                total_biaya += biaya

                if biaya > biaya_terbesar:
                    biaya_terbesar = biaya
                    perangkat_terboros = item

        if token_awal.strip():

            token_awal_float = float(token_awal)

            sisa_token = round(
                token_awal_float - total_biaya,
                0
            )

    return render_template(
        "index.html",
        hasil=hasil,
        total_energi=round(total_energi, 2),
        total_biaya=round(total_biaya, 0),
        perangkat_terboros=perangkat_terboros,
        sisa_token=sisa_token,
        hari=hari,
        tarif=tarif,
        token_awal=token_awal,
        data_input=data_input,
        tanggal=datetime.now().strftime("%d-%m-%Y")
    )

if __name__ == "__main__":
    app.run(debug=True)