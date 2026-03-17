@app.route('/idor', methods=['GET'])
def idor():
    user_id = request.args.get('id', '2')
    result = ""
    # VULNERABLE: no authorization check — any user ID returns that user's data
    try:
        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute("SELECT id, username, role FROM users WHERE id = ?", (user_id,))
        user = c.fetchone()
        c.execute("SELECT content FROM notes WHERE user_id = ?", (user_id,))
        notes = c.fetchall()
        conn.close()
        if user:
            result = f"User: {user}\nNotes:\n" + "\n".join(n[0] for n in notes)
        else:
            result = "User not found."
    except Exception as e:
        result = f"Error: {e}"

    return render_template_string(BASE_STYLE + NAV + f"""
    <h1>🔓 IDOR Lab</h1>
    <p style='color:#aaa;margin-bottom:12px'>
        "My Profile" page. Currently logged in as user <b>id=2</b> (alice).
        But what if you change the ID?
    </p>
    <div style='margin-bottom:12px'>
        <a href='/idor?id=1'>User 1</a> |
        <a href='/idor?id=2'>User 2</a> |
        <a href='/idor?id=3'>User 3</a>
    </div>
    <div class='result'><b>Viewing profile id={user_id}:</b><br>{result}</div>
    """)
