# -*- coding: cp936 -*-
#filename:abaqus_1.py

from random import*
from abaqus import*
from abaqusConstants import *
import xlrd
#import math

Image_Width,Image_Fiber,Diameter,Length,n,sheet=getInputs(fields=(('Image_Width', '280'),('Image_Fiber', '16'),('Diameter','0.007'),
															('Thickness','0.005'),('Number of Circles','98'),('sheet number','6')),
	label='~~~~~~~~~~~~~~~~~~~~~~~~~~',
	dialogTitle='RandomFiber vor3')
Image_Width=float(Image_Width)
Image_Fiber=float(Image_Fiber)
Diameter=float(Diameter)
Length=float(Length)
z0=Length
n=int(n)
sheet=int(sheet)
Width=Image_Width*Diameter/Image_Fiber

#workbook=xlrd.open_workbook(r'"C:\Users\psy\Desktop\1_RandomFiber\RandomFiber-vor3_Data.xls"')
workbook=xlrd.open_workbook(r'D:\Software\Abaqus2017\temp\RandomFiber-vor3_Data.xls')
sheet1=workbook.sheet_by_index(sheet-1)
x_coordinate=sheet1.col_values(0)
x_coordinate=x_coordinate[0:n-1]
y_coordinate=sheet1.col_values(1)
y_coordinate=y_coordinate[0:n-1]
zhijing=sheet1.col_values(2)
zhijing=zhijing[0:n-1]
duanjing=sheet1.col_values(3)
duanjing=duanjing[0:n-1]
theta=sheet1.col_values(4)
theta=theta[0:n-1]


Circles=[]
for i in range(len(x_coordinate)):
	C=(x_coordinate[i]*Diameter/Image_Fiber,y_coordinate[i]*Diameter/Image_Fiber,zhijing[i]*Diameter/Image_Fiber,duanjing[i]*Diameter/Image_Fiber,theta[i])
	Circles.append(C)

for i in range(len(Circles)):
	if Circles[i][0]<zhijing[i]*Diameter/Image_Fiber and Circles[i][1]<zhijing[i]*Diameter/Image_Fiber:
		C=(Circles[i][0]+Width,Circles[i][1],Circles[i][2],Circles[i][3],Circles[i][4])
		D=(Circles[i][0],Circles[i][1]+Width,Circles[i][2],Circles[i][3],Circles[i][4])
		F=(Circles[i][0]+Width,Circles[i][1]+Width,Circles[i][2],Circles[i][3],Circles[i][4])
		Circles.append(C)
		Circles.append(D)
		Circles.append(F)
	elif Circles[i][0]<zhijing[i]*Diameter/Image_Fiber and Circles[i][1]>Width-zhijing[i]*Diameter/Image_Fiber:
		C=(Circles[i][0]+Width,Circles[i][1],Circles[i][2],Circles[i][3],Circles[i][4])
		D=(Circles[i][0],Circles[i][1]-Width,Circles[i][2],Circles[i][3],Circles[i][4])
		F=(Circles[i][0]+Width,Circles[i][1]-Width,Circles[i][2],Circles[i][3],Circles[i][4])
		Circles.append(C)
		Circles.append(D)
		Circles.append(F)
	elif Circles[i][0]>Width-zhijing[i]*Diameter/Image_Fiber and Circles[i][1]<zhijing[i]*Diameter/Image_Fiber:
		C=(Circles[i][0]-Width,Circles[i][1],Circles[i][2],Circles[i][3],Circles[i][4])
		D=(Circles[i][0],Circles[i][1]+Width,Circles[i][2],Circles[i][3],Circles[i][4])
		F=(Circles[i][0]-Width,Circles[i][1]+Width,Circles[i][2],Circles[i][3],Circles[i][4])
		Circles.append(C)
		Circles.append(D)
		Circles.append(F)
	elif Circles[i][0]>Width-zhijing[i]*Diameter/Image_Fiber and Circles[i][1]>Width-zhijing[i]*Diameter/Image_Fiber:
		C=(Circles[i][0]-Width,Circles[i][1],Circles[i][2],Circles[i][3],Circles[i][4])
		D=(Circles[i][0],Circles[i][1]-Width,Circles[i][2],Circles[i][3],Circles[i][4])
		F=(Circles[i][0]-Width,Circles[i][1]-Width,Circles[i][2],Circles[i][3],Circles[i][4])
		Circles.append(C)
		Circles.append(D)
		Circles.append(F)
	elif Circles[i][0]<zhijing[i]*Diameter/Image_Fiber:
		C=(Circles[i][0]+Width,Circles[i][1],Circles[i][2],Circles[i][3],Circles[i][4])
		Circles.append(C)
	elif Circles[i][0]>Width-zhijing[i]*Diameter/Image_Fiber:
		C=(Circles[i][0]-Width,Circles[i][1],Circles[i][2],Circles[i][3],Circles[i][4])
		Circles.append(C)
	elif Circles[i][1]<zhijing[i]*Diameter/Image_Fiber:
		C=(Circles[i][0],Circles[i][1]+Width,Circles[i][2],Circles[i][3],Circles[i][4])
		Circles.append(C)
	elif Circles[i][1]>Width-zhijing[i]*Diameter/Image_Fiber:
		C=(Circles[i][0],Circles[i][1]-Width,Circles[i][2],Circles[i][3],Circles[i][4])
		Circles.append(C)
