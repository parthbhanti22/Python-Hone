import urllib.request
import urllib.parse

#download a page

url = "http://www.python.org"
response = urllib.request.urlopen(url)
html_content = response.read().decode('utf-8')

print(html_content[:500])  #print first 500 characters of the page

with open("python_org.html", "w", encoding='utf-8') as file:
    file.write(html_content)

#search on google

base_url = "https://www.google.com/search"
params = {'q':'python programming'}

query_string = urllib.parse.urlencode(params)  #encode the parameters as "q=python+programming"
full_use = base_url+"?"+query_string

print("Generated URL:", full_use)
response = urllib.request.urlopen(full_use)
search_results = response.read().decode('utf-8')    

with open("google_search_results.html","w", encoding='utf-8') as file:
    file.write(search_results)


