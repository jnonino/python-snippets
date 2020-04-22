#!/usr/bin/env python3

import re


params = ["app=asd","env-name=dsa","email=\u201c<mailto:user@mail.com|user@mail.com>\u201d"]

newDict = {}

for param in params:
  splittedParam = param.split("=")
  key = splittedParam[0]
  value = splittedParam[1]

  pattern = re.compile(("mailto:([a-z0-9!#$%&'*+\/=?^_`{|}~-]+@[a-z0-9]+\.[a-zA-Z0-9-.]+)"))

  if pattern.search(value):
    print("This is an email")
    value = re.findall(pattern, value)[0]
    print(value)

  newDict[key] = value

print(newDict)
