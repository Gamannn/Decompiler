// ---- Gigahorse recovered facts ----
// Contract: b05_contract_134
// Public functions (4):
//   ADMIN_FEE()  [0x4469ed14]
//   FEE()  [0xc57981b5]
//   fallback()  [0x00000000]
//   getInvestorDividend(address)  [0x8a93dbdf]
// Storage (3 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
// Access-guarded functions (1):
//   fallback() guarded by 0x0
//   fallback() guarded by 0x1
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x15ef0]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x136f0: v136f0(0x15ef0) = CONST 
    0x13710: JUMPI v136f0(0x15ef0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x172f0]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x4469ed14) = CONST 
    0x3b: v3b = EQ v34, v35(0x4469ed14)
    0x140f0: v140f0(0x172f0) = CONST 
    0x14110: JUMPI v140f0(0x172f0), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x168f0]
    =================================
    0x41: v41(0x8a93dbdf) = CONST 
    0x46: v46 = EQ v41(0x8a93dbdf), v34
    0x14af0: v14af0(0x168f0) = CONST 
    0x14b10: JUMPI v14af0(0x168f0), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x15ef0, 0x17cf0]
    =================================
    0x4c: v4c(0xc57981b5) = CONST 
    0x51: v51 = EQ v4c(0xc57981b5), v34
    0x154f0: v154f0(0x17cf0) = CONST 
    0x15510: JUMPI v154f0(0x17cf0), v51

    Begin block 0x15ef0
    prev=[0x0, 0x4b], succ=[]
    =================================
    0x15f10: v15f10(0x56) = CONST 
    0x15f30: CALLPRIVATE v15f10(0x56)

    Begin block 0x17cf0
    prev=[0x4b], succ=[]
    =================================
    0x17d10: v17d10(0x79ef) = CONST 
    0x17d30: CALLPRIVATE v17d10(0x79ef)

    Begin block 0x168f0
    prev=[0x40], succ=[]
    =================================
    0x16910: v16910(0x15c) = CONST 
    0x16930: CALLPRIVATE v16910(0x15c)

    Begin block 0x172f0
    prev=[0xd], succ=[]
    =================================
    0x17310: v17310(0x58b8) = CONST 
    0x17330: CALLPRIVATE v17310(0x58b8)

}

