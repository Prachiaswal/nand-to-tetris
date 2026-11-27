// Box.asm - Capstone Project, K = 84
// Box: starts at row 84, 20 rows tall, 16 pixels wide (1 word), at left edge
// Start address = SCREEN + 32*84 = 16384 + 2688 = 19072
// Key pressed -> box black; key released -> box white (disappears)

(LOOP)
    @KBD
    D=M
    @BLACK
    D;JNE           // if key != 0 goto BLACK
    @color
    M=0             // no key: white
    @DRAW
    0;JMP
(BLACK)
    @color
    M=-1            // key pressed: black (all 16 bits = 1)
(DRAW)
    @19072
    D=A
    @addr
    M=D             // addr = start of box
    @20
    D=A
    @count
    M=D             // count = 20 rows
(ROW)
    @color
    D=M
    @addr
    A=M
    M=D             // RAM[addr] = color
    @addr
    D=M
    @32
    D=D+A
    @addr
    M=D             // addr += 32 (next row)
    @count
    M=M-1
    D=M
    @ROW
    D;JGT           // repeat while count > 0
    @LOOP
    0;JMP