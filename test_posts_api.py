import pytest


def test_get_posts_ok(session, posts_url):
    r = session.get(posts_url)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) > 0
    post = data[0]
    assert isinstance(post, dict)
    assert {"userId", "id", "title", "body"} <= set(post.keys())


@pytest.mark.parametrize("post_id", [1, 50, 100])
def test_get_post_by_id_ok(session, posts_url, post_id):
    r = session.get(f"{posts_url}/{post_id}")
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == post_id
    assert isinstance(data["title"], str)
    assert isinstance(data["body"], str)


def test_get_post_not_found(session, posts_url):
    r = session.get(f"{posts_url}/999999")
    assert r.status_code == 404 or r.json() == {}


def test_create_post_shape(session, posts_url):
    payload = {"title": "t", "body": "b", "userId": 1}
    r = session.post(posts_url, json=payload)
    assert r.status_code in (201, 200)
    data = r.json()
    for k in payload:
        assert data[k] == payload[k]

