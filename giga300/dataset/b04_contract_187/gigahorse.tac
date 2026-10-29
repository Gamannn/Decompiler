// ---- Gigahorse recovered facts ----
// Contract: b04_contract_187
// Public functions (2):
//   buyLambo()  [0x4584afe5]
//   fallback()  [0x00000000]
// Storage (1 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1bd8]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x7d8: v7d8(0x1bd8) = CONST 
    0x7f8: JUMPI v7d8(0x1bd8), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1bd8, 0x25d8]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x4584afe5) = CONST 
    0x3c: v3c = EQ v37(0x4584afe5), v35
    0x11d8: v11d8(0x25d8) = CONST 
    0x11f8: JUMPI v11d8(0x25d8), v3c

    Begin block 0x1bd8
    prev=[0x0, 0xd], succ=[]
    =================================
    0x1bf8: v1bf8(0x41) = CONST 
    0x1c18: CALLPRIVATE v1bf8(0x41)

    Begin block 0x25d8
    prev=[0xd], succ=[]
    =================================
    0x25f8: v25f8(0x87) = CONST 
    0x2618: CALLPRIVATE v25f8(0x87)

}

function fallback()() public {
    Begin block 0x41
    prev=[], succ=[]
    =================================
    0x42: v42 = CALLVALUE 
    0x43: v43 = CALLER 
    0x44: v44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x59: v59 = AND v44(0xffffffffffffffffffffffffffffffffffffffff), v43
    0x5a: v5a(0xef33e970549489dd2e75c841935709372f2926e3b90b56af4040186e9b83b3e4) = CONST 
    0x7b: v7b(0x40) = CONST 
    0x7d: v7d = MLOAD v7b(0x40)
    0x7e: v7e(0x40) = CONST 
    0x80: v80 = MLOAD v7e(0x40)
    0x83: v83 = SUB v7d, v80
    0x85: LOG3 v80, v83, v5a(0xef33e970549489dd2e75c841935709372f2926e3b90b56af4040186e9b83b3e4), v59, v42
    0x86: STOP 

}

function buyLambo()() public {
    Begin block 0x87
    prev=[], succ=[0x8e, 0x92]
    =================================
    0x88: v88 = CALLVALUE 
    0x89: v89 = ISZERO v88
    0x8a: v8a(0x92) = CONST 
    0x8d: JUMPI v8a(0x92), v89

    Begin block 0x8e
    prev=[0x87], succ=[]
    =================================
    0x8e: v8e(0x0) = CONST 
    0x91: REVERT v8e(0x0), v8e(0x0)

    Begin block 0x92
    prev=[0x87], succ=[0x9a]
    =================================
    0x93: v93(0x9a) = CONST 
    0x96: v96(0x9c) = CONST 
    0x99: CALLPRIVATE v96(0x9c), v93(0x9a)

    Begin block 0x9a
    prev=[0x92], succ=[]
    =================================
    0x9b: STOP 

}

function 0x9c(v9carg0) private {
    Begin block 0x9c
    prev=[], succ=[0xaa, 0xfb]
    =================================
    0x9d: v9d(0x7ab5de00) = CONST 
    0xa2: va2 = TIMESTAMP 
    0xa3: va3 = GT va2, v9d(0x7ab5de00)
    0xa5: va5 = ISZERO va3
    0xa6: va6(0xfb) = CONST 
    0xa9: JUMPI va6(0xfb), va5

    Begin block 0xaa
    prev=[0x9c], succ=[0xfb]
    =================================
    0xab: vab(0x0) = CONST 
    0xaf: vaf = SLOAD vab(0x0)
    0xb1: vb1(0x100) = CONST 
    0xb4: vb4(0x1) = EXP vb1(0x100), vab(0x0)
    0xb6: vb6 = DIV vaf, vb4(0x1)
    0xb7: vb7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc: vcc = AND vb7(0xffffffffffffffffffffffffffffffffffffffff), vb6
    0xcd: vcd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe2: ve2 = AND vcd(0xffffffffffffffffffffffffffffffffffffffff), vcc
    0xe3: ve3 = CALLER 
    0xe4: ve4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf9: vf9 = AND ve4(0xffffffffffffffffffffffffffffffffffffffff), ve3
    0xfa: vfa = EQ vf9, ve2
    0x3bc: v3bc(0xfb) = CONST 
    0x3dc: JUMP v3bc(0xfb)

    Begin block 0xfb
    prev=[0x9c, 0xaa], succ=[0x102, 0x106]
    =================================
    0xfb_0x0: vfb_0 = PHI va3, vfa
    0xfc: vfc = ISZERO vfb_0
    0xfd: vfd = ISZERO vfc
    0xfe: vfe(0x106) = CONST 
    0x101: JUMPI vfe(0x106), vfd

    Begin block 0x102
    prev=[0xfb], succ=[]
    =================================
    0x102: v102(0x0) = CONST 
    0x105: REVERT v102(0x0), v102(0x0)

    Begin block 0x106
    prev=[0xfb], succ=[0x19d, 0x1a1]
    =================================
    0x107: v107 = ADDRESS 
    0x108: v108(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11d: v11d = AND v108(0xffffffffffffffffffffffffffffffffffffffff), v107
    0x11e: v11e = BALANCE v11d
    0x11f: v11f(0x96b7d08e1b394cc6c48b5acf3fdaa23e1d0c74b455e5da265ef9b39a03e489b4) = CONST 
    0x140: v140(0x40) = CONST 
    0x142: v142 = MLOAD v140(0x40)
    0x143: v143(0x40) = CONST 
    0x145: v145 = MLOAD v143(0x40)
    0x148: v148 = SUB v142, v145
    0x14a: LOG2 v145, v148, v11f(0x96b7d08e1b394cc6c48b5acf3fdaa23e1d0c74b455e5da265ef9b39a03e489b4), v11e
    0x14b: v14b = CALLER 
    0x14c: v14c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x161: v161 = AND v14c(0xffffffffffffffffffffffffffffffffffffffff), v14b
    0x162: v162(0x8fc) = CONST 
    0x165: v165 = ADDRESS 
    0x166: v166(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17b: v17b = AND v166(0xffffffffffffffffffffffffffffffffffffffff), v165
    0x17c: v17c = BALANCE v17b
    0x17f: v17f = ISZERO v17c
    0x180: v180 = MUL v17f, v162(0x8fc)
    0x182: v182(0x40) = CONST 
    0x184: v184 = MLOAD v182(0x40)
    0x185: v185(0x0) = CONST 
    0x187: v187(0x40) = CONST 
    0x189: v189 = MLOAD v187(0x40)
    0x18c: v18c = SUB v184, v189
    0x191: v191 = CALL v180, v161, v17c, v189, v18c, v189, v185(0x0)
    0x197: v197 = ISZERO v191
    0x198: v198 = ISZERO v197
    0x199: v199(0x1a1) = CONST 
    0x19c: JUMPI v199(0x1a1), v198

    Begin block 0x19d
    prev=[0x106], succ=[]
    =================================
    0x19d: v19d(0x0) = CONST 
    0x1a0: REVERT v19d(0x0), v19d(0x0)

    Begin block 0x1a1
    prev=[0x106], succ=[]
    =================================
    0x1a2: RETURNPRIVATE v9carg0

}

