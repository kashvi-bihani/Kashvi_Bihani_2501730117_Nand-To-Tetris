// Capstone Part C - Optimized Box
// Roll number K = 17
// Starting row = 17
// Box dimensions = 32 pixels x 20 rows
// Draw only on key press; erase only on key release

// Initialize drawing state
@state
M=0

(LOOP)
    // Check keyboard
    @KBD
    D=M
    @KEY
    D;JNE

    // If no key is pressed, clear only if currently drawn
    @state
    D=M
    @CLEAR
    D;JNE

    @LOOP
    0;JMP

(KEY)
    // If already drawn, don't redraw
    @state
    D=M
    @LOOP
    D;JNE

(DRAW)
    // Starting address: SCREEN + (17 * 32) = 16928
    @16928
    D=A
    @addr
    M=D

    // Height = 20 rows
    @20
    D=A
    @rows
    M=D

(DRAWROW)
    // First 16 pixels
    @addr
    A=M
    M=-1

    // Second 16 pixels
    @addr
    M=M+1
    A=M
    M=-1

    // Advance to the next row
    @addr
    D=M
    @31
    D=D+A
    @addr
    M=D

    // Decrease row counter
    @rows
    M=M-1
    D=M
    @DRAWROW
    D;JGT

    // Mark box as drawn
    @state
    M=1

    @LOOP
    0;JMP

(CLEAR)
    // Starting address
    @16928
    D=A
    @addr
    M=D

    // Height = 20 rows
    @20
    D=A
    @rows
    M=D

(CLEARROW)
    // Clear first 16 pixels
    @addr
    A=M
    M=0

    // Clear second 16 pixels
    @addr
    M=M+1
    A=M
    M=0

    // Advance to next row
    @addr
    D=M
    @31
    D=D+A
    @addr
    M=D

    // Decrease row counter
    @rows
    M=M-1
    D=M
    @CLEARROW
    D;JGT

    // Mark box as erased
    @state
    M=0

    @LOOP
    0;JMP