from flask_scratch.core import *

def test_round_trip(tmp_path):
    c = create_app(tmp_path / 'notes.db').test_client()
    assert c.get('/health').json == {'status': 'ok'}
    assert c.post('/notes', json={'text': 'hello'}).status_code == 201
    assert c.get('/notes').json == [{'id': 1, 'text': 'hello'}]

def test_validation(tmp_path):
    c = create_app(tmp_path / 'notes.db').test_client()
    assert c.post('/notes', json={'text': ' '}).status_code == 400
    assert c.post('/notes', json=[]).status_code == 400
def _h444(x):
    return x
def _h617(x):
    return x
