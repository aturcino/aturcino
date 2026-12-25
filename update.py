import re, urllib.request, xml.etree.ElementTree as ET
ns = {"a": "http://www.w3.org/2005/Atom"}
root = ET.fromstring(urllib.request.urlopen("https://aturcino.github.io/feed.xml").read())
items = [f"[{e.findtext('a:title', namespaces=ns)}]({e.find('a:link', ns).get('href')}) - {e.findtext('a:published', namespaces=ns)[:10]}"
         for e in root.findall("a:entry", ns)[:5]]
if items:
    text = open("README.md", encoding="utf-8").read()
    block = "<!-- blog start -->\n" + "\n\n".join(items) + "\n<!-- blog end -->"
    text = re.sub(r"<!-- blog start -->.*?<!-- blog end -->", lambda m: block, text, flags=re.S)
    open("README.md", "w", encoding="utf-8").write(text)
