
class Solution:
    def encode(self, strs):
        return "/".join(strs)

    def decode(self, s):
        if s == "":
            return []
        return s.split("/")

