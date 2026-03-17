@app.route('/csrf', methods=['GET', 'POST'])
def csrf():
    msg = ""
    if request.method == 'POST':
        new_pass = request.form.get('new_password', '')
        user_id = request.form.get('user_id', '2')
        # VULNERABLE: no CSRF token, no origin/referer check
        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute("UPDATE users SET password=? WHERE id=?", (new_pass, user_id))
        conn.commit()
        conn.close()
        msg = f"<span style='color:#00ff41'>Password updated for user {user_id}</span>"
    return render_template_string(BASE_STYLE + NAV + f"""
    <h1>🎭 CSRF Lab</h1>
    <p style='color:#aaa;margin-bottom:12px'>Password change with no CSRF token. Triggerable from any origin.</p>
    <form method='POST'>
        <input type='hidden' name='user_id' value='2'>
        <label>New Password:</label>
        <input name='new_password' placeholder='newpassword'>
        <button type='submit'>Change</button>
    </form>
    {'<div class="result">' + msg + '</div>' if msg else ''}
    <div style='margin-top:20px;color:#555;font-size:0.8em'>Exploit: auto-submitting cross-origin form, no SameSite cookie</div>
    """)