#print Circles
Mdb()
list=[]
s = mdb.models['Model-1'].ConstrainedSketch(name='__profile__',
	sheetSize=10.0)
s.rectangle(point1=(0.0, 0.0), point2=(Width, Width))
mdb.models['Model-1'].Part(name='Part-Width', dimensionality=THREE_D,
	type=DEFORMABLE_BODY)
mdb.models['Model-1'].parts['Part-Width'].BaseSolidExtrude(sketch=s, depth=z0)
mdb.models['Model-1'].rootAssembly.Instance(name='Part-Width-1',
	part=mdb.models['Model-1'].parts['Part-Width'], dependent=OFF)

s = mdb.models['Model-1'].ConstrainedSketch(name='__profile__',
	sheetSize=10.0)
s.rectangle(point1=(-Diameter-3*Diameter, -Diameter-3*Diameter), point2=(Width+3*Diameter, Width+3*Diameter))
mdb.models['Model-1'].Part(name='Part-Width-Diameter', dimensionality=THREE_D,
	type=DEFORMABLE_BODY)
mdb.models['Model-1'].parts['Part-Width-Diameter'].BaseSolidExtrude(sketch=s, depth=z0)

mdb.models['Model-1'].rootAssembly.Instance(name='Part-Width-Diameter-1',
	part=mdb.models['Model-1'].parts['Part-Width-Diameter'], dependent=OFF)

list.append(mdb.models['Model-1'].rootAssembly.instances['Part-Width-1'])

for i in range(len(Circles)):
	partname='Part-'+str(i+1)
	instancename='Part-'+str(i+1)+'-1'
	s=mdb.models['Model-1'].ConstrainedSketch(name='sketche',
		sheetSize=10.0)
	s.EllipseByCenterPerimeter(center=(Circles[i][0],Circles[i][1]), 
		axisPoint1=(Circles[i][0]+Circles[i][2]*cos(Circles[i][4]), Circles[i][1]+Circles[i][2]*sin(Circles[i][4])),
		axisPoint2=(Circles[i][0]-Circles[i][3]*sin(Circles[i][4]), Circles[i][1]+Circles[i][3]*cos(Circles[i][4])))
	mdb.models['Model-1'].Part(name=partname, dimensionality=THREE_D,
		type=DEFORMABLE_BODY)
	mdb.models['Model-1'].parts[partname].BaseSolidExtrude(sketch=s, depth=z0)

	mdb.models['Model-1'].rootAssembly.Instance(name=instancename,
		part=mdb.models['Model-1'].parts[partname], dependent=OFF)

	list.append(mdb.models['Model-1'].rootAssembly.instances[instancename])

	del mdb.models['Model-1'].sketches['sketche']

mdb.models['Model-1'].rootAssembly.PartFromBooleanMerge(
	name='part-A',
	instances=list,
	keepIntersections=True,
	domain=GEOMETRY)

mdb.models['Model-1'].rootAssembly.InstanceFromBooleanCut(name='part-B',
	instanceToBeCut=mdb.models['Model-1'].rootAssembly.instances['Part-Width-Diameter-1'],
	cuttingInstances=(
	mdb.models['Model-1'].rootAssembly.instances['Part-Width-1'],),
	originalInstances=DELETE)

mdb.models['Model-1'].rootAssembly.Instance(name='part-A-1',
	part=mdb.models['Model-1'].parts['part-A'], dependent=OFF)
mdb.models['Model-1'].rootAssembly.Instance(name='part-B-1',
	part=mdb.models['Model-1'].parts['part-B'], dependent=OFF)

mdb.models['Model-1'].rootAssembly.InstanceFromBooleanCut(name='Random_Fiber',
	instanceToBeCut=mdb.models['Model-1'].rootAssembly.instances['part-A-1'],
	cuttingInstances=(
	mdb.models['Model-1'].rootAssembly.instances['part-B-1'],),
	originalInstances=DELETE)

del mdb.models['Model-1'].parts['Part-Width']
del mdb.models['Model-1'].parts['Part-Width-Diameter']
del mdb.models['Model-1'].parts['part-A']
del mdb.models['Model-1'].parts['part-B']
del list
for i in range(len(Circles)):
	partname = 'Part-' + str(i + 1)
	instancename = 'Part-' + str(i + 1) + '-1'
	del mdb.models['Model-1'].rootAssembly.instances[instancename]
	del mdb.models['Model-1'].parts[partname]

