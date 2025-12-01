def myderive(f, var):
    # fconst
    
    if isinstance(f, (int, float)):
        return 0
        
    if isinstance(f, str):
        if f == var:
            return 1
            
        else:
            return 0
    if isinstance(f, (list, tuple)):
        if len(f) != 3:
            raise ValueError("length of 3 expected: [op, left, right]")

        op, left, right = f

        if op == "+":
            return ["+", myderive(left, var), myderive(right, var)]
        if op == "-":
            return ["-", myderive(left, var), myderive(right, var)]

        if op == "*":

            return [
                "+",["*", myderive(left, var), right],
                ["*", left, myderive(right, var)],
            ]

        if op == "/":
            return [
                "/",
                [
                    "-",
                    ["*", myderive(left, var), right],["*", left, myderive(right, var)],
                ],
                ["*", right, right],
            ]

# undef operator
        raise ValueError(f"Neznámy operátor: {op!r}")


# undef type
    raise TypeError(f"Nepodporovaný typ výrazu: {type(f)}")
    
if __name__ == "__main__":

    print("myderive(1, 'x') const")
    print(myderive(1, "x"))
    
    print()
    print("myderive('x', 'x'), x")
    print(myderive("x", "x"))
    print()
    print("myderive('y', 'x') y")
    print(myderive("y", "x"))
    print()
    
#c0mp
    print("myderive(['-', 2, 'x'], 'x')")
    print(myderive(['-', 2, 'x'], 'x'))
    print("tests done")
