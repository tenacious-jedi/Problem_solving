
import collections
import time
fixedCounter = collections.defaultdict(int)
def getFixed(userid, limit, windowsize):
    timeNow = time.time()
    windowId = int(timeNow//windowsize)
    key = f"{userid}:{windowId}"
    currentCount =  fixedCounter.get(key,0)
    if currentCount < limit:
        fixedCounter[key] = currentCount + 1
        return True
    return False

def main():
    print (getFixed(userid="ALICE12", limit =1, windowsize=5))
    print(f"Req 1: {getFixed(userid="ALICE12", limit =2, windowsize=5)}") 
    print(f"Req 2: {getFixed(userid="ALICE12", limit =1, windowsize=5)}") 
    print(f"Req 2: {getFixed(userid="ALICE12", limit =1, windowsize=5)}") 
    print(f"Req 2: {getFixed(userid="ALICE12", limit =1, windowsize=5)}")  
main()
