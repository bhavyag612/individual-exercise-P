class Calculator:
    def add(self, a, b):
        '''Add method to return the sum of two numbers'''
        return a + b
    


if __name__=="__main__":
    
    calc=Calculator()
    
    #Giving example inputs
    print("Adding 5 and 3 : ",calc.add(5,3))
    print("Adding 10 and 2 : ",calc.add(10,2))