from flask import Flask, request, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route('/trains-between', methods=['GET'])
def trains_between():
    from_station = request.args.get('from')
    to_station = request.args.get('to')
    if not from_station or not to_station:
        return jsonify({"error": "Provide 'from' and 'to' station codes"}), 400

    url = f"https://erail.in/trains-between-stations/{from_station}/{to_station}/"
    headers = {"User-Agent": "Mozilla/5.0"}
    res = requests.get(url, headers=headers)
    if res.status_code != 200:
        return jsonify({"error": "Failed to fetch data"}), 500

    soup = BeautifulSoup(res.text, 'html.parser')
    table = soup.find('table', id='table_id')
    if not table:
        return jsonify({"error": "No data found"}), 404

    trains = []
    rows = table.find_all('tr')[1:15]
    for row in rows:
        cols = row.find_all('td')
        if len(cols) >= 5:
            trains.append({
                "number": cols[0].text.strip(),
                "name": cols[1].text.strip(),
                "from": cols[2].text.strip(),
                "to": cols[3].text.strip(),
                "departure": cols[4].text.strip(),
                "arrival": cols[5].text.strip() if len(cols)>5 else "",
            })
    return jsonify({"trains": trains})

@app.route('/train-schedule', methods=['GET'])
def train_schedule():
    train_number = request.args.get('number')
    if not train_number:
        return jsonify({"error": "Provide train number"}), 400

    url = f"https://erail.in/train/{train_number}/"
    headers = {"User-Agent": "Mozilla/5.0"}
    res = requests.get(url, headers=headers)
    if res.status_code != 200:
        return jsonify({"error": "Failed to fetch schedule"}), 500

    soup = BeautifulSoup(res.text, 'html.parser')
    table = soup.find('table', id='train_route')
    schedule = []
    if table:
        rows = table.find_all('tr')[1:]
        for row in rows:
            cols = row.find_all('td')
            if len(cols)>=4:
                schedule.append({
                    "station": cols[1].text.strip(),
                    "arrival": cols[2].text.strip(),
                    "departure": cols[3].text.strip()
                })
    return jsonify({"schedule": schedule})

@app.route('/live-status', methods=['GET'])
def live_status():
    train_number = request.args.get('number')
    date = request.args.get('date')
    if not train_number or not date:
        return jsonify({"error": "Provide train number and date"}), 400
    return jsonify({"status": f"Live status placeholder for train {train_number} on {date}"})

@app.route('/seat-availability', methods=['GET'])
def seat_availability():
    train_number = request.args.get('number')
    from_station = request.args.get('from')
    to_station = request.args.get('to')
    date = request.args.get('date')
    if not train_number or not from_station or not to_station or not date:
        return jsonify({"error": "Provide train number, from, to, date"}), 400
    return jsonify({"availability": f"Seat availability placeholder for train {train_number} from {from_station} to {to_station} on {date}"})

@app.route('/pnr-status', methods=['GET'])
def pnr_status():
    pnr = request.args.get('pnr')
    if not pnr:
        return jsonify({"error": "Provide PNR number"}), 400
    return jsonify({"pnr": pnr, "status": "PNR status placeholder"})

if __name__ == '__main__':
    app.run()
