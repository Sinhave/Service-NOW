from flask import Flask, render_template, request, jsonify, send_file
import pandas as pd
from io import BytesIO

app = Flask(__name__)

# In-memory storage for tickets
tickets_db = {
    "ave": {
        "email": "ave@example.com",
        "tickets": [
            {
                "number": "INC001",
                "name":"Aveek Simha",
                "type": "incident",
                "state": "WA",
                "status": "completed",
                "summary": "Sample ticket 1",
                "sys_id": "sys001"
            },
            {
                "number": "INC002",
                "type": "incident",
                "state": "completed",
                "status": "completed",
                "summary": "Sample ticket 2",
                "sys_id": "sys002"
            },
            {
                "number": "INC003",
                "type": "incident",
                "state": "completed",
                "status": "completed",
                "summary": "Sample ticket 3",
                "sys_id": "sys003"
            },
            {
                "number": "INC004",
                "type": "incident",
                "state": "completed",
                "status": "completed",
                "summary": "Sample ticket 4",
                "sys_id": "sys004"
            },
            {
                "number": "INC005",
                "type": "incident",
                "state": "completed",
                "status": "completed",
                "summary": "Sample ticket 5",
                "sys_id": "sys005"
            }
        ]
    }
}


def get_user_tickets(login_id: str):
    user_data = tickets_db.get(login_id, {})
    user_tickets = user_data.get("tickets", [])
    summary = {
        "user": login_id,
        "total_tickets": len(user_tickets),
        "tickets": user_tickets,
    }
    return summary, None


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/users", methods=["GET"])
def api_users():
    return jsonify({"users": list(tickets_db.keys())})


@app.route("/api/tickets", methods=["POST"])
def api_tickets():
    data = request.get_json(force=True)
    login_id = data.get("user_id") or data.get("login_id")
    if not login_id:
        return jsonify({"error": "Please provide user_id in JSON payload."}), 400

    try:
        summary, error = get_user_tickets(login_id)
    except Exception as exc:
        return jsonify({"error": "Failed to retrieve tickets.", "details": str(exc)}), 500

    if error:
        return jsonify(error), 404

    return jsonify(summary)


@app.route("/api/add_user", methods=["POST"])
def add_user():
    data = request.get_json(force=True)
    user_id = data.get("user_id")
    email = data.get("email")
    ticket_number = data.get("ticket_number")
    ticket_type = data.get("ticket_type")
    ticket_state = data.get("ticket_state")
    ticket_status = data.get("ticket_status")
    summary = data.get("summary", "New ticket")

    if not user_id:
        return jsonify({"error": "user_id is required."}), 400

    if email:
        # Adding a new user
        if user_id in tickets_db:
            return jsonify({"error": "User already exists."}), 400
        tickets_db[user_id] = {"email": email, "tickets": []}
        return jsonify({"message": "User added successfully."})

    # Adding a ticket to existing user
    if not all([ticket_number, ticket_type, ticket_state, ticket_status]):
        return jsonify({"error": "All ticket fields are required."}), 400

    if user_id not in tickets_db:
        return jsonify({"error": "User not found. Add user first."}), 404

    ticket = {
        "number": ticket_number,
        "type": ticket_type,
        "state": ticket_state,
        "status": ticket_status,
        "summary": summary,
        "sys_id": f"sys{len(tickets_db[user_id]['tickets']) + 1}"
    }
    tickets_db[user_id]["tickets"].append(ticket)

    return jsonify({"message": "Ticket added successfully."})


@app.route("/api/remove_user", methods=["POST"])
def remove_user():
    data = request.get_json(force=True)
    user_id = data.get("user_id")
    if not user_id:
        return jsonify({"error": "Please provide user_id."}), 400

    if user_id not in tickets_db:
        return jsonify({"error": "User not found."}), 404

    tickets_db.pop(user_id)
    return jsonify({"message": f"User {user_id} removed successfully."})


@app.route("/api/export_excel", methods=["GET"])
def export_excel():
    user_id = request.args.get("user_id")
    if not user_id or user_id not in tickets_db:
        return jsonify({"error": "User not found or no user_id provided."}), 400

    tickets = tickets_db[user_id]["tickets"]
    df = pd.DataFrame(tickets)
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Tickets')
    output.seek(0)

    return send_file(output, download_name=f'{user_id}_tickets.xlsx', as_attachment=True)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
