from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

DATA = {
    "Andhra Pradesh": {
        "Family": ["Tirupati","Araku Valley","Vizag","Papikondalu","Srisailam",
                   "Horsley Hills","Amaravati","Lepakshi","Belum Caves","Kondaveedu"],
        "Friends": ["Vizag Beach","Rushikonda","RK Beach","Araku","Borra Caves",
                    "Lambasingi","Papikondalu","Kailasagiri","Vizag City","Ananthagiri"],
        "Elder": ["Tirupati","Srisailam","Annavaram","Ahobilam","Mahanandi",
                  "Yaganti","Kanipakam","Simhachalam","Amaravati","Lepakshi"]
    },
    "andhra pradesh": {
        "Family": ["Tirupati","Araku Valley","Vizag","Papikondalu","Srisailam",
                   "Horsley Hills","Amaravati","Lepakshi","Belum Caves","Kondaveedu"],
        "Friends": ["Vizag Beach","Rushikonda","RK Beach","Araku","Borra Caves",
                    "Lambasingi","Papikondalu","Kailasagiri","Vizag City","Ananthagiri"],
        "Elder": ["Tirupati","Srisailam","Annavaram","Ahobilam","Mahanandi",
                  "Yaganti","Kanipakam","Simhachalam","Amaravati","Lepakshi"]
    },
    "ap": {
        "Family": ["Tirupati","Araku Valley","Vizag","Papikondalu","Srisailam",
                   "Horsley Hills","Amaravati","Lepakshi","Belum Caves","Kondaveedu"],
        "Friends": ["Vizag Beach","Rushikonda","RK Beach","Araku","Borra Caves",
                    "Lambasingi","Papikondalu","Kailasagiri","Vizag City","Ananthagiri"],
        "Elder": ["Tirupati","Srisailam","Annavaram","Ahobilam","Mahanandi",
                  "Yaganti","Kanipakam","Simhachalam","Amaravati","Lepakshi"]
    },
    "Tamil Nadu": {
        "Family": ["Ooty","Kodaikanal","Yercaud","Mahabalipuram","Kanyakumari",
                   "Rameswaram","Madurai","Thanjavur","Chennai","Coimbatore"],
        "Friends": ["Chennai","Pondicherry","Ooty","Kodaikanal","Yelagiri",
                    "Coimbatore","Trichy","Salem","ECR Beach","Mahabalipuram"],
        "Elder": ["Rameswaram","Madurai","Thanjavur","Chidambaram","Tiruvannamalai",
                  "Kanchipuram","Velankanni","Palani","Srirangam","Sripuram"]
    },
    "Karnataka": {
        "Family": ["Coorg","Mysore","Chikmagalur","Hampi","Jog Falls",
                   "Udupi","Gokarna","Badami","Belur","Halebidu"],
        "Friends": ["Bangalore","Gokarna","Coorg","Chikmagalur","Hampi",
                    "Dandeli","Jog Falls","Udupi","Murudeshwar","Mangalore"],
        "Elder": ["Dharmasthala","Sringeri","Udupi","Kollur","Melukote",
                  "Nanjangud","Gokarna","Belur","Halebidu","Subramanya"]
    }
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_plan", methods=["POST"])
def get_plan():
    data = request.json
    state = data["state"]
    trip = data["trip"]

    places = DATA[state][trip]
    costs = {place: random.randint(1000, 2000) for place in places}
    total = sum(costs.values())

    return jsonify({
        "places": costs,
        "total": total
    })

if __name__ == "__main__":
    app.run(debug=True)