import urllib.request
import webbrowser

url = "https://is.mbccomputer.co.kr/front/education/course/1956"
response = urllib.request.urlopen(url)

html = response.read().decode("utf-8")

print(html)

webbrowser.open_new(url)
