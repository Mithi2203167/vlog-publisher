"""Tests for the extra web pages (post, editor, my posts, authors, subscribe) and the shared style."""
from unittest.mock import Mock

import pytest

from app.api import create_app


@pytest.fixture
def client():
    return create_app({"DATABASE": ":memory:", "NOTIFIER": Mock()}).test_client()


PAGES = {
    "/post/1": ("post-title", "post-content", "comment-list", "comment-btn"),
    "/editor": ("pending-list", "rejected-list", "editor-status"),
    "/my-posts": ("my-who", "my-list", "my-status"),
    "/writers": ("author-list", "authors-status"),
    "/subscribe": ("sub-email", "sub-btn", "unsub-btn", "sub-status", "sub-count"),
}


@pytest.mark.parametrize("path,element_ids", PAGES.items())
def test_page_is_served_with_its_controls(client, path, element_ids):
    response = client.get(path)
    html = response.get_data(as_text=True)
    assert response.status_code == 200
    assert response.mimetype == "text/html"
    for element_id in element_ids:
        assert f'id="{element_id}"' in html


@pytest.mark.parametrize("path", ["/", "/register", *PAGES])
def test_every_page_has_the_shared_navigation_and_style(client, path):
    html = client.get(path).get_data(as_text=True)
    for link in ("/", "/editor", "/my-posts", "/writers", "/subscribe", "/register"):
        assert f'href="{link}"' in html
    assert "/static/style.css" in html


def test_stylesheet_and_script_are_served(client):
    assert client.get("/static/style.css").status_code == 200
    assert client.get("/static/app.js").status_code == 200


def test_home_page_links_each_published_post_to_its_own_page(client):
    assert "/post/" in client.get("/").get_data(as_text=True)
