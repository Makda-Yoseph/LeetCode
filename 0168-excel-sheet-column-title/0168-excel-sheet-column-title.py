class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        res = ""
        while columnNumber > 0: 
            res +=chr(65+((columnNumber-1) % 26))
            columnNumber = (columnNumber-1) // 26
        return res[::-1]
            