function getInvestorDividend(address)() public {
    Begin block 0x15c
    prev=[], succ=[0x164, 0x168]
    =================================
    0x15d: v15d = CALLVALUE 
    0x15f: v15f = ISZERO v15d
    0x160: v160(0x168) = CONST 
    0x163: JUMPI v160(0x168), v15f

    Begin block 0x164
    prev=[0x15c], succ=[]
    =================================
    0x164: v164(0x0) = CONST 
    0x167: REVERT v164(0x0), v164(0x0)

    Begin block 0x168
    prev=[0x15c], succ=[0x9b57]
    =================================
    0x16a: v16a(0x9b57) = CONST 
    0x16d: v16d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x182: v182(0x4) = CONST 
    0x184: v184 = CALLDATALOAD v182(0x4)
    0x185: v185 = AND v184, v16d(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c2c: v2c2c(0x186) = CONST 
    0x2c4c: v2c4c_0 = CALLPRIVATE v2c2c(0x186), v185, v16a(0x9b57)

    Begin block 0x9b57
    prev=[0x168], succ=[]
    =================================
    0x9b58: v9b58(0x40) = CONST 
    0x9b5b: v9b5b = MLOAD v9b58(0x40)
    0x9b5e: MSTORE v9b5b, v2c4c_0
    0x9b5f: v9b5f = MLOAD v9b58(0x40)
    0x9b63: v9b63 = SUB v9b5b, v9b5f
    0x9b64: v9b64(0x20) = CONST 
    0x9b66: v9b66 = ADD v9b64(0x20), v9b63
    0x9b68: RETURN v9b5f, v9b66

}

function 0x186(v186arg0, v186arg1) private {
    Begin block 0x186
    prev=[], succ=[0x1ce, 0x1cf]
    =================================
    0x187: v187(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19d: v19d = AND v186arg0, v187(0xffffffffffffffffffffffffffffffffffffffff)
    0x19e: v19e(0x0) = CONST 
    0x1a2: MSTORE v19e(0x0), v19d
    0x1a3: v1a3(0x1) = CONST 
    0x1a5: v1a5(0x20) = CONST 
    0x1a9: MSTORE v1a5(0x20), v1a3(0x1)
    0x1aa: v1aa(0x40) = CONST 
    0x1ae: v1ae = SHA3 v19e(0x0), v1aa(0x40)
    0x1af: v1af = SLOAD v1ae
    0x1b3: MSTORE v1a5(0x20), v19e(0x0)
    0x1b5: v1b5 = SHA3 v19e(0x0), v1aa(0x40)
    0x1b6: v1b6 = SLOAD v1b5
    0x1b7: v1b7(0x15180) = CONST 
    0x1bc: v1bc = TIMESTAMP 
    0x1bd: v1bd = SUB v1bc, v1af
    0x1bf: v1bf(0x64) = CONST 
    0x1c2: v1c2(0x4) = CONST 
    0x1c4: v1c4 = MUL v1c2(0x4), v1b6
    0x1c5: v1c5 = DIV v1c4, v1bf(0x64)
    0x1c6: v1c6 = MUL v1c5, v1bd
    0x1c8: v1c8(0x0) = ISZERO v1b7(0x15180)
    0x1c9: v1c9(0x1) = ISZERO v1c8(0x0)
    0x1ca: v1ca(0x1cf) = CONST 
    0x1cd: JUMPI v1ca(0x1cf), v1c9(0x1)

    Begin block 0x1ce
    prev=[0x186], succ=[]
    =================================
    0x1ce: THROW 

    Begin block 0x1cf
    prev=[0x186], succ=[]
    =================================
    0x1d0: v1d0 = DIV v1c6, v1b7(0x15180)
    0x1d5: RETURNPRIVATE v186arg1, v1d0

}

function fallback()() public {
    Begin block 0x56
    prev=[], succ=[0x6c, 0xb5]
    =================================
    0x57: v57 = CALLER 
    0x58: v58(0x0) = CONST 
    0x5c: MSTORE v58(0x0), v57
    0x5d: v5d(0x20) = CONST 
    0x61: MSTORE v5d(0x20), v58(0x0)
    0x62: v62(0x40) = CONST 
    0x65: v65 = SHA3 v58(0x0), v62(0x40)
    0x66: v66 = SLOAD v65
    0x67: v67 = ISZERO v66
    0x68: v68(0xb5) = CONST 
    0x6b: JUMPI v68(0xb5), v67

    Begin block 0x6c
    prev=[0x56], succ=[0x74]
    =================================
    0x6c: v6c(0x74) = CONST 
    0x70: v70(0x186) = CONST 
    0x73: v73_0 = CALLPRIVATE v70(0x186), v57, v6c(0x74)

    Begin block 0x74
    prev=[0x6c], succ=[0x7f, 0x82]
    =================================
    0x77: v77 = ADDRESS 
    0x78: v78 = BALANCE v77
    0x7a: v7a = LT v73_0, v78
    0x7b: v7b(0x82) = CONST 
    0x7e: JUMPI v7b(0x82), v7a

    Begin block 0x7f
    prev=[0x74], succ=[0x82]
    =================================
    0x80: v80 = ADDRESS 
    0x81: v81 = BALANCE v80
    0x42c: v42c(0x82) = CONST 
    0x44c: JUMP v42c(0x82)

    Begin block 0x82
    prev=[0x74, 0x7f], succ=[0xb5]
    =================================
    0x82_0x0: v82_0 = PHI v81, v73_0
    0x83: v83(0x40) = CONST 
    0x85: v85 = MLOAD v83(0x40)
    0x86: v86(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c: v9c = AND v57, v86(0xffffffffffffffffffffffffffffffffffffffff)
    0x9f: v9f = ISZERO v82_0
    0xa0: va0(0x8fc) = CONST 
    0xa3: va3 = MUL va0(0x8fc), v9f
    0xa7: va7(0x0) = CONST 
    0xaf: vaf = CALL va3, v9c, v82_0, v85, va7(0x0), v85, va7(0x0)
    0xe2c: ve2c(0xb5) = CONST 
    0xe4c: JUMP ve2c(0xb5)

    Begin block 0xb5
    prev=[0x56, 0x82], succ=[0xf6, 0x131]
    =================================
    0xb6: vb6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc: vcc = AND v57, vb6(0xffffffffffffffffffffffffffffffffffffffff)
    0xcd: vcd(0x0) = CONST 
    0xd1: MSTORE vcd(0x0), vcc
    0xd2: vd2(0x1) = CONST 
    0xd4: vd4(0x20) = CONST 
    0xd8: MSTORE vd4(0x20), vd2(0x1)
    0xd9: vd9(0x40) = CONST 
    0xdd: vdd = SHA3 vcd(0x0), vd9(0x40)
    0xde: vde = TIMESTAMP 
    0xe0: SSTORE vdd, vde
    0xe4: MSTORE vd4(0x20), vcd(0x0)
    0xe6: ve6 = SHA3 vcd(0x0), vd9(0x40)
    0xe8: ve8 = SLOAD ve6
    0xe9: ve9 = CALLVALUE 
    0xec: vec = ADD ve9, ve8
    0xef: SSTORE ve6, vec
    0xf0: vf0 = GT ve9, vcd(0x0)
    0xf1: vf1 = ISZERO vf0
    0xf2: vf2(0x131) = CONST 
    0xf5: JUMPI vf2(0x131), vf1

    Begin block 0xf6
    prev=[0xb5], succ=[0x131]
    =================================
    0xf6: vf6(0x2) = CONST 
    0xf8: vf8 = SLOAD vf6(0x2)
    0xf9: vf9(0x40) = CONST 
    0xfb: vfb = MLOAD vf9(0x40)
    0xfc: vfc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x113: v113 = AND vf8, vfc(0xffffffffffffffffffffffffffffffffffffffff)
    0x115: v115(0x64) = CONST 
    0x117: v117(0x4) = CONST 
    0x119: v119 = CALLVALUE 
    0x11a: v11a = MUL v119, v117(0x4)
    0x11b: v11b = DIV v11a, v115(0x64)
    0x11d: v11d = ISZERO v11b
    0x11e: v11e(0x8fc) = CONST 
    0x121: v121 = MUL v11e(0x8fc), v11d
    0x123: v123(0x0) = CONST 
    0x12b: v12b = CALL v121, v113, v11b, vfb, v123(0x0), vfb, v123(0x0)
    0x182c: v182c(0x131) = CONST 
    0x184c: JUMP v182c(0x131)

    Begin block 0x131
    prev=[0xb5, 0xf6], succ=[]
    =================================
    0x134: STOP 

}

function ADMIN_FEE()() public {
    Begin block 0x58b8
    prev=[], succ=[0x226c0x58b8]
    =================================
    0x79af: v79af(0x226c) = CONST 
    0x79cf: JUMP v79af(0x226c)

    Begin block 0x226c0x58b8
    prev=[0x58b8], succ=[0x1410x58b8, 0x13d0x58b8]
    =================================
    0x1360x58b8: v58b8136 = CALLVALUE 
    0x1380x58b8: v58b8138 = ISZERO v58b8136
    0x1390x58b8: v58b8139(0x141) = CONST 
    0x13c0x58b8: JUMPI v58b8139(0x141), v58b8138

    Begin block 0x1410x58b8
    prev=[0x226c0x58b8], succ=[0x1d60x58b8]
    =================================
    0x1430x58b8: v58b8143(0x9b26) = CONST 
    0x1460x58b8: v58b8146(0x1d6) = CONST 
    0x1490x58b8: JUMP v58b8146(0x1d6)

    Begin block 0x1d60x58b8
    prev=[0x1410x58b8], succ=[0x9b260x58b8]
    =================================
    0x1d70x58b8: v58b81d7(0x4) = CONST 
    0x1da0x58b8: JUMP v58b8143(0x9b26)

    Begin block 0x9b260x58b8
    prev=[0x1d60x58b8], succ=[]
    =================================
    0x9b270x58b8: v58b89b27(0x40) = CONST 
    0x9b2a0x58b8: v58b89b2a = MLOAD v58b89b27(0x40)
    0x9b2d0x58b8: MSTORE v58b89b2a, v58b81d7(0x4)
    0x9b2e0x58b8: v58b89b2e = MLOAD v58b89b27(0x40)
    0x9b320x58b8: v58b89b32 = SUB v58b89b2a, v58b89b2e
    0x9b330x58b8: v58b89b33(0x20) = CONST 
    0x9b350x58b8: v58b89b35 = ADD v58b89b33(0x20), v58b89b32
    0x9b370x58b8: RETURN v58b89b2e, v58b89b35

    Begin block 0x13d0x58b8
    prev=[0x226c0x58b8], succ=[]
    =================================
    0x13d0x58b8: v58b813d(0x0) = CONST 
    0x1400x58b8: REVERT v58b813d(0x0), v58b813d(0x0)

}

function FEE()() public {
    Begin block 0x79ef
    prev=[], succ=[0x226c0x79ef]
    =================================
    0x9ae6: v9ae6(0x226c) = CONST 
    0x9b06: JUMP v9ae6(0x226c)

    Begin block 0x226c0x79ef
    prev=[0x79ef], succ=[0x1410x79ef, 0x13d0x79ef]
    =================================
    0x1360x79ef: v79ef136 = CALLVALUE 
    0x1380x79ef: v79ef138 = ISZERO v79ef136
    0x1390x79ef: v79ef139(0x141) = CONST 
    0x13c0x79ef: JUMPI v79ef139(0x141), v79ef138

    Begin block 0x1410x79ef
    prev=[0x226c0x79ef], succ=[0x1d60x79ef]
    =================================
    0x1430x79ef: v79ef143(0x9b26) = CONST 
    0x1460x79ef: v79ef146(0x1d6) = CONST 
    0x1490x79ef: JUMP v79ef146(0x1d6)

    Begin block 0x1d60x79ef
    prev=[0x1410x79ef], succ=[0x9b260x79ef]
    =================================
    0x1d70x79ef: v79ef1d7(0x4) = CONST 
    0x1da0x79ef: JUMP v79ef143(0x9b26)

    Begin block 0x9b260x79ef
    prev=[0x1d60x79ef], succ=[]
    =================================
    0x9b270x79ef: v79ef9b27(0x40) = CONST 
    0x9b2a0x79ef: v79ef9b2a = MLOAD v79ef9b27(0x40)
    0x9b2d0x79ef: MSTORE v79ef9b2a, v79ef1d7(0x4)
    0x9b2e0x79ef: v79ef9b2e = MLOAD v79ef9b27(0x40)
    0x9b320x79ef: v79ef9b32 = SUB v79ef9b2a, v79ef9b2e
    0x9b330x79ef: v79ef9b33(0x20) = CONST 
    0x9b350x79ef: v79ef9b35 = ADD v79ef9b33(0x20), v79ef9b32
    0x9b370x79ef: RETURN v79ef9b2e, v79ef9b35

    Begin block 0x13d0x79ef
    prev=[0x226c0x79ef], succ=[]
    =================================
    0x13d0x79ef: v79ef13d(0x0) = CONST 
    0x1400x79ef: REVERT v79ef13d(0x0), v79ef13d(0x0)

}

