

/ (base.j2.html -> {content} index.j2.html) 
/people (base.j2.html -> {content} people.j2.html)
/people/<id> -> (people.j2.html -> {section} people/view.j2.html)
/people/<id>/edit -> (people.j2.html -> {section} people/edit.j2.html)
