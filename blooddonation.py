import sys
name=sys.argv[1]
age=int(sys.argv[2])
weight=float(sys.argv[3])

if 18<=age<=65 and weight>=50:
  print("eligible")
else:
  print("not eligible")


 