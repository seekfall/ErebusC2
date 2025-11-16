from flask import Flask, request
import os 

app = Flask(__name__)

@app.route('/heartbeat', methods=['POST'])
def heartbeat_register():
    print("Received POST request at /heartbeat")
    data = request.get_json()
    
    print(f"Data received: {data}")
    hostname = data.get('hostname', 'unknown')
    os.makedirs("host/" + hostname, exist_ok=True)

    chemin = f"host/{hostname}/task.txt"
    first_task = "echo 'Hello World'\n"

    if not os.path.exists(chemin):
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(first_task)
        print("Fichier créé et first_task écrit.")
    else:
        with open(chemin, "a", encoding="utf-8") as f:
            
        print("Fichier existant : first_task ajouté.")

    return {'status': 'success', 'received': data}, 200

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000)
    app.run(debug=True)
