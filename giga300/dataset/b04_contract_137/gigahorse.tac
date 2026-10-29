// ---- Gigahorse recovered facts ----
// Contract: b04_contract_137
// Public functions (4):
//   deposit()  [0xd0e30db0]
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
    prev=[], succ=[0xd, 0x2ce2]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x4e2: v4e2(0x2ce2) = CONST 
    0x502: JUMPI v4e2(0x2ce2), v8

    Begin block 0xd
    prev=[0x0], succ=[0x3b, 0x36e2]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x31: v31(0x12065fe0) = CONST 
    0x36: v36 = EQ v31(0x12065fe0), v2f
    0xee2: vee2(0x36e2) = CONST 
    0xf02: JUMPI vee2(0x36e2), v36

    Begin block 0x3b
    prev=[0xd], succ=[0x46, 0x40e2]
    =================================
    0x3c: v3c(0xd0679d34) = CONST 
    0x41: v41 = EQ v3c(0xd0679d34), v2f
    0x18e2: v18e2(0x40e2) = CONST 
    0x1902: JUMPI v18e2(0x40e2), v41

    Begin block 0x46
    prev=[0x3b], succ=[0x2ce2, 0x4ae2]
    =================================
    0x47: v47(0xd0e30db0) = CONST 
    0x4c: v4c = EQ v47(0xd0e30db0), v2f
    0x22e2: v22e2(0x4ae2) = CONST 
    0x2302: JUMPI v22e2(0x4ae2), v4c

    Begin block 0x2ce2
    prev=[0x0, 0x46], succ=[]
    =================================
    0x2d02: v2d02(0x51) = CONST 
    0x2d22: CALLPRIVATE v2d02(0x51)

    Begin block 0x4ae2
    prev=[0x46], succ=[]
    =================================
    0x4b02: v4b02(0xdc) = CONST 
    0x4b22: CALLPRIVATE v4b02(0xdc)

    Begin block 0x40e2
    prev=[0x3b], succ=[]
    =================================
    0x4102: v4102(0x81) = CONST 
    0x4122: CALLPRIVATE v4102(0x81)

    Begin block 0x36e2
    prev=[0xd], succ=[]
    =================================
    0x3702: v3702(0x56) = CONST 
    0x3722: CALLPRIVATE v3702(0x56)

}

function fallback()() public {
    Begin block 0x51
    prev=[], succ=[]
    =================================
    0x52: v52(0x0) = CONST 
    0x55: REVERT v52(0x0), v52(0x0)

}

function getBalance()() public {
    Begin block 0x56
    prev=[], succ=[0x5e, 0x62]
    =================================
    0x57: v57 = CALLVALUE 
    0x59: v59 = ISZERO v57
    0x5a: v5a(0x62) = CONST 
    0x5d: JUMPI v5a(0x62), v59

    Begin block 0x5e
    prev=[0x56], succ=[]
    =================================
    0x5e: v5e(0x0) = CONST 
    0x61: REVERT v5e(0x0), v5e(0x0)

    Begin block 0x62
    prev=[0x56], succ=[0xe6]
    =================================
    0x64: v64(0x6b) = CONST 
    0x67: v67(0xe6) = CONST 
    0x6a: JUMP v67(0xe6)

    Begin block 0xe6
    prev=[0x62], succ=[0x6b]
    =================================
    0xe7: ve7(0x0) = CONST 
    0xe9: ve9 = ADDRESS 
    0xea: vea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff: vff = AND vea(0xffffffffffffffffffffffffffffffffffffffff), ve9
    0x100: v100 = BALANCE vff
    0x104: JUMP v64(0x6b)

    Begin block 0x6b
    prev=[0xe6], succ=[]
    =================================
    0x6c: v6c(0x40) = CONST 
    0x6e: v6e = MLOAD v6c(0x40)
    0x72: MSTORE v6e, v100
    0x73: v73(0x20) = CONST 
    0x75: v75 = ADD v73(0x20), v6e
    0x79: v79(0x40) = CONST 
    0x7b: v7b = MLOAD v79(0x40)
    0x7e: v7e = SUB v75, v7b
    0x80: RETURN v7b, v7e

}

