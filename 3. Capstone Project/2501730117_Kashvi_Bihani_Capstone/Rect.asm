// Draws a rectangle at the top-left of the screen
// The rectangle height is stored in R0
// Uses R1 for current row

@R0
D=M
@row
M=D

(LOOP)
@row
D=M
@END
D;JEQ

@SCREEN
D=A
@row
D=D+M
@address
M=D

@address
A=M
M=-1

@row
M=M-1

@LOOP
0;JMP

(END)
@END
0;JMP