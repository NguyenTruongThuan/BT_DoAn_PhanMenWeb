from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect("news.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/news")
def news_list():
    conn = get_db_connection()
    news = conn.execute("SELECT * FROM news ORDER BY created_at DESC").fetchall()
    conn.close()
    return render_template("news_list.html", news=news)

@app.route("/news/<int:id>")
def news_detail(id):
    conn = get_db_connection()
    article = conn.execute("SELECT * FROM news WHERE id=?", (id,)).fetchone()
    conn.close()
    return render_template("news_detail.html", article=article)

@app.route("/create", methods=["GET", "POST"])
def create_news():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]
        image = request.form["image"]

        conn = get_db_connection()
        conn.execute("INSERT INTO news (title, content, image) VALUES (?, ?, ?)",
                     (title, content, image))
        conn.commit()
        conn.close()
        return redirect(url_for("news_list"))
    return render_template("create.html")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_news(id):
    conn = get_db_connection()
    article = conn.execute("SELECT * FROM news WHERE id=?", (id,)).fetchone()

    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]
        image = request.form["image"]
        conn.execute("UPDATE news SET title=?, content=?, image=? WHERE id=?",
                     (title, content, image, id))
        conn.commit()
        conn.close()
        return redirect(url_for("news_list"))

    conn.close()
    return render_template("edit.html", article=article)

@app.route("/delete/<int:id>", methods=["GET", "POST"])
def delete_news(id):
    conn = get_db_connection()
    article = conn.execute("SELECT * FROM news WHERE id=?", (id,)).fetchone()

    if request.method == "POST":
        conn.execute("DELETE FROM news WHERE id=?", (id,))
        conn.commit()
        conn.close()
        return redirect(url_for("news_list"))

    conn.close()
    return render_template("delete.html", article=article)

if __name__ == "__main__":
    app.run(debug=True)
