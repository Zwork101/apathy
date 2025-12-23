from dataclasses import dataclass
from typing import dataclass_transform
from collections.abc import Callable

from apathy import path, template, Router

from .base import Website

router = Router("/people")

@template(Website, "people.j2.html:content")
class PeopleTemplate:
    peoples: list[str]


@template(
    PeopleTemplate,
    "people/view.j2.html",
    "modal",
)
class ViewPersonTemplate:
    name: str


@template(PeopleTemplate, "people/edit.j2.html:modal")
class EditPersonTemplate:
    form: int



@router("/")
def list(session: Session) -> PeopleTemplate:
    return PeopleTemplate(
        peoples = [""]
    )

@router("/{id}")
def person(session: Session) -> ViewPersonTemplate:
    return ViewPersonTemplate(
        name = "name"
    )

@router("/{id}/edit", GET | POST)
def person(req, session: Session, id: str) -> EditPersonTemplate | ViewPersonTemplate:
    if req.POST:
        return redirect(person, id=id)

    return ViewPersonTemplate(
        name = "name"
    )
