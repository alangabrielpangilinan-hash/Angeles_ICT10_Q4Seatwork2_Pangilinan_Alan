from pyscript import document

classmates = [
    {"name": "Marcus", "section": "Ruby", "subject": "PE"},
    {"name": "John", "section": "Emerald", "subject": "ICT"},
    {"name": "Mandy", "section": "Topaz", "subject": "Math"},
    {"name": "Shawn", "section": "Sapphire", "subject": "English"},
    {"name": "Lisa", "section": "Ruby", "subject": "Social Studies"}
]


def show_classmates(e=None):
    output = document.getElementById("output")

    html = ""
    for c in classmates:
        html += f"<p>{c['name']} | {c['section']} | {c['subject']}</p>"

    output.innerHTML = html


def add_classmate(e=None):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    if name == "" or section == "" or subject == "":
        return

    classmates.append({
        "name": name,
        "section": section,
        "subject": subject
    })

    document.getElementById("name").value = ""
    document.getElementById("section").value = ""
    document.getElementById("subject").value = ""

    show_classmates()