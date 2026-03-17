@app.route('/sqli', methods=['GET', 'POST'])
def sqli():
    result = ""
    query = ""
    if request.method == 'POST':
        username = request.form.get('username', '')
        # VULNERABLE: direct string interpolation — no parameterization
        query = f"SELECT id, username, role FROM users WHERE username = '{username}'"
        try:
            conn = sqlite3.connect(DB)
            c = conn.cursor()
            c.execute(query)
            rows = c.fetchall()
            conn.close()
            result = "\n".join(str(r) for r in rows) if rows else "No results."
        except Exception as e:
            result = f"DB Error: {e}"

    return render_template_string(BASE_STYLE + NAV + f"""
    <h1>💉 SQL Injection Lab</h1>
    <p style='color:#aaa;margin-bottom:12px'>
        Search users by username. Something feels... unsanitized.
    </p>
    <form method='POST'>
        <label>Username:</label>
        <input name='username' placeholder="Try: admin' OR '1'='1" value='{request.form.get("username","") if request.method=="POST" else ""}'>
        <button type='submit'>Search</button>
    </form>
    {'<div class="result"><b>Query:</b> ' + query + '<br><b>Result:</b><br>' + result + '</div>' if result else ''}
    <div style='margin-top:20px;color:#555;font-size:0.8em'>
    Hints: UNION SELECT | OR 1=1 | comment with --<br>
    Tables: users(id,username,password,role) | notes(id,user_id,content)
    </div>
    """)
