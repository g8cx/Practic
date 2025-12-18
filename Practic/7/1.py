def infix_to_rpn(expr):
    priority = {'+':1, '-':1, '*':2, '/':2}
    stack = []
    output = []
    tokens = expr.split()

    for t in tokens:
        if t.isdigit():
            output.append(t)
        elif t in priority:
            while stack and stack[-1] in priority and priority[stack[-1]] >= priority[t]:
                output.append(stack.pop())
            stack.append(t)
        elif t == '(':
            stack.append(t)
        elif t == ')':
            while stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()

    while stack:
        output.append(stack.pop())

    return output


def calc_rpn(rpn):
    stack = []

    for t in rpn:
        if t.isdigit():
            stack.append(int(t))
        else:
            b = stack.pop()
            a = stack.pop()
            if t == '+': stack.append(a + b)
            if t == '-': stack.append(a - b)
            if t == '*': stack.append(a * b)
            if t == '/': stack.append(a // b)

    return stack[0]


expr = input()
rpn = infix_to_rpn(expr)
print("ОПН:", " ".join(rpn))
print("Результат:", calc_rpn(rpn))