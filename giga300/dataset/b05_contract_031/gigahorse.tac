// ---- Gigahorse recovered facts ----
// Contract: b05_contract_031
// Public functions (4):
//   distribution()  [0x5ee58efc]
//   fallback()  [0x00000000]
//   getCurrentBalance()  [0xa5749710]
//   owner()  [0x8da5cb5b]
// Storage (1 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2b04]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x304: v304(0x2b04) = CONST 
    0x324: JUMPI v304(0x2b04), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x3504]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x5ee58efc) = CONST 
    0x3b: v3b = EQ v34, v35(0x5ee58efc)
    0xd04: vd04(0x3504) = CONST 
    0xd24: JUMPI vd04(0x3504), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x3f04]
    =================================
    0x41: v41(0x8da5cb5b) = CONST 
    0x46: v46 = EQ v41(0x8da5cb5b), v34
    0x1704: v1704(0x3f04) = CONST 
    0x1724: JUMPI v1704(0x3f04), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x2b04, 0x4904]
    =================================
    0x4c: v4c(0xa5749710) = CONST 
    0x51: v51 = EQ v4c(0xa5749710), v34
    0x2104: v2104(0x4904) = CONST 
    0x2124: JUMPI v2104(0x4904), v51

    Begin block 0x2b04
    prev=[0x0, 0x4b], succ=[]
    =================================
    0x2b24: v2b24(0x56) = CONST 
    0x2b44: CALLPRIVATE v2b24(0x56)

    Begin block 0x4904
    prev=[0x4b], succ=[]
    =================================
    0x4924: v4924(0xab) = CONST 
    0x4944: CALLPRIVATE v4924(0xab)

    Begin block 0x3f04
    prev=[0x40], succ=[]
    =================================
    0x3f24: v3f24(0x6d) = CONST 
    0x3f44: CALLPRIVATE v3f24(0x6d)

    Begin block 0x3504
    prev=[0xd], succ=[]
    =================================
    0x3524: v3524(0x58) = CONST 
    0x3544: CALLPRIVATE v3524(0x58)

}

function fallback()() public {
    Begin block 0x56
    prev=[], succ=[]
    =================================
    0x57: STOP 

}

function distribution()() public {
    Begin block 0x58
    prev=[], succ=[0x60, 0x64]
    =================================
    0x59: v59 = CALLVALUE 
    0x5b: v5b = ISZERO v59
    0x5c: v5c(0x64) = CONST 
    0x5f: JUMPI v5c(0x64), v5b

    Begin block 0x60
    prev=[0x58], succ=[]
    =================================
    0x60: v60(0x0) = CONST 
    0x63: REVERT v60(0x0), v60(0x0)

    Begin block 0x64
    prev=[0x58], succ=[0x560x58]
    =================================
    0x66: v66(0x56) = CONST 
    0x69: v69(0xd2) = CONST 
    0x6c: CALLPRIVATE v69(0xd2), v66(0x56)

    Begin block 0x560x58
    prev=[0x64], succ=[]
    =================================
    0x570x58: STOP 

}

