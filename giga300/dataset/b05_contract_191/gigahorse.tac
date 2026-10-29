// ---- Gigahorse recovered facts ----
// Contract: b05_contract_191
// Public functions (3):
//   fallback()  [0x00000000]
//   getBalance()  [0x12065fe0]
//   send(address,uint256)  [0xd0679d34]
// Storage (1 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
// Access-guarded functions (1):
//   send(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x226c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x46c: v46c(0x226c) = CONST 
    0x48c: JUMPI v46c(0x226c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0x2c6c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x12065fe0) = CONST 
    0x19: v19 = EQ v14(0x12065fe0), v12
    0xe6c: ve6c(0x2c6c) = CONST 
    0xe8c: JUMPI ve6c(0x2c6c), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x226c, 0x366c]
    =================================
    0x1f: v1f(0xd0679d34) = CONST 
    0x24: v24 = EQ v1f(0xd0679d34), v12
    0x186c: v186c(0x366c) = CONST 
    0x188c: JUMPI v186c(0x366c), v24

    Begin block 0x226c
    prev=[0x0, 0x1e], succ=[]
    =================================
    0x228c: v228c(0x29) = CONST 
    0x22ac: CALLPRIVATE v228c(0x29)

    Begin block 0x366c
    prev=[0x1e], succ=[]
    =================================
    0x368c: v368c(0x8d) = CONST 
    0x36ac: CALLPRIVATE v368c(0x8d)

    Begin block 0x2c6c
    prev=[0xd], succ=[]
    =================================
    0x2c8c: v2c8c(0x62) = CONST 
    0x2cac: CALLPRIVATE v2c8c(0x62)

}

function fallback()() public {
    Begin block 0x29
    prev=[], succ=[]
    =================================
    0x2a: v2a(0x4d6ce1e535dbade1c23defba91e23b8f791ce5edc0cc320257a2b364e4e38426) = CONST 
    0x4b: v4b = CALLVALUE 
    0x4c: v4c(0x40) = CONST 
    0x4e: v4e = MLOAD v4c(0x40)
    0x52: MSTORE v4e, v4b
    0x53: v53(0x20) = CONST 
    0x55: v55 = ADD v53(0x20), v4e
    0x59: v59(0x40) = CONST 
    0x5b: v5b = MLOAD v59(0x40)
    0x5e: v5e = SUB v55, v5b
    0x60: LOG1 v5b, v5e, v2a(0x4d6ce1e535dbade1c23defba91e23b8f791ce5edc0cc320257a2b364e4e38426)
    0x61: STOP 

}

function getBalance()() public {
    Begin block 0x62
    prev=[], succ=[0x6a, 0x6e]
    =================================
    0x63: v63 = CALLVALUE 
    0x65: v65 = ISZERO v63
    0x66: v66(0x6e) = CONST 
    0x69: JUMPI v66(0x6e), v65

    Begin block 0x6a
    prev=[0x62], succ=[]
    =================================
    0x6a: v6a(0x0) = CONST 
    0x6d: REVERT v6a(0x0), v6a(0x0)

    Begin block 0x6e
    prev=[0x62], succ=[0xe8]
    =================================
    0x70: v70(0x77) = CONST 
    0x73: v73(0xe8) = CONST 
    0x76: JUMP v73(0xe8)

    Begin block 0xe8
    prev=[0x6e], succ=[0x77]
    =================================
    0xe9: ve9(0x0) = CONST 
    0xeb: veb = ADDRESS 
    0xec: vec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x101: v101 = AND vec(0xffffffffffffffffffffffffffffffffffffffff), veb
    0x102: v102 = BALANCE v101
    0x106: JUMP v70(0x77)

    Begin block 0x77
    prev=[0xe8], succ=[]
    =================================
    0x78: v78(0x40) = CONST 
    0x7a: v7a = MLOAD v78(0x40)
    0x7e: MSTORE v7a, v102
    0x7f: v7f(0x20) = CONST 
    0x81: v81 = ADD v7f(0x20), v7a
    0x85: v85(0x40) = CONST 
    0x87: v87 = MLOAD v85(0x40)
    0x8a: v8a = SUB v81, v87
    0x8c: RETURN v87, v8a

}