function send(address,uint256)() public {
    Begin block 0x81
    prev=[], succ=[0x89, 0x8d]
    =================================
    0x82: v82 = CALLVALUE 
    0x84: v84 = ISZERO v82
    0x85: v85(0x8d) = CONST 
    0x88: JUMPI v85(0x8d), v84

    Begin block 0x89
    prev=[0x81], succ=[]
    =================================
    0x89: v89(0x0) = CONST 
    0x8c: REVERT v89(0x0), v89(0x0)

    Begin block 0x8d
    prev=[0x81], succ=[0xa0, 0xa4]
    =================================
    0x8f: v8f(0xda) = CONST 
    0x92: v92(0x4) = CONST 
    0x95: v95 = CALLDATASIZE 
    0x96: v96 = SUB v95, v92(0x4)
    0x97: v97(0x40) = CONST 
    0x9a: v9a = LT v96, v97(0x40)
    0x9b: v9b = ISZERO v9a
    0x9c: v9c(0xa4) = CONST 
    0x9f: JUMPI v9c(0xa4), v9b

    Begin block 0xa0
    prev=[0x8d], succ=[]
    =================================
    0xa0: va0(0x0) = CONST 
    0xa3: REVERT va0(0x0), va0(0x0)

    Begin block 0xa4
    prev=[0x8d], succ=[0x105]
    =================================
    0xa6: va6 = ADD v92(0x4), v96
    0xaa: vaa = CALLDATALOAD v92(0x4)
    0xab: vab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0: vc0 = AND vab(0xffffffffffffffffffffffffffffffffffffffff), vaa
    0xc2: vc2(0x20) = CONST 
    0xc4: vc4 = ADD vc2(0x20), v92(0x4)
    0xca: vca = CALLDATALOAD vc4
    0xcc: vcc(0x20) = CONST 
    0xce: vce = ADD vcc(0x20), vc4
    0xd6: vd6(0x105) = CONST 
    0xd9: JUMP vd6(0x105)

    Begin block 0x105
    prev=[0xa4], succ=[0x15c, 0x160]
    =================================
    0x106: v106(0x0) = CONST 
    0x10a: v10a = SLOAD v106(0x0)
    0x10c: v10c(0x100) = CONST 
    0x10f: v10f(0x1) = EXP v10c(0x100), v106(0x0)
    0x111: v111 = DIV v10a, v10f(0x1)
    0x112: v112(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x127: v127 = AND v112(0xffffffffffffffffffffffffffffffffffffffff), v111
    0x128: v128(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13d: v13d = AND v128(0xffffffffffffffffffffffffffffffffffffffff), v127
    0x13e: v13e = CALLER 
    0x13f: v13f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x154: v154 = AND v13f(0xffffffffffffffffffffffffffffffffffffffff), v13e
    0x155: v155 = EQ v154, v13d
    0x156: v156 = ISZERO v155
    0x157: v157 = ISZERO v156
    0x158: v158(0x160) = CONST 
    0x15b: JUMPI v158(0x160), v157

    Begin block 0x15c
    prev=[0x105], succ=[]
    =================================
    0x15c: v15c(0x0) = CONST 
    0x15f: REVERT v15c(0x0), v15c(0x0)

    Begin block 0x160
    prev=[0x105], succ=[0x19d, 0x1a6]
    =================================
    0x162: v162(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x177: v177 = AND v162(0xffffffffffffffffffffffffffffffffffffffff), vc0
    0x178: v178(0x8fc) = CONST 
    0x17e: v17e = ISZERO vca
    0x17f: v17f = MUL v17e, v178(0x8fc)
    0x181: v181(0x40) = CONST 
    0x183: v183 = MLOAD v181(0x40)
    0x184: v184(0x0) = CONST 
    0x186: v186(0x40) = CONST 
    0x188: v188 = MLOAD v186(0x40)
    0x18b: v18b = SUB v183, v188
    0x190: v190 = CALL v17f, v177, vca, v188, v18b, v188, v184(0x0)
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
    prev=[0x160], succ=[0xda]
    =================================
    0x1a8: v1a8(0x69ca02dd4edd7bf0a4abb9ed3b7af3f14778db5d61921c7dc7cd545266326de2) = CONST 
    0x1cb: v1cb(0x40) = CONST 
    0x1cd: v1cd = MLOAD v1cb(0x40)
    0x1d0: v1d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e5: v1e5 = AND v1d0(0xffffffffffffffffffffffffffffffffffffffff), vc0
    0x1e6: v1e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fb: v1fb = AND v1e6(0xffffffffffffffffffffffffffffffffffffffff), v1e5
    0x1fd: MSTORE v1cd, v1fb
    0x1fe: v1fe(0x20) = CONST 
    0x200: v200 = ADD v1fe(0x20), v1cd
    0x203: MSTORE v200, vca
    0x204: v204(0x20) = CONST 
    0x206: v206 = ADD v204(0x20), v200
    0x20b: v20b(0x40) = CONST 
    0x20d: v20d = MLOAD v20b(0x40)
    0x210: v210 = SUB v206, v20d
    0x212: LOG1 v20d, v210, v1a8(0x69ca02dd4edd7bf0a4abb9ed3b7af3f14778db5d61921c7dc7cd545266326de2)
    0x215: JUMP v8f(0xda)

    Begin block 0xda
    prev=[0x1a6], succ=[]
    =================================
    0xdb: STOP 

}

function deposit()() public {
    Begin block 0xdc
    prev=[], succ=[0x216]
    =================================
    0xdd: vdd(0xe4) = CONST 
    0xe0: ve0(0x216) = CONST 
    0xe3: JUMP ve0(0x216)

    Begin block 0x216
    prev=[0xdc], succ=[0xe4]
    =================================
    0x217: v217(0x4d6ce1e535dbade1c23defba91e23b8f791ce5edc0cc320257a2b364e4e38426) = CONST 
    0x238: v238 = CALLVALUE 
    0x239: v239(0x40) = CONST 
    0x23b: v23b = MLOAD v239(0x40)
    0x23f: MSTORE v23b, v238
    0x240: v240(0x20) = CONST 
    0x242: v242 = ADD v240(0x20), v23b
    0x246: v246(0x40) = CONST 
    0x248: v248 = MLOAD v246(0x40)
    0x24b: v24b = SUB v242, v248
    0x24d: LOG1 v248, v24b, v217(0x4d6ce1e535dbade1c23defba91e23b8f791ce5edc0cc320257a2b364e4e38426)
    0x24e: JUMP vdd(0xe4)

    Begin block 0xe4
    prev=[0x216], succ=[]
    =================================
    0xe5: STOP 

}

