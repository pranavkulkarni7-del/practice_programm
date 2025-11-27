import sys

if len(sys.argv) == 6:
    script_grade = sys.argv[0]
    n1 = int(sys.argv[1])
    n2 = int(sys.argv[2])
    n3 = int(sys.argv[3])
    n4 = int(sys.argv[4])
    n5 = int(sys.argv[5])

    print("Grade details provided!!!")

else:
    script_grade = sys.argv[0]
    n1 = 80
    n2 = 85
    n3 = 65
    n4 = 90
    n5 = 75
    print("Arguments not provided. Using default grade values!")

print("Grades:", n1, n2, n3, n4, n5)

