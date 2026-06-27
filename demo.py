import spartan as sp

app = sp.App("Spartan")

base = app.res("base")
index = app.res("index")
about = app.res("about")
contact = app.res("contact")

@app.get("/")
def indexpage():
    app.content(index)
    return base, 200

@app.get("/about")
def aboutpage():
    app.content(about)
    return base, 200

@app.get("/contact")
def contactpage():
    app.content(contact)
    return base, 200

app.serve()