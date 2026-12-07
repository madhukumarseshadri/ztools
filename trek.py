#!/usr/local/bin/python
import os
import re

def pathfileext(apath):
	""" it assumes at the last os.extpath (dot in the case of posix)
		to be the extension everything before till last os.sep will
		become the filename """
	path="";fn="";ext=""
	pieces=apath.split(os.sep)
	pathpieces=pieces[:-1]
	for one in pathpieces:
		path += one + os.sep

	tfn=pieces[-1:]
	if type(tfn) is list:
		for i in tfn:
			fn += i
	else:
		fn = tfn

	extpieces=fn.split(os.extsep)
	if len(extpieces) > 1:
		#atleast there are two pieces separated by os.extsep
		fnn=extpieces[:-1]
		fn=""
		for one in fnn:
			fn += one + os.extsep
		fn = fn[0:-1]

		ext=extpieces[-1:]

	if fn:
		return (path,fn,ext)

def filesusingfilter(dir,exp=".+"):
	""" dir is path and exp is the filter that confines to re patterns"""
	output=[]
	for dirpath,dirnames,files in os.walk(dir):
		for x in files:
			if re.match(exp,x):
				path,fn,ext=pathfileext(x)
				if 'jar' in ext:
					output.append(dirpath+"/"+x)
				#output.append([x,os.stat(dirpath+os.sep+x)])
	return output

import sys
if __name__ == "__main__":
	dir = "."
	filter = ".+"
	if len(sys.argv) > 1:
		dir = sys.argv[1]
	if len(sys.argv) > 2:
		filter = sys.argv[2]
	o = filesusingfilter(dir,filter)
	for afile in o:
		print (afile)
