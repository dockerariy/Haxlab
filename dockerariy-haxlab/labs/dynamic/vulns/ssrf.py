@app.route('/ssrf', methods=['GET', 'POST'])
def ssrf():
    result = ""
    target_url = ""
    if request.method == 'POST':
        target_url = request.form.get('url', '')
        # VULNERABLE: fetches any URL without restriction (SSRF)
        try:
            resp = urllib.request.urlopen(target_url, timeout=5)
            result = resp.read(2048).decode(errors='replace')
        except Exception as e:
            result = f"Error: {e}"

    return render_template_string(BASE_STYLE + NAV + f"""
    <h1>🌐 SSRF Lab</h1>
    <p style='color:#aaa;margin-bottom:12px'>
        This "URL fetcher" feature has no restrictions on what it can reach.
    </p>
    <form method='POST'>
        <label>Fetch URL:</label>
        <input name='url' placeholder='http://169.254.169.254/latest/meta-data/' value='{"" if not target_url else target_url}'>
        <button type='submit'>Fetch</button>
    </form>
    {'<div class="result"><b>Response:</b><br>' + result + '</div>' if result else ''}
    <div style='margin-top:20px;color:#555;font-size:0.8em'>
    Try: http://localhost:{PORT}/ | http://169.254.169.254/latest/meta-data/ | file:///etc/passwd
    </div>
    """)