function send(address,uint256)() public {
    Begin block 0x8d
    prev=[], succ=[0x95, 0x99]
    =================================
    0x8e: v8e = CALLVALUE 
    0x90: v90 = ISZERO v8e
    0x91: v91(0x99) = CONST 
    0x94: JUMPI v91(0x99), v90

    Begin block 0x95
    prev=[0x8d], succ=[]
    =================================
    0x95: v95(0x0) = CONST 
    0x98: REVERT v95(0x0), v95(0x0)

    Begin block 0x99
    prev=[0x8d], succ=[0xac, 0xb0]
    =================================
    0x9b: v9b(0xe6) = CONST 
    0x9e: v9e(0x4) = CONST 
    0xa1: va1 = CALLDATASIZE 
    0xa2: va2 = SUB va1, v9e(0x4)
    0xa3: va3(0x40) = CONST 
    0xa6: va6 = LT va2, va3(0x40)
    0xa7: va7 = ISZERO va6
    0xa8: va8(0xb0) = CONST 
    0xab: JUMPI va8(0xb0), va7

    Begin block 0xac
    prev=[0x99], succ=[]
    =================================
    0xac: vac(0x0) = CONST 
    0xaf: REVERT vac(0x0), vac(0x0)

    Begin block 0xb0
    prev=[0x99], succ=[0x107]
    =================================
    0xb2: vb2 = ADD v9e(0x4), va2
    0xb6: vb6 = CALLDATALOAD v9e(0x4)
    0xb7: vb7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc: vcc = AND vb7(0xffffffffffffffffffffffffffffffffffffffff), vb6
    0xce: vce(0x20) = CONST 
    0xd0: vd0 = ADD vce(0x20), v9e(0x4)
    0xd6: vd6 = CALLDATALOAD vd0
    0xd8: vd8(0x20) = CONST 
    0xda: vda = ADD vd8(0x20), vd0
    0xe2: ve2(0x107) = CONST 
    0xe5: JUMP ve2(0x107)

    Begin block 0x107
    prev=[0xb0], succ=[0x15c, 0x160]
    =================================
    0x108: v108(0x0) = CONST 
    0x10c: v10c = SLOAD v108(0x0)
    0x10e: v10e(0x100) = CONST 
    0x111: v111(0x1) = EXP v10e(0x100), v108(0x0)
    0x113: v113 = DIV v10c, v111(0x1)
    0x114: v114(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x129: v129 = AND v114(0xffffffffffffffffffffffffffffffffffffffff), v113
    0x12a: v12a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13f: v13f = AND v12a(0xffffffffffffffffffffffffffffffffffffffff), v129
    0x140: v140 = CALLER 
    0x141: v141(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x156: v156 = AND v141(0xffffffffffffffffffffffffffffffffffffffff), v140
    0x157: v157 = EQ v156, v13f
    0x158: v158(0x160) = CONST 
    0x15b: JUMPI v158(0x160), v157

    Begin block 0x15c
    prev=[0x107], succ=[]
    =================================
    0x15c: v15c(0x0) = CONST 
    0x15f: REVERT v15c(0x0), v15c(0x0)

    Begin block 0x160
    prev=[0x107], succ=[0x19d, 0x1a6]
    =================================
    0x162: v162(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x177: v177 = AND v162(0xffffffffffffffffffffffffffffffffffffffff), vcc
    0x178: v178(0x8fc) = CONST 
    0x17e: v17e = ISZERO vd6
    0x17f: v17f = MUL v17e, v178(0x8fc)
    0x181: v181(0x40) = CONST 
    0x183: v183 = MLOAD v181(0x40)
    0x184: v184(0x0) = CONST 
    0x186: v186(0x40) = CONST 
    0x188: v188 = MLOAD v186(0x40)
    0x18b: v18b = SUB v183, v188
    0x190: v190 = CALL v17f, v177, vd6, v188, v18b, v188, v184(0x0)
    0x196: v196 = ISZERO v190
    0x198: v198 = ISZERO v196
    0x199: v199(0x1a6) = CONST 
    0x19c: JUMPI v199(0x1a6), v198

    Begin block 0x19d
    prev=[0x160], succ=[]
    =================================
    0x19d: v19d = RETURNDATASIZE 
    0x19e: v19e(0x0) = CONST 
    0x1a1: RETURNDATACOPY v19e(0x0), v19e(0x0), v19d
    0x1a2: v1a2 = RETURNDATASIZE 
    0x1a3: v1a3(0x0) = CONST 
    0x1a5: REVERT v1a3(0x0), v1a2

    Begin block 0x1a6
    prev=[0x160], succ=[0xe6]
    =================================
    0x1a8: v1a8(0x69ca02dd4edd7bf0a4abb9ed3b7af3f14778db5d61921c7dc7cd545266326de2) = CONST 
    0x1cb: v1cb(0x40) = CONST 
    0x1cd: v1cd = MLOAD v1cb(0x40)
    0x1d0: v1d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e5: v1e5 = AND v1d0(0xffffffffffffffffffffffffffffffffffffffff), vcc
    0x1e6: v1e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fb: v1fb = AND v1e6(0xffffffffffffffffffffffffffffffffffffffff), v1e5
    0x1fd: MSTORE v1cd, v1fb
    0x1fe: v1fe(0x20) = CONST 
    0x200: v200 = ADD v1fe(0x20), v1cd
    0x203: MSTORE v200, vd6
    0x204: v204(0x20) = CONST 
    0x206: v206 = ADD v204(0x20), v200
    0x20b: v20b(0x40) = CONST 
    0x20d: v20d = MLOAD v20b(0x40)
    0x210: v210 = SUB v206, v20d
    0x212: LOG1 v20d, v210, v1a8(0x69ca02dd4edd7bf0a4abb9ed3b7af3f14778db5d61921c7dc7cd545266326de2)
    0x215: JUMP v9b(0xe6)

    Begin block 0xe6
    prev=[0x1a6], succ=[]
    =================================
    0xe7: STOP 

}

