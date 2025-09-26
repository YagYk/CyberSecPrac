import xml.etree.ElementTree as ET

tree = ET.parse("person.xml")
root = tree.getroot()

print("Root tag:", root.tag)
for child in root:
    print(child.tag,"=",child.text)
    