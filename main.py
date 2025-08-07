class reverse:

    def __init__(self,string):
        self.string = string

    def flip(self):
        length = len(self.string) - 1
        rev = ""
        for i in range(length+1):
            rev = rev + str(self.string[length-i])
        print("reverse:",rev)

inp = input("enter in a string: ")
r = reverse(inp)

r.flip()