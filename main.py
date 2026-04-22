setx = {"green","blue"}
sety={"blue","yellow"}
set1={1,2,3,4,5}
set2={1,5,6,7,8,9}
print("Original set elements:")
print(setx)
print(sety)
print("\nSymmetric difference of two different pairs of said sets:")
setz=setx.symmetric_difference(sety)
print(setz)
set3=set1.symmetric_difference(set2)
print(set3)