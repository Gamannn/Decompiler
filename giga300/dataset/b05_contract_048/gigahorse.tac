// ---- Gigahorse recovered facts ----
// Contract: b05_contract_048
// Public functions (3):
//   Buy()  [0x974c86b5]
//   Withdraw()  [0x57ea89b6]
//   fallback()  [0x00000000]
// Storage (1 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xc, 0x203c]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x23c: v23c(0x203c) = CONST 
    0x25c: JUMPI v23c(0x203c), v8

    Begin block 0xc
    prev=[0x0], succ=[0x3f, 0x2a3c]
    =================================
    0xc: vc(0x0) = CONST 
    0xe: ve = CALLDATALOAD vc(0x0)
    0xf: vf(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2e: v2e = DIV ve, vf(0x100000000000000000000000000000000000000000000000000000000)
    0x2f: v2f(0xffffffff) = CONST 
    0x34: v34 = AND v2f(0xffffffff), v2e
    0x36: v36(0x57ea89b6) = CONST 
    0x3b: v3b = EQ v36(0x57ea89b6), v34
    0xc3c: vc3c(0x2a3c) = CONST 
    0xc5c: JUMPI vc3c(0x2a3c), v3b

    Begin block 0x3f
    prev=[0xc], succ=[0x343c, 0x203c]
    =================================
    0x40: v40(0x974c86b5) = CONST 
    0x45: v45 = EQ v40(0x974c86b5), v34
    0x163c: v163c(0x343c) = CONST 
    0x165c: JUMPI v163c(0x343c), v45

    Begin block 0x343c
    prev=[0x3f], succ=[]
    =================================
    0x345c: v345c(0x60) = CONST 
    0x347c: CALLPRIVATE v345c(0x60)

    Begin block 0x203c
    prev=[0x0, 0x3f], succ=[]
    =================================
    0x205c: v205c(0x49) = CONST 
    0x207c: CALLPRIVATE v205c(0x49)

    Begin block 0x2a3c
    prev=[0xc], succ=[]
    =================================
    0x2a5c: v2a5c(0x4e) = CONST 
    0x2a7c: CALLPRIVATE v2a5c(0x4e)

}

function fallback()() public {
    Begin block 0x49
    prev=[], succ=[]
    =================================
    0x4a: v4a(0x0) = CONST 
    0x4d: REVERT v4a(0x0), v4a(0x0)

}

function Withdraw()() public {
    Begin block 0x4e
    prev=[], succ=[0x54, 0x58]
    =================================
    0x4f: v4f = CALLVALUE 
    0x50: v50 = ISZERO v4f
    0x51: v51(0x58) = CONST 
    0x53: JUMPI v51(0x58), v50

    Begin block 0x54
    prev=[0x4e], succ=[]
    =================================
    0x54: v54(0x0) = CONST 
    0x57: REVERT v54(0x0), v54(0x0)

    Begin block 0x58
    prev=[0x4e], succ=[0x5e]
    =================================
    0x59: v59(0x5e) = CONST 
    0x5b: v5b(0x68) = CONST 
    0x5d: CALLPRIVATE v5b(0x68), v59(0x5e)

    Begin block 0x5e
    prev=[0x58], succ=[]
    =================================
    0x5f: STOP 

}

function Buy()() public {
    Begin block 0x60
    prev=[], succ=[0x66]
    =================================
    0x61: v61(0x66) = CONST 
    0x63: v63(0xe1) = CONST 
    0x65: CALLPRIVATE v63(0xe1), v61(0x66)

    Begin block 0x66
    prev=[0x60], succ=[]
    =================================
    0x67: STOP 

}

function 0x68(v68arg0) private {
    Begin block 0x68
    prev=[], succ=[0xdb, 0xdf]
    =================================
    0x69: v69(0x0) = CONST 
    0x6d: v6d = SLOAD v69(0x0)
    0x6f: v6f(0x100) = CONST 
    0x72: v72(0x1) = EXP v6f(0x100), v69(0x0)
    0x74: v74 = DIV v6d, v72(0x1)
    0x75: v75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a: v8a = AND v75(0xffffffffffffffffffffffffffffffffffffffff), v74
    0x8b: v8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa0: va0 = AND v8b(0xffffffffffffffffffffffffffffffffffffffff), v8a
    0xa1: va1(0x8fc) = CONST 
    0xa4: va4 = ADDRESS 
    0xa5: va5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba: vba = AND va5(0xffffffffffffffffffffffffffffffffffffffff), va4
    0xbb: vbb = BALANCE vba
    0xbe: vbe = ISZERO vbb
    0xbf: vbf = MUL vbe, va1(0x8fc)
    0xc1: vc1(0x40) = CONST 
    0xc3: vc3 = MLOAD vc1(0x40)
    0xc4: vc4(0x0) = CONST 
    0xc6: vc6(0x40) = CONST 
    0xc8: vc8 = MLOAD vc6(0x40)
    0xcb: vcb = SUB vc3, vc8
    0xd0: vd0 = CALL vbf, va0, vbb, vc8, vcb, vc8, vc4(0x0)
    0xd6: vd6 = ISZERO vd0
    0xd7: vd7 = ISZERO vd6
    0xd8: vd8(0xdf) = CONST 
    0xda: JUMPI vd8(0xdf), vd7

    Begin block 0xdb
    prev=[0x68], succ=[]
    =================================
    0xdb: vdb(0x0) = CONST 
    0xde: REVERT vdb(0x0), vdb(0x0)

    Begin block 0xdf
    prev=[0x68], succ=[]
    =================================
    0xe0: RETURNPRIVATE v68arg0

}

function 0xe1(ve1arg0) private {
    Begin block 0xe1
    prev=[], succ=[]
    =================================
    0xe2: RETURNPRIVATE ve1arg0

}

