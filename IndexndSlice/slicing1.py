import numpy as np

a1=np.arange(0,10)
a2=np.arange(1,33,2).reshape(4,4)
a3=np.arange(0,32,2).reshape(4,2,2)
'''[ 1  2  3  4  5  6  7  8  9 10]
1. Extract the first 5 elements.
2. Extract the last 3 elements.
3. Extract elements from index 2 to index 7.
4. Extract every alternate element.
5. Extract every second element starting from index 1.
6. Reverse the complete array.
7. Extract elements at index 0, 3, 6, and 9 using slicing.
print(a1[:5])
print(a1[7:])
print(a1[2:8])
print(a1[::2])
print(a1[1::2])
print(a1[::-1])
print(a1[::3])'''


'''[[ 1  3  5  7]
 [ 9 11 13 15]
 [17 19 21 23]
 [25 27 29 31]]
8. Extract the first row.
9. Extract the last row.
10. Extract the first column.
11. Extract the last column.
12. Extract the first two rows.
13. Extract the last two columns.
14. Extract the middle 2 × 2 matrix.
17. Reverse the order of rows.
18. Reverse the order of columns.
19. Reverse both rows and columns.print(a2[0,:])
print(a2[3,:])
print(a2[:,0])
print(a2[:,3])
print(a2[:2,:])
print(a2[:,:2])
print(a2[1:3,1:3])
print(a2[0:2,1:3])
print(a2[1::2,])
print(a2[::-1,])
print(a2[:,::-1])
print(a2[::-1,::-1])'''


''' 
 [[[ 0  2]
  [ 4  6]]
 [[ 8 10]
  [12 14]]
 [[16 18]
  [20 22]]
 [[24 26]
  [28 30]]]
  20. Extract the first 2D matrix.
21. Extract the last 2D matrix.
22. Extract the first row from every 2D matrix.
23. Extract the second column from every 2D matrix.
24. Extract the first two matrices.
25. Extract the last two matrices.
26. Reverse the order of all 2D matrices.
27. Extract the element 10 using slicing.
28. Extract the following output:'''
#print(a3[0,:,:])
#print(a3[3,:,:])
#print(a3[0:4,0:1])
#print(a3[0:4,:,1:2])
#print(a3[0:2,:,:])
#print(a3[2:,:,:])
#print(a3[::-1,:,:])
#print(a3[1,0,1])
#print(a3[0:2,0,:])
#print(a3[0:2,:,1:])


#[[ 1  5]
#[17 21]]
#print(a2[0:3:2,0:3:2])
#print(a2[1:,1:])
#print(a3[2:,0,0])
#print(a3[:,:,::-1])
#print(a3[0::3,:,:])
# Q1: Extract elements from index 2 to index 8 in a1.
print(a1[2:9])
# Q2: Extract the last two columns from a2.
print(a2[:,2:])

# Q3: Extract the second row from every matrix in a3.
print(a3[:,1:,:])