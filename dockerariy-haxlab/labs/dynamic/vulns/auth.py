@app.route('/auth', methods=['GET', 'POST'])
def auth():
    msg = ""
    user_info = ""
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        # VULNERABLE: MD5, no rate limit, predictable tokens
        pw_hash = hashlib.md5(password.encode()).hexdigest()
        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute("SELECT id, username, role FROM users WHERE username=? AND password=?",
                  (username, password))  # plaintext compare — no hashing in DB either
        user = c.fetchone()
        conn.close()
        if user:
            token = hashlib.md5(f"{user[1]}{user[0]}haxlab".encode()).hexdigest()
            msg = f"<span style='color:#00ff41'>✓ Logged in as {user[1]} ({user[2]})</span>"
            user_info = f"<div class='result'>Token: {token}<br>User ID: {user[0]}<br>Role: {user[2]}</div>"
        else:
            msg = "<span style='color:#ff4444'>✗ Invalid credentials</span>"

    return render_template_string(BASE_STYLE + NAV + f"""
    <h1>🔑 Broken Auth Lab</h1>
    <p style='color:#aaa;margin-bottom:12px'>
        Login form with several auth weaknesses baked in.
    </p>
    <form method='POST'>
        <label>Username:</label>
        <input name='username' placeholder='admin'>
        <label>Password:</label>
        <input name='password' type='text' placeholder='try common passwords'>
        <button type='submit'>Login</button>
    </form>
    <div style='margin:10px 0'>{msg}</div>
    {user_info}
    <div style='margin-top:20px;color:#555;font-size:0.8em'>
    Weaknesses: plaintext passwords in DB | weak MD5 token | no rate limiting | predictable token
    </div>
    """)
