from apathy import partial_of
from .base import Website

@template("index.j2.html", "content")
@partial_of(Website)
class IndexTemplate:
    authed: bool
