x1=[3,4,5,6,2]
x2=[8,5,7,3,1]
y=[-3.7,3.5,2.5,11.5,5.7]

x1_=sum(x1)/len(x1)
x2_=sum(x2)/len(x2)
y_=sum(y)/len(y)


x1_sum=0
x2_sum=0

x1_y1=0
x1_x2=0

x2_y=0


for i in range(0,len(x1)):
    x1_sum=x1_sum +x1[i]**2
    x2_sum=x2_sum+ x2[i]**2

    x1_y1=x1_y1+x1[i]*y[i]
    x1_x2=x1_x2+x1[i]*x2[i]

    x2_y=x2_y+x2[i]*y[i]

de=(x1_sum * x2_sum)-(x1_x2**2)

b1=(x1_sum * x1_y1-x1_x2 * x2_y)/de
b2=(x1_sum * x2_y-x1_x2 * x1_y1)/de
print(b1,b2)

b_=y_- b1*x1_ - b2*x2_

y=b_+b1*3+b2*2
print(y)




