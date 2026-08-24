import collections import Counter

def numOfPairs(nums, target):
    count = Counter(nums)
    result = 0
    print (count)
    for s in count:
        prefix, suffix = s, target[len(s):]
        if target.startswith(prefix) and suffix in count:
            if prefix == suffix:
                result += count[prefix] * (count[prefix] - 1)
            else:
                result += count[prefix] * count[suffix]   
    return result

def main():
    nums = ["777","7","77","77"]
    target = "7777"
    
    print (numOfPairs(nums, target))

main()
