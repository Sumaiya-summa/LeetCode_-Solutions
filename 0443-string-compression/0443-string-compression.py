#problem:443.String Compression

class Solution:
    def compress(self, chars: list[str]) -> int:
        n=len(chars)
        i=0
        word=0
        
        while i<n:
            char=chars[i]
            count=0
            while i<n and char==chars[i]:
                i+=1
                count+=1
            chars[word]=char
            word+=1
            if 1<count:
                for j in str(count):
                    chars[word]=j
                    word+=1
        return word
    

#time complexity:O(n)
#space complexity:O(1)
            

        
        