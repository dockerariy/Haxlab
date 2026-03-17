@app.route('/cmdi', methods=['GET', 'POST'])
def cmdi():
    result = ""
    if request.method == 'POST':
        host = request.form.get('host', 'localhost')
        # VULNERABLE: unsanitized shell input
        try:
            out = subprocess.check_output(
                f"ping -c 1 {host}", shell=True,
                stderr=subprocess.STDOUT, timeout=5
            )
            result = out.decode(errors='replace')
        except Exception as e:
            result = str(e)

    return render_template_string(BASE_STYLE + NAV + f"""
    <h1>💻 Command Injection Lab</h1>
    <p style='color:#aaa;margin-bottom:12px'>Network diagnostic tool. Pings a host. Totally safe. 🙂</p>
    <form method='POST'>
        <label>Host to ping:</label>
        <input name='host' placeholder='localhost; whoami' value=''>
        <button type='submit'>Ping</button>
    </form>
    {'<div class="result">' + result + '</div>' if result else ''}
    <div style='margin-top:20px;color:#555;font-size:0.8em'>
    Try: localhost; id | localhost && cat /etc/passwd | localhost `whoami`
    </div>
    """)
