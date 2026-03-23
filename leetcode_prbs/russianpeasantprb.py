###########################################
#2. Russian peasant proble: Given two integers a and b, the task is to multiply them without using the multiplication operator. Instead of that, use the Russian Peasant Algorithm.m
def russianPeasantProblem(num1,num2):
    russian_dict = collections.defaultdict(int)
    if num1==0 or num2==0:
        return 0
    count =num1
    while count >= 1:
        print (num1)
        num1 = num1 // 2
        num2 = int(num2 * 2)
        russian_dict[num1]= (num2)
        count =num1
    sum =0
    for k, v in russian_dict.items():
        if k%2 != 0:
            sum +=v
    return sum
