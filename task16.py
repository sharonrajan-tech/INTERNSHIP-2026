def grade_it(score):
    if score>40:
        return "pass"
    else:
        return "fail"
l=[50,60,70,80]
for i in l:
    print(i,grade_it(i))   