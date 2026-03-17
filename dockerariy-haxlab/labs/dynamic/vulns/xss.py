_xss_store = []

@app.route('/xss', methods=['GET', 'POST'])
def xss():
    if request.method == 'POST':
        mode = request.form.get('mode', 'reflected')
        payload = request.form.get('payload', '')
        if mode == 'stored':
            _xss_store.append(payload)

    # VULNERABLE: reflected — raw user input inserted into HTML
    reflected_input = request.args.get('q', '')

    stored_entries = "".join(
        f"<div class='result'>{e}</div>" for e in _xss_store
    ) if _xss_store else "<div class='result' style='color:#555'>No messages yet.</div>"

    return render_template_string(BASE_STYLE + NAV + f"""
    <h1>⚡ XSS Lab</h1>

    <h2>Reflected XSS</h2>
    <p style='color:#aaa;margin-bottom:8px'>Input is reflected raw into the page.</p>
    <form method='GET'>
        <input name='q' placeholder="<script>alert('XSS')</script>" value="">
        <button type='submit'>Reflect</button>
    </form>
    <div class='result'>Output: {reflected_input}</div>

    <h2 style='margin-top:20px'>Stored XSS</h2>
    <p style='color:#aaa;margin-bottom:8px'>Messages are stored and rendered unsanitized.</p>
    <form method='POST'>
        <input type='hidden' name='mode' value='stored'>
        <input name='payload' placeholder="<img src=x onerror=alert('stored')>">
        <button type='submit'>Post</button>
    </form>
    <div style='margin-top:10px'>{stored_entries}</div>
    """)
