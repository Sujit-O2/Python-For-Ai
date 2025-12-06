# def sujit(func):
#     def warp(a,b):
#         print(f"values {a} {b}")
#         res=a+b;
#         return res
#     return warp
if __name__=="__main__":
        def grtf(func):
            def warp(a,b):
                if(a<b):
                    a,b=b,a
                return func(a,b)
            return warp
        @grtf
        # @sujit
        def devide(a,b):
            return a/b
        res=devide(12,266)
        print(res)
        def greet(func):
            def warp(*args):
                print("hello Mahadev")
                res=func(*args)
                print("hello Mahadev")

                return res
            return warp
        @greet
        def sujit(a,b,d):
            print(a+b+d)
            
            
        sujit(10,20,30)
                
        print(__name__)
else:
    print("hii")