function owner()() public {
    Begin block 0x6d
    prev=[], succ=[0x75, 0x79]
    =================================
    0x6e: v6e = CALLVALUE 
    0x70: v70 = ISZERO v6e
    0x71: v71(0x79) = CONST 
    0x74: JUMPI v71(0x79), v70

    Begin block 0x75
    prev=[0x6d], succ=[]
    =================================
    0x75: v75(0x0) = CONST 
    0x78: REVERT v75(0x0), v75(0x0)

    Begin block 0x79
    prev=[0x6d], succ=[0x141]
    =================================
    0x7b: v7b(0x82) = CONST 
    0x7e: v7e(0x141) = CONST 
    0x81: JUMP v7e(0x141)

    Begin block 0x141
    prev=[0x79], succ=[0x82]
    =================================
    0x142: v142(0x0) = CONST 
    0x144: v144 = SLOAD v142(0x0)
    0x145: v145(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15a: v15a = AND v145(0xffffffffffffffffffffffffffffffffffffffff), v144
    0x15c: JUMP v7b(0x82)

    Begin block 0x82
    prev=[0x141], succ=[]
    =================================
    0x83: v83(0x40) = CONST 
    0x86: v86 = MLOAD v83(0x40)
    0x87: v87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e: v9e = AND v15a, v87(0xffffffffffffffffffffffffffffffffffffffff)
    0xa0: MSTORE v86, v9e
    0xa1: va1 = MLOAD v83(0x40)
    0xa5: va5 = SUB v86, va1
    0xa6: va6(0x20) = CONST 
    0xa8: va8 = ADD va6(0x20), va5
    0xaa: RETURN va1, va8

}

function getCurrentBalance()() public {
    Begin block 0xab
    prev=[], succ=[0xb3, 0xb7]
    =================================
    0xac: vac = CALLVALUE 
    0xae: vae = ISZERO vac
    0xaf: vaf(0xb7) = CONST 
    0xb2: JUMPI vaf(0xb7), vae

    Begin block 0xb3
    prev=[0xab], succ=[]
    =================================
    0xb3: vb3(0x0) = CONST 
    0xb6: REVERT vb3(0x0), vb3(0x0)

    Begin block 0xb7
    prev=[0xab], succ=[0x15d]
    =================================
    0xb9: vb9(0xc0) = CONST 
    0xbc: vbc(0x15d) = CONST 
    0xbf: JUMP vbc(0x15d)

    Begin block 0x15d
    prev=[0xb7], succ=[0xc0]
    =================================
    0x15e: v15e = ADDRESS 
    0x15f: v15f = BALANCE v15e
    0x161: JUMP vb9(0xc0)

    Begin block 0xc0
    prev=[0x15d], succ=[]
    =================================
    0xc1: vc1(0x40) = CONST 
    0xc4: vc4 = MLOAD vc1(0x40)
    0xc7: MSTORE vc4, v15f
    0xc8: vc8 = MLOAD vc1(0x40)
    0xcc: vcc = SUB vc4, vc8
    0xcd: vcd(0x20) = CONST 
    0xcf: vcf = ADD vcd(0x20), vcc
    0xd1: RETURN vc8, vcf

}

function 0xd2(vd2arg0) private {
    Begin block 0xd2
    prev=[], succ=[0xf2, 0xf6]
    =================================
    0xd3: vd3(0x0) = CONST 
    0xd5: vd5 = SLOAD vd3(0x0)
    0xd6: vd6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb: veb = AND vd6(0xffffffffffffffffffffffffffffffffffffffff), vd5
    0xec: vec = CALLER 
    0xed: ved = EQ vec, veb
    0xee: vee(0xf6) = CONST 
    0xf1: JUMPI vee(0xf6), ved

    Begin block 0xf2
    prev=[0xd2], succ=[]
    =================================
    0xf2: vf2(0x0) = CONST 
    0xf5: REVERT vf2(0x0), vf2(0x0)

    Begin block 0xf6
    prev=[0xd2], succ=[0x135, 0x13e]
    =================================
    0xf7: vf7(0x0) = CONST 
    0xfa: vfa = SLOAD vf7(0x0)
    0xfb: vfb(0x40) = CONST 
    0xfd: vfd = MLOAD vfb(0x40)
    0xfe: vfe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x115: v115 = AND vfa, vfe(0xffffffffffffffffffffffffffffffffffffffff)
    0x117: v117 = ADDRESS 
    0x118: v118 = BALANCE v117
    0x11a: v11a = ISZERO v118
    0x11b: v11b(0x8fc) = CONST 
    0x11e: v11e = MUL v11b(0x8fc), v11a
    0x128: v128 = CALL v11e, v115, v118, vfd, vf7(0x0), vfd, vf7(0x0)
    0x12e: v12e = ISZERO v128
    0x130: v130 = ISZERO v12e
    0x131: v131(0x13e) = CONST 
    0x134: JUMPI v131(0x13e), v130

    Begin block 0x135
    prev=[0xf6], succ=[]
    =================================
    0x135: v135 = RETURNDATASIZE 
    0x136: v136(0x0) = CONST 
    0x139: RETURNDATACOPY v136(0x0), v136(0x0), v135
    0x13a: v13a = RETURNDATASIZE 
    0x13b: v13b(0x0) = CONST 
    0x13d: REVERT v13b(0x0), v13a

    Begin block 0x13e
    prev=[0xf6], succ=[]
    =================================
    0x140: RETURNPRIVATE vd2arg0

}

