import string
class Solution:
    def isPalindrome(self, s: str) -> bool:
        translator = str.maketrans('', '', string.punctuation)
        clean_s = s.translate(translator)
        reverse = ''
        new=''
        for i in clean_s.lower():
            if i != " ":
                new += i
                reverse =i + reverse
        if new == reverse:
            return True
        else:
            return False
        