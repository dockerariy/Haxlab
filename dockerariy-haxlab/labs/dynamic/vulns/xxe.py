@app.route('/xxe', methods=['GET', 'POST'])
def xxe():
    result = ""
    if request.method == 'POST':
        xml_data = request.form.get('xml', '')
        # VULNERABLE: external entity processing enabled
        try:
            root = ET.fromstring(xml_data)
            result = ET.tostring(root, encoding='unicode')
        except Exception as e:
            result = f"Parse error: {e}"
    default_xml = '<?xml version="1.0"?>\n<note>\n  <to>Alice</to>\n  <message>Hello!</message>\n</note>'
    return render_template_string(BASE_STYLE + NAV + f"""
    <h1>💣 XXE Lab</h1>
    <p style='color:#aaa;margin-bottom:12px'>XML parser with external entity processing enabled.</p>
    <form method='POST'>
        <textarea name='xml' rows='10' style='height:180px'>{default_xml}</textarea>
        <button type='submit'>Parse</button>
    </form>
    {'<div class="result">' + result + '</div>' if result else ''}
    <div style='margin-top:20px;color:#555;font-size:0.8em'>Try: &lt;!DOCTYPE foo [&lt;!ENTITY x SYSTEM "file:///etc/passwd"&gt;]&gt;</div>
    """)
