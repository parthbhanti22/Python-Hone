import cgi

print("Content-Type: text/html")
print()

#html body

print("<html>")
print("<head><title>My CGI Script</title></head>")
print("<body>")

print("<h1>Hello from Python CGI!</h1>")


#handling form data
form = cgi.FieldStorage()

if "username" in form:
    user = form.getvalue("username")
    print(f"<p>Welcome back, {user}!</p>")
    
else:
    print("<p>Hello guest!</p>")

print("</body></html>")

    