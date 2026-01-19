# Small function that reads a JSON formatted file
# and returns a dictionary.
#
# By default, the pound sign is treated as
# a comment delimiter in the file and comments
# are stripped out. Pass in stripComments as
# False if the JSON literally contains a pound sign.
#
# Pass in the file name, and optionally a boolean
# indicating if operation should be verbose.
#
# Returns either the dictionary or None if there
# was a problem.
#
# To use this the caller needs to :
# from jsonFileToDict import jsonFileToDict
#
# Niles Oien March 2025.

import json
import pprint

def jsonFileToDict(jsonFile, verbose=False, stripComments=True) :

 # Read the file.
 try :
  fileJSON=open(jsonFile, "r")
 except :
  print(f"Unable to open file {jsonFile}")
  return None

 configLinesRaw=fileJSON.readlines()
 fileJSON.close();

 # Line by line, optionally strip everything past a pound sign,
 # and append the result to a JSON string.
 jsonString=''
 for line in configLinesRaw :
  if stripComments :
   items=line.rstrip().split('#')
   jsonString=jsonString + items[0]
  else :
   jsonString=jsonString + line.rstrip()

 # Turn this (hopefully JSON formatted) string into a dictionary.
 try :
  resultingDict=json.loads(jsonString)
 except :
  print(f"Data in file {jsonFile} is not in JSON format")
  if verbose :
   print(jsonString)
  return None

 if verbose :
  print(f"Read the following from {jsonFile} :")
  pprint.pprint(resultingDict)

 return resultingDict

# Small function that compares two items and returns
# True if either the two objects are equal, or if one or
# both of them are None.
def equalOrNone(a, b) :

 if a is None or b is None :
  return True

 if a == b :
  return True

 return False

