from flask import Flask, request, abort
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


@app.route("/getTask")
def getTask():
    path = request.args.get("path")

    if not path:
        abort(400, "Missing path parameter")

    if ".." in path:
        abort(403, "Forbidden")

    try:
        with open(path, "r") as f:
            return f.read()
    except FileNotFoundError:
        abort(404, "File not found")




if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000)
    app.run(debug=True)