p = mdb.models['Model-1'].parts['Random_Fiber']
s = p.faces
for i in range(len(Circles)):
	setname=str(i+1)
	x_actual=Circles[i][0]
	y_actual=Circles[i][1]
	r_actual=Circles[i][2]
	if 0<x_actual<r_actual and 0<y_actual<r_actual:
		side1Faces=s.findAt(((x_actual+r_actual, y_actual, 0.5*z0), ))
	elif 0<x_actual<r_actual and Width-r_actual<y_actual<Width:
		side1Faces=s.findAt(((x_actual+r_actual, y_actual, 0.5*z0), ))
	elif Width-r_actual<x_actual<Width and 0<y_actual<r_actual:
		side1Faces=s.findAt(((x_actual, y_actual+r_actual, 0.5*z0), ))
	elif Width-r_actual<x_actual<Width and Width-r_actual<y_actual<Width:
		side1Faces=s.findAt(((x_actual-r_actual, y_actual, 0.5*z0), ))
	elif -r_actual<x_actual<0 and -r_actual<y_actual<0:
		costha=(0-x_actual)/sqrt((0-x_actual)**2+(0-y_actual)**2)
		sintha=(0-y_actual)/sqrt((0-x_actual)**2+(0-y_actual)**2)
		x_actual=x_actual+r_actual*costha
		y_actual=y_actual+r_actual*sintha
		side1Faces=s.findAt(((x_actual, y_actual, 0.5*z0), ))
	elif -r_actual<x_actual<0 and Width<y_actual<Width+r_actual:
		costha=(0-x_actual)/sqrt((0-x_actual)**2+(Width-y_actual)**2)
		sintha=(Width-y_actual)/sqrt((0-x_actual)**2+(Width-y_actual)**2)
		x_actual=x_actual+r_actual*costha
		y_actual=y_actual+r_actual*sintha
		side1Faces=s.findAt(((x_actual, y_actual, 0.5*z0), ))
	elif Width<x_actual<Width+r_actual and -r_actual<y_actual<0:
		costha=(Width-x_actual)/sqrt((Width-x_actual)**2+(0-y_actual)**2)
		sintha=(0-y_actual)/sqrt((Width-x_actual)**2+(0-y_actual)**2)
		x_actual=x_actual+r_actual*costha
		y_actual=y_actual+r_actual*sintha
		side1Faces=s.findAt(((x_actual, y_actual, 0.5*z0), ))
	elif Width<x_actual<Width+r_actual and Width<y_actual<Width+r_actual:
		costha=(Width-x_actual)/sqrt((Width-x_actual)**2+(Width-y_actual)**2)
		sintha=(Width-y_actual)/sqrt((Width-x_actual)**2+(Width-y_actual)**2)
		x_actual=x_actual+r_actual*costha
		y_actual=y_actual+r_actual*sintha
		side1Faces=s.findAt(((x_actual, y_actual, 0.5*z0), ))

	elif 0<x_actual<r_actual and r_actual<y_actual<Width-r_actual:
		side1Faces=s.findAt(((x_actual+r_actual, y_actual, 0.5*z0), ))
	elif -r_actual<x_actual<0:
		side1Faces=s.findAt(((x_actual+r_actual, y_actual, 0.5*z0), ))

	elif Width-r_actual<x_actual<Width and r_actual<y_actual<Width-r_actual:
		side1Faces=s.findAt(((x_actual-r_actual, y_actual, 0.5*z0), ))
	elif Width<x_actual<Width+r_actual:
		side1Faces=s.findAt(((x_actual-r_actual, y_actual, 0.5*z0), ))

	elif 0<y_actual<r_actual and r_actual<x_actual<Width-r_actual:
		side1Faces=s.findAt(((x_actual, y_actual+r_actual, 0.5*z0), ))
	elif -r_actual<y_actual<0:
		side1Faces=s.findAt(((x_actual, y_actual+r_actual, 0.5*z0), ))

	elif Width-r_actual<y_actual<Width and r_actual<x_actual<Width-r_actual:
		side1Faces=s.findAt(((x_actual, y_actual-r_actual, 0.5*z0), ))
	elif Width<y_actual<Width+r_actual:
		side1Faces=s.findAt(((x_actual, y_actual-r_actual, 0.5*z0), ))

	else:
		side1Faces=s.findAt(((x_actual+r_actual, y_actual, 0.5*z0), ))
	p.Surface(side1Faces=side1Faces, name='Surf-'+setname)

p = mdb.models['Model-1'].parts['Random_Fiber']
c = p.cells
for i in range(len(Circles)):
	setname='set-'+str(i+1)
	cells = c [i:i+1]
	p.Set(cells=cells, name=setname)
p = mdb.models['Model-1'].parts['Random_Fiber']
session.viewports['Viewport: 1'].setValues(displayedObject=p)
session.viewports['Viewport: 1'].view.setValues(session.views['Front'])
mdb.models['Model-1'].parts['Random_Fiber'].setValues(
    geometryRefinement=EXTRA_FINE)