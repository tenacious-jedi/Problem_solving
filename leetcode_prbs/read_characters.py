#Leetcode 157. Read N Characters Given Read4
#Given an API read4 that reads up to 4 characters from a file into a temporary buffer implement read(buf, n) to copy up to n characters into the destination buffer using repeated read4 calls, correctly handling partial reads at EOF and returning the actual number of characters read.
#Approach - We use a queue here, while loop to repeatedly call read4 into a temporary 4-character buffer, copying characters to the destination buf until characters are read or read4 returns less than 4 (EOF). 
#   While a simple array and a pointer work fine too, a queue is often more intuitive because it naturally handles the leftover characters and we don't have to track where we are in the 4 byte read buffer and the destination buffer.

from collections import deque
class Solution:
    def __init__(self):
        self.queue = deque()

    def read(self, buf, n):
        """
        :type buf: Destination buffer (List[str])
        :type n: Number of characters to read (int)
        :rtype: The number of actual characters read (int)
        """
        totalRead = 0
        while totalRead < n:
            # Note read4 API below will be provided
            if not self.queue:
                buf4 = [''] * 4
                count = read4(buf4)
                if count == 0:
                    break
            
                for i in range(count):
                    self.queue.append(buf4[i])
            while self.queue and totalRead < n:
                buf[totalRead] = self.queue.popleft()
                totalRead += 1     
        return totalRead
