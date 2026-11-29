import sys
input = lambda :sys.stdin.readline().strip()

sys.setrecursionlimit(101010);

st = """
N1 Administration Hall
N2 Bugak Hall
N3 College of Design
N4 College of Law
N5 Hyungsul Hall
N6 College of Science and Technology
N7 College of Economics and Commerce
N8 International Hall
N9 Concert Hall
N10 College of Business Administration
N11 Gymnasium
E1 Dormitory A
E2 Dormitory B
E3 Dormitory C
E4 Dormitory D
E5 Guest House
E6 Myoungwon Folk House
S1 Student Union
S2 Future Hall
S3 College of Arts
S4 Underground Parking Lot
S5 Lifelong Education Bldg
W1 College of Creative Engineering
W2 Sungkok Library
W3 Global Center
W4 Innovation Partnership Bldg
M1 Haegong Statue
M2 Sungkok Statue
M3 University Statue Yongduri
M4 GRANDE FLORE Big Flower
M5 Mr Doctor
"""

a= input().strip()
b = st.find(a)
print(st[b+3:b+(st[b:].find("\n"))])