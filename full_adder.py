"""Name: Full_adder
This code is to create a simple binary project "full_adder" that adds two binary digits and output it's sum and the carry bit (c_out)"""

"""Operations:
    Sum (S) = A ⊕ B ⊕ c_in: (where ⊕ is the XOR operation) 
            = sum1 ⊕ c_in
        A xor B = (A + B) . not (A and B)
    Carry-out (Cout) = A.B + c_in.sum1
"""

"""variables:
    A = first binary
    B = second binary
    c_in = input carry bit (in this project, from user since we are working with single full adder)
"""
A = int(input("Enter 1 for true, 0 for false: "))
B = int(input("Enter 1 for true, 0 for false: "))
c_in = int(input("Enter 1 for true, 0 for false: "))

# GATE XOR DEFINES: (A + B) . not (A and B)
def get_xor(A, B):
    XOR = (A or B) and not (A and B)
    return int(XOR)

#this function gets the sum: A ⊕ B ⊕ c_in
def get_sum(A, B, c_in):
    """
    
    """
    sum1 = get_xor(A, B)
    Sumf = get_xor(sum1, c_in)
    return(Sumf)
    
#this function gets the carry bit: A.B + c_in.sum1
def get_carry(A, B, c_in):
    sum1 = get_xor(A, B)
    C_out = (A and B) or (c_in and sum1)
    return C_out
    
#this is the main function that will print the sum and carry
def full_adder(A, B, c_in):
    Sum = get_sum(A, B, c_in)
    Carry = get_carry(A, B, c_in)

    return (Sum, Carry)

sum_result, carry_result = full_adder(A, B, c_in)
print("The sum is:", sum_result)
print("The carry is:", carry_result)