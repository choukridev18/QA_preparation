from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "qa-prep-announcements"

announcements: list[dict] = []
next_id: int = 1

CATEGORY_LABELS = {
    "rh": "RH",
    "it": "IT",
    "general": "Général",
}


@app.route("/")
def board():
    category = request.args.get("category", "")
    if category:
        visible = [a for a in announcements if a["category"] == category]
    else:
        visible = announcements

    flash_success = session.pop("flash_success", None)
    return render_template(
        "board.html",
        announcements=visible,
        category_filter=category,
        total=len(visible),
        all_total=len(announcements),
        flash_success=flash_success,
        category_labels=CATEGORY_LABELS,
    )


@app.route("/publish", methods=["POST"])
def publish():
    global next_id
    title = request.form.get("title", "").strip()
    category = request.form.get("category", "general")
    body = request.form.get("body", "").strip()

    if not title or not body:
        session["flash_success"] = None
        return redirect("/")

    if category not in CATEGORY_LABELS:
        category = "general"

    announcements.append(
        {
            "id": next_id,
            "title": title,
            "category": category,
            "body": body,
        }
    )
    next_id += 1
    session["flash_success"] = "Annonce publiée avec succès."
    return redirect("/")


@app.route("/reset", methods=["POST"])
def reset():
    global announcements, next_id
    announcements.clear()
    next_id = 1
    session.pop("flash_success", None)
    return "", 204


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5001)