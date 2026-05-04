def generate_report(marks):
    avg=sum(marks)/len(marks)
    minimum=min(marks)
    maximum=max(marks)
    return avg,minimum,maximum
marks=[45,48,55,58,59]
result=generate_report(marks)
print("average:",result[0])
print("minimum:",result[1])
print("maxmium:",result[2])