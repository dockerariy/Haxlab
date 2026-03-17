UPLOAD_DIR = "/tmp/haxlab_uploads"

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    result = ""
    if request.method == 'POST':
        f = request.files.get('file')
        if f:
            # VULNERABLE: no file type validation — accepts .php, .py, .sh etc.
            os.makedirs(UPLOAD_DIR, exist_ok=True)
            save_path = os.path.join(UPLOAD_DIR, f.filename)
            f.save(save_path)
            result = f"Saved to: {save_path}"
    uploads = os.listdir(UPLOAD_DIR) if os.path.exists(UPLOAD_DIR) else []
    return render_template_string(BASE_STYLE + NAV + f"""
    <h1>📤 File Upload Lab</h1>
    <p style='color:#aaa;margin-bottom:12px'>No extension check. No MIME validation. Upload anything.</p>
    <form method='POST' enctype='multipart/form-data'>
        <input type='file' name='file' style='color:#00ff41'>
        <button type='submit'>Upload</button>
    </form>
    {'<div class="result">' + result + '</div>' if result else ''}
    <div>Uploads: {', '.join(uploads) if uploads else 'none'}</div>
    <div style='margin-top:20px;color:#555;font-size:0.8em'>Try: .py .sh .php double-extension null-byte bypass</div>
    """)
