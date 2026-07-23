def longest_valid_parentheses(s):
    max_length = 0
    stack = []
    
    for i in range(len(s)):
        char = s[i]
        
        if char == '(':
            # remember the position of this opening bracket
            stack.append(i)
        else:
            # it's a closing bracket, so try to find a match
            if stack and s[stack[-1]] == '(':
                stack.pop()
                
                # find where the current valid substring starts
                if stack:
                    start = stack[-1]
                else:
                    start = -1
                
                length = i - start
                if length > max_length:
                    max_length = length
            else:
                # no match found, so this closing bracket breaks everything before it
                stack.append(i)
    
    return max_length


# testing it
print(longest_valid_parentheses("(()"))     # should print 2
print(longest_valid_parentheses(")()())"))  # should print 4
print(longest_valid_parentheses(""))        # should print 0