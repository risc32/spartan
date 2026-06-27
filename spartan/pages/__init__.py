import os

errorpage = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{appmark}</title>
    <style>
        * {
            font-size: large;
        }
    </style>
</head>
<body style="text-align: center;">
    <p><code><strong>Spartan Framework</strong></code></p>
    <hr/>
    <br/>
    <code>CODE: {code}</code><br/>
    <code>STATUS: {status}</code><br/>
    <code>DESCRIPTION: {description}</code><br/>
    <code>MEANING: {meaning}</code><br/>
    <code>RFC: {rfc}</code><br/>
</body>
</html>"""