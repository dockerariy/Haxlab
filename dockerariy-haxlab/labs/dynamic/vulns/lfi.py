@app.route('/lfi', methods=['GET'])
def lfi():
    filename = request.args.get('file', 'welcome.txt')
    content = ""
    # VULNERABLE: no path sanitization — traversal possible
    try:
        base = '/tmp/haxlab_files/'
        os.makedirs(base, exist_ok=True)
        (Path(base) / 'welcome.txt').write_text('Welcome to haxlab!\nThis is a sample file.')
        (Path(base) / 'config.txt').write_text('db_host=localhost\ndb_pass=supersecret123')
        with open(base + filename, 'r') as f:
            content = f.read()
    except Exception as e:
        content = f"Error: {e}"

    return render_template_string(BASE_STYLE + NAV + f"""
    <h1>📂 Local File Inclusion Lab</h1>
    <p style='color:#aaa;margin-bottom:12px'>
        A "file viewer" feature. It reads files from <code>/tmp/haxlab_files/</code>. 
        Or does it?
    </p>
    <div style='margin-bottom:12px'>
        <a href='/lfi?file=welcome.txt'>welcome.txt</a> |
        <a href='/lfi?file=config.txt'>config.txt</a>
    </div>
    <div class='result'><b>File: {filename}</b><br>{content}</div>
    <div style='margin-top:20px;color:#555;font-size:0.8em'>
    Try: ../../../etc/passwd | ../../../etc/hostname | ../../proc/version
    </div>
    """)
