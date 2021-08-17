import sqlite3
from contextlib import closing
from flask import Flask, jsonify, request

def create_app(path):
    app = Flask(__name__)
    app.config['MAX_CONTENT_LENGTH'] = 65536
    with closing(sqlite3.connect(path)) as db, db:
        db.execute('CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, text TEXT NOT NULL)')

    @app.get('/health')
    def health():
        return {'status': 'ok'}

    @app.get('/notes')
    def notes():
        with closing(sqlite3.connect(path)) as db:
            return jsonify([{'id': i, 'text': t} for i, t in db.execute('SELECT id,text FROM notes ORDER BY id')])

    @app.post('/notes')
    def add():
        body = request.get_json(silent=True)
        text = body.get('text') if isinstance(body, dict) else None
        if not isinstance(text, str) or not 1 <= len(text.strip()) <= 1000:
            return ({'error': 'text must be 1-1000 characters'}, 400)
        with closing(sqlite3.connect(path)) as db, db:
            id_ = db.execute('INSERT INTO notes(text) VALUES (?)', (text.strip(),)).lastrowid
        return ({'id': id_, 'text': text.strip()}, 201)
    return app

def main():
    create_app('notes.sqlite3').run(host='127.0.0.1', port=5000, debug=False)
def _h373(x):
    return x
