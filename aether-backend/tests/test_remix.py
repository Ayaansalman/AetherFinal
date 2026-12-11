"""Studio remix: Game DNA catalog, World Recipe cards, rebuilds and versions (browser QA stubbed)."""
import pytest
from fastapi.testclient import TestClient
from main import app
from routes import platformer
from services import dna

PASS = {'overall': 'PASS', 'checks': [
    {'id': 'win_condition', 'passed': True, 'critical': True},
    {'id': 'double_jump', 'passed': True, 'critical': True},
    {'id': 'collectible_overlap', 'passed': True, 'critical': True},
    {'id': 'no_runtime_exceptions', 'passed': True, 'critical': True},
]}


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv('AETHER_DB_PATH', str(tmp_path / 'jobs.db'))
    monkeypatch.setenv('AETHER_ARTIFACTS_DIR', str(tmp_path / 'artifacts'))
    monkeypatch.setenv('MODEL_PROVIDER', 'mock')
    monkeypatch.setattr(platformer, 'browser_report', lambda *args: PASS)
    with TestClient(app) as value:
        yield value


def make(client, prompt='A forest platformer with crystals, patrolling creatures and double jump'):
    gid = client.post('/api/v2/games', json={'prompt': prompt, 'mode': 'fixture'}).json()['game_id']
    assert client.get(f'/api/v2/games/{gid}').json()['job']['status'] in ('READY', 'READY_WITH_WARNINGS')
    return gid


def test_dna_cards_only_reference_catalog_controls(client):
    gid = make(client)
    data = client.get(f'/api/v2/games/{gid}/dna').json()
    assert data['editable'] and data['genre'] == 'platformer' and data['recipe_source'] == 'rules'
    ids = {c['id'] for c in data['controls']}
    used = [cid for card in data['cards'] for cid in card['controls']]
    assert set(used) == ids and len(used) == len(set(used))
    assert [c['title'] for c in data['cards']][:5] == ['Setting', 'Traversal', 'Hazards', 'Rewards', 'Mood']
    assert next(c for c in data['controls'] if c['id'] == 'double_jump')['value'] is True
    assert data['playtest']['insights'][0]['id'] == 'completable'
    assert any(m['label'] == 'Double jump' for m in data['playtest']['mechanics'])
    assert data['refinements']


def test_remix_rebuilds_new_version_and_lists_versions(client):
    gid = make(client)
    result = client.post(f'/api/v2/games/{gid}/remix', json={'changes': {'theme': 'ice', 'dash': True, 'enemy_density': 3}})
    assert result.status_code == 202, result.text
    new = result.json()
    assert new['version'] == 2 and 'Visual style ice cavern' in new['note']
    job = client.get(f"/api/v2/games/{new['game_id']}").json()
    assert job['job']['status'] == 'READY' and job['job']['qa_passed']
    spec = client.get(f"/api/v2/games/{new['game_id']}/spec").json()
    assert spec['theme'] == 'ice' and 'dash' in spec['player']['abilities']
    assert spec['seed'] == client.get(f'/api/v2/games/{gid}/spec').json()['seed']
    dna_new = client.get(f"/api/v2/games/{new['game_id']}/dna").json()
    assert next(c for c in dna_new['controls'] if c['id'] == 'enemy_density')['value'] == 3
    versions = client.get(f"/api/v2/games/{new['game_id']}/versions").json()['versions']
    assert [v['version'] for v in versions] == [1, 2] and versions[0]['game_id'] == gid
    third = client.post(f"/api/v2/games/{gid}/remix", json={'reroll': True}).json()
    assert third['version'] == 3 and third['note'] == 'Rerolled layout'


def test_remix_rejects_unknown_and_invalid_values(client):
    gid = make(client)
    assert client.post(f'/api/v2/games/{gid}/remix', json={'changes': {'triple_jump': True}}).status_code == 422
    assert client.post(f'/api/v2/games/{gid}/remix', json={'changes': {'theme': 'lava'}}).status_code == 422
    assert client.post(f'/api/v2/games/{gid}/remix', json={}).status_code == 422


def test_runner_remix_switches_mode(client):
    gid = make(client, 'An easy automatic forest runner with distance scoring')
    data = client.get(f'/api/v2/games/{gid}/dna').json()
    assert data['genre'] == 'runner' and {c['id'] for c in data['controls']} >= {'mode', 'obstacles'}
    new = client.post(f'/api/v2/games/{gid}/remix', json={'changes': {'mode': 'flap', 'difficulty': 'hard'}})
    assert new.status_code == 202, new.text
    spec = client.get(f"/api/v2/games/{new.json()['game_id']}/spec").json()
    assert spec['mode'] == 'flap' and spec['scoring'] == 'gaps' and spec['difficulty'] == 'hard'


def test_refine_maps_text_onto_catalog_only(client):
    gid = make(client)
    result = client.post(f'/api/v2/games/{gid}/refine', json={'text': 'make it a frozen night with moving platforms and triple jump'}).json()
    assert result['source'] == 'rules'
    assert result['changes']['moving_platforms'] is True and result['changes']['theme'] in ('ice', 'twilight')
    assert 'triple_jump' not in result['changes'] and result['unsupported'] == ['triple jump']


def test_model_cards_are_sanitized():
    design = {'theme': 'forest', 'abilities': [], 'sections': [], 'levels': []}
    ctrls = dna.controls('runner', {'mode': 'ground', 'theme': 'neon', 'player': 'robot', 'difficulty': 'medium',
                                    'progression': 'gradual', 'obstacles': ['spike'], 'endless': True})

    class Fake:
        def complete(self, system, user):
            class R: text = '{"cards":[{"id":"look","title":"Look","icon":"style","summary":"Neon","tags":["x"],"controls":["theme","triple_jump","theme"]},' \
                            '{"id":"run","title":"Run","icon":"traversal","controls":["mode"]},{"id":"pace","title":"Pace","icon":"mood","controls":["difficulty"]}]}'
            return R()
    cards = dna.model_cards('runner', design, ctrls, Fake())
    flat = [cid for c in cards for cid in c.controls]
    assert 'triple_jump' not in flat and flat.count('theme') == 1
    assert cards[-1].id == 'more' and set(flat) == {c.id for c in ctrls}
