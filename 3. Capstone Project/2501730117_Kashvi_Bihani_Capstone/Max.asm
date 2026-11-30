// Compare RAM[0] and RAM[1]
// Store the greater value in RAM[2]

@R0
D=M
@R1
D=D-M
@MAX1
D;JGT

@R1
D=M
@R2
M=D
@END
0;JMP

(MAX1)
@R0
D=M
@R2
M=D

(END)
@END
0;JMP