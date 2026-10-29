// ---- Gigahorse recovered facts ----
// Contract: b05_contract_016
// Public functions (9):
//   amountRaised()  [0x7b3e5e7b]
//   balanceOf(address)  [0x70a08231]
//   beneficiary()  [0x38af3eed]
//   checkGoalReached()  [0x1cb3b20]
//   deadline()  [0x29dcb0cf]
//   fundingGoal()  [0x7a3a0e84]
//   price()  [0xa035b1fe]
//   safeWithdrawal()  [0xfd6b7ef8]
//   tokenReward()  [0x6e66f6e9]
// Storage (9 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x7_0_0]
//   slot 0x7, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x7_1_1]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0x97]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0x97) = CONST 
    0xa: JUMPI v7(0x97), v6

    Begin block 0xb
    prev=[0x0], succ=[0x3f, 0x6282a]
    =================================
    0xb: vb(0x0) = CONST 
    0xd: vd = CALLDATALOAD vb(0x0)
    0xe: ve(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2d: v2d = DIV vd, ve(0x100000000000000000000000000000000000000000000000000000000)
    0x2e: v2e(0xffffffff) = CONST 
    0x33: v33 = AND v2e(0xffffffff), v2d
    0x35: v35(0x1cb3b20) = CONST 
    0x3a: v3a = EQ v35(0x1cb3b20), v33
    0x5ce2a: v5ce2a(0x6282a) = CONST 
    0x5ce4a: JUMPI v5ce2a(0x6282a), v3a

    Begin block 0x3f
    prev=[0xb], succ=[0x4a, 0x6322a]
    =================================
    0x40: v40(0x29dcb0cf) = CONST 
    0x45: v45 = EQ v40(0x29dcb0cf), v33
    0x5d82a: v5d82a(0x6322a) = CONST 
    0x5d84a: JUMPI v5d82a(0x6322a), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x63c2a]
    =================================
    0x4b: v4b(0x38af3eed) = CONST 
    0x50: v50 = EQ v4b(0x38af3eed), v33
    0x5e22a: v5e22a(0x63c2a) = CONST 
    0x5e24a: JUMPI v5e22a(0x63c2a), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x6462a]
    =================================
    0x56: v56(0x6e66f6e9) = CONST 
    0x5b: v5b = EQ v56(0x6e66f6e9), v33
    0x5ec2a: v5ec2a(0x6462a) = CONST 
    0x5ec4a: JUMPI v5ec2a(0x6462a), v5b

    Begin block 0x60
    prev=[0x55], succ=[0x6b, 0x6502a]
    =================================
    0x61: v61(0x70a08231) = CONST 
    0x66: v66 = EQ v61(0x70a08231), v33
    0x5f62a: v5f62a(0x6502a) = CONST 
    0x5f64a: JUMPI v5f62a(0x6502a), v66

    Begin block 0x6b
    prev=[0x60], succ=[0x76, 0x65a2a]
    =================================
    0x6c: v6c(0x7a3a0e84) = CONST 
    0x71: v71 = EQ v6c(0x7a3a0e84), v33
    0x6002a: v6002a(0x65a2a) = CONST 
    0x6004a: JUMPI v6002a(0x65a2a), v71

    Begin block 0x76
    prev=[0x6b], succ=[0x81, 0x6642a]
    =================================
    0x77: v77(0x7b3e5e7b) = CONST 
    0x7c: v7c = EQ v77(0x7b3e5e7b), v33
    0x60a2a: v60a2a(0x6642a) = CONST 
    0x60a4a: JUMPI v60a2a(0x6642a), v7c

    Begin block 0x81
    prev=[0x76], succ=[0x8c, 0x66e2a]
    =================================
    0x82: v82(0xa035b1fe) = CONST 
    0x87: v87 = EQ v82(0xa035b1fe), v33
    0x6142a: v6142a(0x66e2a) = CONST 
    0x6144a: JUMPI v6142a(0x66e2a), v87

    Begin block 0x8c
    prev=[0x81], succ=[0x97, 0x6782a]
    =================================
    0x8d: v8d(0xfd6b7ef8) = CONST 
    0x92: v92 = EQ v8d(0xfd6b7ef8), v33
    0x61e2a: v61e2a(0x6782a) = CONST 
    0x61e4a: JUMPI v61e2a(0x6782a), v92

    Begin block 0x97
    prev=[0x0, 0x8c], succ=[0x98]
    =================================
    0x1224: v1224(0x98) = CONST 
    0x1244: JUMP v1224(0x98)

    Begin block 0x98
    prev=[0x97], succ=[0xb2, 0xb6]
    =================================
    0x99: v99(0x0) = CONST 
    0x9b: v9b(0x7) = CONST 
    0x9d: v9d(0x1) = CONST 
    0xa0: va0 = SLOAD v9b(0x7)
    0xa2: va2(0x100) = CONST 
    0xa5: va5(0x100) = EXP va2(0x100), v9d(0x1)
    0xa7: va7 = DIV va0, va5(0x100)
    0xa8: va8(0xff) = CONST 
    0xaa: vaa = AND va8(0xff), va7
    0xab: vab = ISZERO vaa
    0xac: vac = ISZERO vab
    0xad: vad = ISZERO vac
    0xae: vae(0xb6) = CONST 
    0xb1: JUMPI vae(0xb6), vad

    Begin block 0xb2
    prev=[0x98], succ=[]
    =================================
    0xb2: vb2(0x0) = CONST 
    0xb5: REVERT vb2(0x0), vb2(0x0)

    Begin block 0xb6
    prev=[0x98], succ=[0x161, 0x162]
    =================================
    0xb7: vb7 = CALLVALUE 
    0xbb: vbb(0x6) = CONST 
    0xbd: vbd(0x0) = CONST 
    0xbf: vbf = CALLER 
    0xc0: vc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd5: vd5 = AND vc0(0xffffffffffffffffffffffffffffffffffffffff), vbf
    0xd6: vd6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb: veb = AND vd6(0xffffffffffffffffffffffffffffffffffffffff), vd5
    0xed: MSTORE vbd(0x0), veb
    0xee: vee(0x20) = CONST 
    0xf0: vf0(0x20) = ADD vee(0x20), vbd(0x0)
    0xf3: MSTORE vf0(0x20), vbb(0x6)
    0xf4: vf4(0x20) = CONST 
    0xf6: vf6(0x40) = ADD vf4(0x20), vf0(0x20)
    0xf7: vf7(0x0) = CONST 
    0xf9: vf9 = SHA3 vf7(0x0), vf6(0x40)
    0xfa: vfa(0x0) = CONST 
    0xfe: vfe = SLOAD vf9
    0xff: vff = ADD vfe, vb7
    0x105: SSTORE vf9, vff
    0x108: v108(0x2) = CONST 
    0x10a: v10a(0x0) = CONST 
    0x10e: v10e = SLOAD v108(0x2)
    0x10f: v10f = ADD v10e, vb7
    0x115: SSTORE v108(0x2), v10f
    0x117: v117(0x5) = CONST 
    0x119: v119(0x0) = CONST 
    0x11c: v11c = SLOAD v117(0x5)
    0x11e: v11e(0x100) = CONST 
    0x121: v121(0x1) = EXP v11e(0x100), v119(0x0)
    0x123: v123 = DIV v11c, v121(0x1)
    0x124: v124(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x139: v139 = AND v124(0xffffffffffffffffffffffffffffffffffffffff), v123
    0x13a: v13a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14f: v14f = AND v13a(0xffffffffffffffffffffffffffffffffffffffff), v139
    0x150: v150(0xa9059cbb) = CONST 
    0x155: v155 = CALLER 
    0x156: v156(0x4) = CONST 
    0x158: v158 = SLOAD v156(0x4)
    0x15b: v15b = ISZERO v158
    0x15c: v15c = ISZERO v15b
    0x15d: v15d(0x162) = CONST 
    0x160: JUMPI v15d(0x162), v15c

    Begin block 0x161
    prev=[0xb6], succ=[]
    =================================
    0x161: THROW 

    Begin block 0x162
    prev=[0xb6], succ=[0x1e3, 0x1e7]
    =================================
    0x163: v163 = DIV vb7, v158
    0x164: v164(0x40) = CONST 
    0x166: v166 = MLOAD v164(0x40)
    0x168: v168(0xffffffff) = CONST 
    0x16d: v16d = AND v168(0xffffffff), v150(0xa9059cbb)
    0x16e: v16e(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x18c: v18c = MUL v16e(0x100000000000000000000000000000000000000000000000000000000), v16d
    0x18e: MSTORE v166, v18c
    0x18f: v18f(0x4) = CONST 
    0x191: v191 = ADD v18f(0x4), v166
    0x194: v194(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a9: v1a9 = AND v194(0xffffffffffffffffffffffffffffffffffffffff), v155
    0x1aa: v1aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bf: v1bf = AND v1aa(0xffffffffffffffffffffffffffffffffffffffff), v1a9
    0x1c1: MSTORE v191, v1bf
    0x1c2: v1c2(0x20) = CONST 
    0x1c4: v1c4 = ADD v1c2(0x20), v191
    0x1c7: MSTORE v1c4, v163
    0x1c8: v1c8(0x20) = CONST 
    0x1ca: v1ca = ADD v1c8(0x20), v1c4
    0x1cf: v1cf(0x0) = CONST 
    0x1d1: v1d1(0x40) = CONST 
    0x1d3: v1d3 = MLOAD v1d1(0x40)
    0x1d6: v1d6 = SUB v1ca, v1d3
    0x1d8: v1d8(0x0) = CONST 
    0x1dc: v1dc = EXTCODESIZE v14f
    0x1dd: v1dd = ISZERO v1dc
    0x1de: v1de = ISZERO v1dd
    0x1df: v1df(0x1e7) = CONST 
    0x1e2: JUMPI v1df(0x1e7), v1de

    Begin block 0x1e3
    prev=[0x162], succ=[]
    =================================
    0x1e3: v1e3(0x0) = CONST 
    0x1e6: REVERT v1e3(0x0), v1e3(0x0)

    Begin block 0x1e7
    prev=[0x162], succ=[0x1f4, 0x1f8]
    =================================
    0x1e8: v1e8(0x2c6) = CONST 
    0x1eb: v1eb = GAS 
    0x1ec: v1ec = SUB v1eb, v1e8(0x2c6)
    0x1ed: v1ed = CALL v1ec, v14f, v1d8(0x0), v1d3, v1d6, v1d3, v1cf(0x0)
    0x1ee: v1ee = ISZERO v1ed
    0x1ef: v1ef = ISZERO v1ee
    0x1f0: v1f0(0x1f8) = CONST 
    0x1f3: JUMPI v1f0(0x1f8), v1ef

    Begin block 0x1f4
    prev=[0x1e7], succ=[]
    =================================
    0x1f4: v1f4(0x0) = CONST 
    0x1f7: REVERT v1f4(0x0), v1f4(0x0)

    Begin block 0x1f8
    prev=[0x1e7], succ=[0x274]
    =================================
    0x1fc: v1fc(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x21d: v21d = CALLER 
    0x21f: v21f(0x1) = CONST 
    0x221: v221(0x40) = CONST 
    0x223: v223 = MLOAD v221(0x40)
    0x226: v226(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23b: v23b = AND v226(0xffffffffffffffffffffffffffffffffffffffff), v21d
    0x23c: v23c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x251: v251 = AND v23c(0xffffffffffffffffffffffffffffffffffffffff), v23b
    0x253: MSTORE v223, v251
    0x254: v254(0x20) = CONST 
    0x256: v256 = ADD v254(0x20), v223
    0x259: MSTORE v256, vb7
    0x25a: v25a(0x20) = CONST 
    0x25c: v25c = ADD v25a(0x20), v256
    0x25e: v25e(0x0) = ISZERO v21f(0x1)
    0x25f: v25f(0x1) = ISZERO v25e(0x0)
    0x260: v260(0x0) = ISZERO v25f(0x1)
    0x261: v261(0x1) = ISZERO v260(0x0)
    0x263: MSTORE v25c, v261(0x1)
    0x264: v264(0x20) = CONST 
    0x266: v266 = ADD v264(0x20), v25c
    0x26c: v26c(0x40) = CONST 
    0x26e: v26e = MLOAD v26c(0x40)
    0x271: v271 = SUB v266, v26e
    0x273: LOG1 v26e, v271, v1fc(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x1c24: v1c24(0x274) = CONST 
    0x1c44: JUMP v1c24(0x274)

    Begin block 0x274
    prev=[0x1f8], succ=[]
    =================================
    0x276: STOP 

    Begin block 0x6782a
    prev=[0x8c], succ=[]
    =================================
    0x6784a: v6784a(0x427) = CONST 
    0x6786a: CALLPRIVATE v6784a(0x427)

    Begin block 0x66e2a
    prev=[0x81], succ=[]
    =================================
    0x66e4a: v66e4a(0x3fe) = CONST 
    0x66e6a: CALLPRIVATE v66e4a(0x3fe)

    Begin block 0x6642a
    prev=[0x76], succ=[]
    =================================
    0x6644a: v6644a(0x3d5) = CONST 
    0x6646a: CALLPRIVATE v6644a(0x3d5)

    Begin block 0x65a2a
    prev=[0x6b], succ=[]
    =================================
    0x65a4a: v65a4a(0x3ac) = CONST 
    0x65a6a: CALLPRIVATE v65a4a(0x3ac)

    Begin block 0x6502a
    prev=[0x60], succ=[]
    =================================
    0x6504a: v6504a(0x35f) = CONST 
    0x6506a: CALLPRIVATE v6504a(0x35f)

    Begin block 0x6462a
    prev=[0x55], succ=[]
    =================================
    0x6464a: v6464a(0x30a) = CONST 
    0x6466a: CALLPRIVATE v6464a(0x30a)

    Begin block 0x63c2a
    prev=[0x4a], succ=[]
    =================================
    0x63c4a: v63c4a(0x2b5) = CONST 
    0x63c6a: CALLPRIVATE v63c4a(0x2b5)

    Begin block 0x6322a
    prev=[0x3f], succ=[]
    =================================
    0x6324a: v6324a(0x28c) = CONST 
    0x6326a: CALLPRIVATE v6324a(0x28c)

    Begin block 0x6282a
    prev=[0xb], succ=[]
    =================================
    0x6284a: v6284a(0x277) = CONST 
    0x6286a: CALLPRIVATE v6284a(0x277)

}

function checkGoalReached()() public {
    Begin block 0x277
    prev=[], succ=[0x27e, 0x282]
    =================================
    0x278: v278 = CALLVALUE 
    0x279: v279 = ISZERO v278
    0x27a: v27a(0x282) = CONST 
    0x27d: JUMPI v27a(0x282), v279

    Begin block 0x27e
    prev=[0x277], succ=[]
    =================================
    0x27e: v27e(0x0) = CONST 
    0x281: REVERT v27e(0x0), v27e(0x0)

    Begin block 0x282
    prev=[0x277], succ=[0x28a]
    =================================
    0x283: v283(0x28a) = CONST 
    0x286: v286(0x43c) = CONST 
    0x289: CALLPRIVATE v286(0x43c), v283(0x28a)

    Begin block 0x28a
    prev=[0x282], succ=[]
    =================================
    0x28b: STOP 

}

function deadline()() public {
    Begin block 0x28c
    prev=[], succ=[0x293, 0x297]
    =================================
    0x28d: v28d = CALLVALUE 
    0x28e: v28e = ISZERO v28d
    0x28f: v28f(0x297) = CONST 
    0x292: JUMPI v28f(0x297), v28e

    Begin block 0x293
    prev=[0x28c], succ=[]
    =================================
    0x293: v293(0x0) = CONST 
    0x296: REVERT v293(0x0), v293(0x0)

    Begin block 0x297
    prev=[0x28c], succ=[0x51e]
    =================================
    0x298: v298(0x29f) = CONST 
    0x29b: v29b(0x51e) = CONST 
    0x29e: JUMP v29b(0x51e)

    Begin block 0x51e
    prev=[0x297], succ=[0x29f]
    =================================
    0x51f: v51f(0x3) = CONST 
    0x521: v521 = SLOAD v51f(0x3)
    0x523: JUMP v298(0x29f)

    Begin block 0x29f
    prev=[0x51e], succ=[]
    =================================
    0x2a0: v2a0(0x40) = CONST 
    0x2a2: v2a2 = MLOAD v2a0(0x40)
    0x2a6: MSTORE v2a2, v521
    0x2a7: v2a7(0x20) = CONST 
    0x2a9: v2a9 = ADD v2a7(0x20), v2a2
    0x2ad: v2ad(0x40) = CONST 
    0x2af: v2af = MLOAD v2ad(0x40)
    0x2b2: v2b2 = SUB v2a9, v2af
    0x2b4: RETURN v2af, v2b2

}

function beneficiary()() public {
    Begin block 0x2b5
    prev=[], succ=[0x2bc, 0x2c0]
    =================================
    0x2b6: v2b6 = CALLVALUE 
    0x2b7: v2b7 = ISZERO v2b6
    0x2b8: v2b8(0x2c0) = CONST 
    0x2bb: JUMPI v2b8(0x2c0), v2b7

    Begin block 0x2bc
    prev=[0x2b5], succ=[]
    =================================
    0x2bc: v2bc(0x0) = CONST 
    0x2bf: REVERT v2bc(0x0), v2bc(0x0)

    Begin block 0x2c0
    prev=[0x2b5], succ=[0x524]
    =================================
    0x2c1: v2c1(0x2c8) = CONST 
    0x2c4: v2c4(0x524) = CONST 
    0x2c7: JUMP v2c4(0x524)

    Begin block 0x524
    prev=[0x2c0], succ=[0x2c8]
    =================================
    0x525: v525(0x0) = CONST 
    0x529: v529 = SLOAD v525(0x0)
    0x52b: v52b(0x100) = CONST 
    0x52e: v52e(0x1) = EXP v52b(0x100), v525(0x0)
    0x530: v530 = DIV v529, v52e(0x1)
    0x531: v531(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x546: v546 = AND v531(0xffffffffffffffffffffffffffffffffffffffff), v530
    0x548: JUMP v2c1(0x2c8)

    Begin block 0x2c8
    prev=[0x524], succ=[]
    =================================
    0x2c9: v2c9(0x40) = CONST 
    0x2cb: v2cb = MLOAD v2c9(0x40)
    0x2ce: v2ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e3: v2e3 = AND v2ce(0xffffffffffffffffffffffffffffffffffffffff), v546
    0x2e4: v2e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f9: v2f9 = AND v2e4(0xffffffffffffffffffffffffffffffffffffffff), v2e3
    0x2fb: MSTORE v2cb, v2f9
    0x2fc: v2fc(0x20) = CONST 
    0x2fe: v2fe = ADD v2fc(0x20), v2cb
    0x302: v302(0x40) = CONST 
    0x304: v304 = MLOAD v302(0x40)
    0x307: v307 = SUB v2fe, v304
    0x309: RETURN v304, v307

}

function tokenReward()() public {
    Begin block 0x30a
    prev=[], succ=[0x311, 0x315]
    =================================
    0x30b: v30b = CALLVALUE 
    0x30c: v30c = ISZERO v30b
    0x30d: v30d(0x315) = CONST 
    0x310: JUMPI v30d(0x315), v30c

    Begin block 0x311
    prev=[0x30a], succ=[]
    =================================
    0x311: v311(0x0) = CONST 
    0x314: REVERT v311(0x0), v311(0x0)

    Begin block 0x315
    prev=[0x30a], succ=[0x549]
    =================================
    0x316: v316(0x31d) = CONST 
    0x319: v319(0x549) = CONST 
    0x31c: JUMP v319(0x549)

    Begin block 0x549
    prev=[0x315], succ=[0x31d]
    =================================
    0x54a: v54a(0x5) = CONST 
    0x54c: v54c(0x0) = CONST 
    0x54f: v54f = SLOAD v54a(0x5)
    0x551: v551(0x100) = CONST 
    0x554: v554(0x1) = EXP v551(0x100), v54c(0x0)
    0x556: v556 = DIV v54f, v554(0x1)
    0x557: v557(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x56c: v56c = AND v557(0xffffffffffffffffffffffffffffffffffffffff), v556
    0x56e: JUMP v316(0x31d)

    Begin block 0x31d
    prev=[0x549], succ=[]
    =================================
    0x31e: v31e(0x40) = CONST 
    0x320: v320 = MLOAD v31e(0x40)
    0x323: v323(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x338: v338 = AND v323(0xffffffffffffffffffffffffffffffffffffffff), v56c
    0x339: v339(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x34e: v34e = AND v339(0xffffffffffffffffffffffffffffffffffffffff), v338
    0x350: MSTORE v320, v34e
    0x351: v351(0x20) = CONST 
    0x353: v353 = ADD v351(0x20), v320
    0x357: v357(0x40) = CONST 
    0x359: v359 = MLOAD v357(0x40)
    0x35c: v35c = SUB v353, v359
    0x35e: RETURN v359, v35c

}

function balanceOf(address)() public {
    Begin block 0x35f
    prev=[], succ=[0x366, 0x36a]
    =================================
    0x360: v360 = CALLVALUE 
    0x361: v361 = ISZERO v360
    0x362: v362(0x36a) = CONST 
    0x365: JUMPI v362(0x36a), v361

    Begin block 0x366
    prev=[0x35f], succ=[]
    =================================
    0x366: v366(0x0) = CONST 
    0x369: REVERT v366(0x0), v366(0x0)

    Begin block 0x36a
    prev=[0x35f], succ=[0x56f]
    =================================
    0x36b: v36b(0x396) = CONST 
    0x36e: v36e(0x4) = CONST 
    0x372: v372 = CALLDATALOAD v36e(0x4)
    0x373: v373(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x388: v388 = AND v373(0xffffffffffffffffffffffffffffffffffffffff), v372
    0x38a: v38a(0x20) = CONST 
    0x38c: v38c(0x24) = ADD v38a(0x20), v36e(0x4)
    0x392: v392(0x56f) = CONST 
    0x395: JUMP v392(0x56f)

    Begin block 0x56f
    prev=[0x36a], succ=[0x396]
    =================================
    0x570: v570(0x6) = CONST 
    0x572: v572(0x20) = CONST 
    0x574: MSTORE v572(0x20), v570(0x6)
    0x576: v576(0x0) = CONST 
    0x578: MSTORE v576(0x0), v388
    0x579: v579(0x40) = CONST 
    0x57b: v57b(0x0) = CONST 
    0x57d: v57d = SHA3 v57b(0x0), v579(0x40)
    0x57e: v57e(0x0) = CONST 
    0x584: v584 = SLOAD v57d
    0x586: JUMP v36b(0x396)

    Begin block 0x396
    prev=[0x56f], succ=[]
    =================================
    0x397: v397(0x40) = CONST 
    0x399: v399 = MLOAD v397(0x40)
    0x39d: MSTORE v399, v584
    0x39e: v39e(0x20) = CONST 
    0x3a0: v3a0 = ADD v39e(0x20), v399
    0x3a4: v3a4(0x40) = CONST 
    0x3a6: v3a6 = MLOAD v3a4(0x40)
    0x3a9: v3a9 = SUB v3a0, v3a6
    0x3ab: RETURN v3a6, v3a9

}

function fundingGoal()() public {
    Begin block 0x3ac
    prev=[], succ=[0x3b3, 0x3b7]
    =================================
    0x3ad: v3ad = CALLVALUE 
    0x3ae: v3ae = ISZERO v3ad
    0x3af: v3af(0x3b7) = CONST 
    0x3b2: JUMPI v3af(0x3b7), v3ae

    Begin block 0x3b3
    prev=[0x3ac], succ=[]
    =================================
    0x3b3: v3b3(0x0) = CONST 
    0x3b6: REVERT v3b3(0x0), v3b3(0x0)

    Begin block 0x3b7
    prev=[0x3ac], succ=[0x587]
    =================================
    0x3b8: v3b8(0x3bf) = CONST 
    0x3bb: v3bb(0x587) = CONST 
    0x3be: JUMP v3bb(0x587)

    Begin block 0x587
    prev=[0x3b7], succ=[0x3bf]
    =================================
    0x588: v588(0x1) = CONST 
    0x58a: v58a = SLOAD v588(0x1)
    0x58c: JUMP v3b8(0x3bf)

    Begin block 0x3bf
    prev=[0x587], succ=[]
    =================================
    0x3c0: v3c0(0x40) = CONST 
    0x3c2: v3c2 = MLOAD v3c0(0x40)
    0x3c6: MSTORE v3c2, v58a
    0x3c7: v3c7(0x20) = CONST 
    0x3c9: v3c9 = ADD v3c7(0x20), v3c2
    0x3cd: v3cd(0x40) = CONST 
    0x3cf: v3cf = MLOAD v3cd(0x40)
    0x3d2: v3d2 = SUB v3c9, v3cf
    0x3d4: RETURN v3cf, v3d2

}

function amountRaised()() public {
    Begin block 0x3d5
    prev=[], succ=[0x3dc, 0x3e0]
    =================================
    0x3d6: v3d6 = CALLVALUE 
    0x3d7: v3d7 = ISZERO v3d6
    0x3d8: v3d8(0x3e0) = CONST 
    0x3db: JUMPI v3d8(0x3e0), v3d7

    Begin block 0x3dc
    prev=[0x3d5], succ=[]
    =================================
    0x3dc: v3dc(0x0) = CONST 
    0x3df: REVERT v3dc(0x0), v3dc(0x0)

    Begin block 0x3e0
    prev=[0x3d5], succ=[0x58d]
    =================================
    0x3e1: v3e1(0x3e8) = CONST 
    0x3e4: v3e4(0x58d) = CONST 
    0x3e7: JUMP v3e4(0x58d)

    Begin block 0x58d
    prev=[0x3e0], succ=[0x3e8]
    =================================
    0x58e: v58e(0x2) = CONST 
    0x590: v590 = SLOAD v58e(0x2)
    0x592: JUMP v3e1(0x3e8)

    Begin block 0x3e8
    prev=[0x58d], succ=[]
    =================================
    0x3e9: v3e9(0x40) = CONST 
    0x3eb: v3eb = MLOAD v3e9(0x40)
    0x3ef: MSTORE v3eb, v590
    0x3f0: v3f0(0x20) = CONST 
    0x3f2: v3f2 = ADD v3f0(0x20), v3eb
    0x3f6: v3f6(0x40) = CONST 
    0x3f8: v3f8 = MLOAD v3f6(0x40)
    0x3fb: v3fb = SUB v3f2, v3f8
    0x3fd: RETURN v3f8, v3fb

}

function price()() public {
    Begin block 0x3fe
    prev=[], succ=[0x405, 0x409]
    =================================
    0x3ff: v3ff = CALLVALUE 
    0x400: v400 = ISZERO v3ff
    0x401: v401(0x409) = CONST 
    0x404: JUMPI v401(0x409), v400

    Begin block 0x405
    prev=[0x3fe], succ=[]
    =================================
    0x405: v405(0x0) = CONST 
    0x408: REVERT v405(0x0), v405(0x0)

    Begin block 0x409
    prev=[0x3fe], succ=[0x593]
    =================================
    0x40a: v40a(0x411) = CONST 
    0x40d: v40d(0x593) = CONST 
    0x410: JUMP v40d(0x593)

    Begin block 0x593
    prev=[0x409], succ=[0x411]
    =================================
    0x594: v594(0x4) = CONST 
    0x596: v596 = SLOAD v594(0x4)
    0x598: JUMP v40a(0x411)

    Begin block 0x411
    prev=[0x593], succ=[]
    =================================
    0x412: v412(0x40) = CONST 
    0x414: v414 = MLOAD v412(0x40)
    0x418: MSTORE v414, v596
    0x419: v419(0x20) = CONST 
    0x41b: v41b = ADD v419(0x20), v414
    0x41f: v41f(0x40) = CONST 
    0x421: v421 = MLOAD v41f(0x40)
    0x424: v424 = SUB v41b, v421
    0x426: RETURN v421, v424

}

function safeWithdrawal()() public {
    Begin block 0x427
    prev=[], succ=[0x42e, 0x432]
    =================================
    0x428: v428 = CALLVALUE 
    0x429: v429 = ISZERO v428
    0x42a: v42a(0x432) = CONST 
    0x42d: JUMPI v42a(0x432), v429

    Begin block 0x42e
    prev=[0x427], succ=[]
    =================================
    0x42e: v42e(0x0) = CONST 
    0x431: REVERT v42e(0x0), v42e(0x0)

    Begin block 0x432
    prev=[0x427], succ=[0x43a]
    =================================
    0x433: v433(0x43a) = CONST 
    0x436: v436(0x599) = CONST 
    0x439: CALLPRIVATE v436(0x599), v433(0x43a)

    Begin block 0x43a
    prev=[0x432], succ=[]
    =================================
    0x43b: STOP 

}

function 0x43c(v43carg0) private {
    Begin block 0x43c
    prev=[], succ=[0x448, 0x13ca8]
    =================================
    0x43d: v43d(0x3) = CONST 
    0x43f: v43f = SLOAD v43d(0x3)
    0x440: v440 = TIMESTAMP 
    0x441: v441 = LT v440, v43f
    0x442: v442 = ISZERO v441
    0x443: v443 = ISZERO v442
    0x444: v444(0x13ca8) = CONST 
    0x447: JUMPI v444(0x13ca8), v443

    Begin block 0x448
    prev=[0x43c], succ=[0x455, 0x4fe]
    =================================
    0x448: v448(0x1) = CONST 
    0x44a: v44a = SLOAD v448(0x1)
    0x44b: v44b(0x2) = CONST 
    0x44d: v44d = SLOAD v44b(0x2)
    0x44e: v44e = LT v44d, v44a
    0x44f: v44f = ISZERO v44e
    0x450: v450 = ISZERO v44f
    0x451: v451(0x4fe) = CONST 
    0x454: JUMPI v451(0x4fe), v450

    Begin block 0x455
    prev=[0x448], succ=[0x4fe]
    =================================
    0x455: v455(0x1) = CONST 
    0x457: v457(0x7) = CONST 
    0x459: v459(0x0) = CONST 
    0x45b: v45b(0x100) = CONST 
    0x45e: v45e(0x1) = EXP v45b(0x100), v459(0x0)
    0x460: v460 = SLOAD v457(0x7)
    0x462: v462(0xff) = CONST 
    0x464: v464(0xff) = MUL v462(0xff), v45e(0x1)
    0x465: v465(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v464(0xff)
    0x466: v466 = AND v465(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v460
    0x469: v469(0x0) = ISZERO v455(0x1)
    0x46a: v46a(0x1) = ISZERO v469(0x0)
    0x46b: v46b(0x1) = MUL v46a(0x1), v45e(0x1)
    0x46c: v46c = OR v46b(0x1), v466
    0x46e: SSTORE v457(0x7), v46c
    0x470: v470(0xec3f991caf7857d61663fd1bba1739e04abd4781238508cde554bb849d790c85) = CONST 
    0x491: v491(0x0) = CONST 
    0x495: v495 = SLOAD v491(0x0)
    0x497: v497(0x100) = CONST 
    0x49a: v49a(0x1) = EXP v497(0x100), v491(0x0)
    0x49c: v49c = DIV v495, v49a(0x1)
    0x49d: v49d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4b2: v4b2 = AND v49d(0xffffffffffffffffffffffffffffffffffffffff), v49c
    0x4b3: v4b3(0x2) = CONST 
    0x4b5: v4b5 = SLOAD v4b3(0x2)
    0x4b6: v4b6(0x40) = CONST 
    0x4b8: v4b8 = MLOAD v4b6(0x40)
    0x4bb: v4bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d0: v4d0 = AND v4bb(0xffffffffffffffffffffffffffffffffffffffff), v4b2
    0x4d1: v4d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4e6: v4e6 = AND v4d1(0xffffffffffffffffffffffffffffffffffffffff), v4d0
    0x4e8: MSTORE v4b8, v4e6
    0x4e9: v4e9(0x20) = CONST 
    0x4eb: v4eb = ADD v4e9(0x20), v4b8
    0x4ee: MSTORE v4eb, v4b5
    0x4ef: v4ef(0x20) = CONST 
    0x4f1: v4f1 = ADD v4ef(0x20), v4eb
    0x4f6: v4f6(0x40) = CONST 
    0x4f8: v4f8 = MLOAD v4f6(0x40)
    0x4fb: v4fb = SUB v4f1, v4f8
    0x4fd: LOG1 v4f8, v4fb, v470(0xec3f991caf7857d61663fd1bba1739e04abd4781238508cde554bb849d790c85)
    0x2624: v2624(0x4fe) = CONST 
    0x2644: JUMP v2624(0x4fe)

    Begin block 0x4fe
    prev=[0x448, 0x455], succ=[0x51a]
    =================================
    0x4ff: v4ff(0x1) = CONST 
    0x501: v501(0x7) = CONST 
    0x503: v503(0x1) = CONST 
    0x505: v505(0x100) = CONST 
    0x508: v508(0x100) = EXP v505(0x100), v503(0x1)
    0x50a: v50a = SLOAD v501(0x7)
    0x50c: v50c(0xff) = CONST 
    0x50e: v50e(0xff00) = MUL v50c(0xff), v508(0x100)
    0x50f: v50f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v50e(0xff00)
    0x510: v510 = AND v50f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v50a
    0x513: v513(0x0) = ISZERO v4ff(0x1)
    0x514: v514(0x1) = ISZERO v513(0x0)
    0x515: v515(0x100) = MUL v514(0x1), v508(0x100)
    0x516: v516 = OR v515(0x100), v510
    0x518: SSTORE v501(0x7), v516
    0x3024: v3024(0x51a) = CONST 
    0x3044: JUMP v3024(0x51a)

    Begin block 0x51a
    prev=[0x4fe], succ=[0x21182]
    =================================
    0x3a24: v3a24(0x21182) = CONST 
    0x3a44: JUMP v3a24(0x21182)

    Begin block 0x21182
    prev=[0x51a], succ=[0x2e704]
    =================================
    0x2508b: v2508b(0x2e704) = CONST 
    0x250ab: JUMP v2508b(0x2e704)

    Begin block 0x2e704
    prev=[0x21182], succ=[]
    =================================
    0x2e705: RETURNPRIVATE v43carg0

    Begin block 0x13ca8
    prev=[0x43c], succ=[0x2e6c1]
    =================================
    0x17bb1: v17bb1(0x2e6c1) = CONST 
    0x17bd1: JUMP v17bb1(0x2e6c1)

    Begin block 0x2e6c1
    prev=[0x13ca8], succ=[]
    =================================
    0x2e6c2: RETURNPRIVATE v43carg0

}

function 0x599(v599arg0) private {
    Begin block 0x599
    prev=[], succ=[0x5a7, 0x17bf1]
    =================================
    0x59a: v59a(0x0) = CONST 
    0x59c: v59c(0x3) = CONST 
    0x59e: v59e = SLOAD v59c(0x3)
    0x59f: v59f = TIMESTAMP 
    0x5a0: v5a0 = LT v59f, v59e
    0x5a1: v5a1 = ISZERO v5a0
    0x5a2: v5a2 = ISZERO v5a1
    0x5a3: v5a3(0x17bf1) = CONST 
    0x5a6: JUMPI v5a3(0x17bf1), v5a2

    Begin block 0x5a7
    prev=[0x599], succ=[0x5bd, 0x74a]
    =================================
    0x5a7: v5a7(0x7) = CONST 
    0x5a9: v5a9(0x0) = CONST 
    0x5ac: v5ac = SLOAD v5a7(0x7)
    0x5ae: v5ae(0x100) = CONST 
    0x5b1: v5b1(0x1) = EXP v5ae(0x100), v5a9(0x0)
    0x5b3: v5b3 = DIV v5ac, v5b1(0x1)
    0x5b4: v5b4(0xff) = CONST 
    0x5b6: v5b6 = AND v5b4(0xff), v5b3
    0x5b7: v5b7 = ISZERO v5b6
    0x5b8: v5b8 = ISZERO v5b7
    0x5b9: v5b9(0x74a) = CONST 
    0x5bc: JUMPI v5b9(0x74a), v5b8

    Begin block 0x5bd
    prev=[0x5a7], succ=[0x64d, 0x749]
    =================================
    0x5bd: v5bd(0x6) = CONST 
    0x5bf: v5bf(0x0) = CONST 
    0x5c1: v5c1 = CALLER 
    0x5c2: v5c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d7: v5d7 = AND v5c2(0xffffffffffffffffffffffffffffffffffffffff), v5c1
    0x5d8: v5d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ed: v5ed = AND v5d8(0xffffffffffffffffffffffffffffffffffffffff), v5d7
    0x5ef: MSTORE v5bf(0x0), v5ed
    0x5f0: v5f0(0x20) = CONST 
    0x5f2: v5f2(0x20) = ADD v5f0(0x20), v5bf(0x0)
    0x5f5: MSTORE v5f2(0x20), v5bd(0x6)
    0x5f6: v5f6(0x20) = CONST 
    0x5f8: v5f8(0x40) = ADD v5f6(0x20), v5f2(0x20)
    0x5f9: v5f9(0x0) = CONST 
    0x5fb: v5fb = SHA3 v5f9(0x0), v5f8(0x40)
    0x5fc: v5fc = SLOAD v5fb
    0x5ff: v5ff(0x0) = CONST 
    0x601: v601(0x6) = CONST 
    0x603: v603(0x0) = CONST 
    0x605: v605 = CALLER 
    0x606: v606(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x61b: v61b = AND v606(0xffffffffffffffffffffffffffffffffffffffff), v605
    0x61c: v61c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x631: v631 = AND v61c(0xffffffffffffffffffffffffffffffffffffffff), v61b
    0x633: MSTORE v603(0x0), v631
    0x634: v634(0x20) = CONST 
    0x636: v636(0x20) = ADD v634(0x20), v603(0x0)
    0x639: MSTORE v636(0x20), v601(0x6)
    0x63a: v63a(0x20) = CONST 
    0x63c: v63c(0x40) = ADD v63a(0x20), v636(0x20)
    0x63d: v63d(0x0) = CONST 
    0x63f: v63f = SHA3 v63d(0x0), v63c(0x40)
    0x642: SSTORE v63f, v5ff(0x0)
    0x644: v644(0x0) = CONST 
    0x647: v647 = GT v5fc, v644(0x0)
    0x648: v648 = ISZERO v647
    0x649: v649(0x749) = CONST 
    0x64c: JUMPI v649(0x749), v648

    Begin block 0x64d
    prev=[0x5bd], succ=[0x687, 0x703]
    =================================
    0x64d: v64d = CALLER 
    0x64e: v64e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x663: v663 = AND v64e(0xffffffffffffffffffffffffffffffffffffffff), v64d
    0x664: v664(0x8fc) = CONST 
    0x66a: v66a = ISZERO v5fc
    0x66b: v66b = MUL v66a, v664(0x8fc)
    0x66d: v66d(0x40) = CONST 
    0x66f: v66f = MLOAD v66d(0x40)
    0x670: v670(0x0) = CONST 
    0x672: v672(0x40) = CONST 
    0x674: v674 = MLOAD v672(0x40)
    0x677: v677 = SUB v66f, v674
    0x67c: v67c = CALL v66b, v663, v5fc, v674, v677, v674, v670(0x0)
    0x682: v682 = ISZERO v67c
    0x683: v683(0x703) = CONST 
    0x686: JUMPI v683(0x703), v682

    Begin block 0x687
    prev=[0x64d], succ=[0x748]
    =================================
    0x687: v687(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x6a8: v6a8 = CALLER 
    0x6aa: v6aa(0x0) = CONST 
    0x6ac: v6ac(0x40) = CONST 
    0x6ae: v6ae = MLOAD v6ac(0x40)
    0x6b1: v6b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6c6: v6c6 = AND v6b1(0xffffffffffffffffffffffffffffffffffffffff), v6a8
    0x6c7: v6c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6dc: v6dc = AND v6c7(0xffffffffffffffffffffffffffffffffffffffff), v6c6
    0x6de: MSTORE v6ae, v6dc
    0x6df: v6df(0x20) = CONST 
    0x6e1: v6e1 = ADD v6df(0x20), v6ae
    0x6e4: MSTORE v6e1, v5fc
    0x6e5: v6e5(0x20) = CONST 
    0x6e7: v6e7 = ADD v6e5(0x20), v6e1
    0x6e9: v6e9(0x1) = ISZERO v6aa(0x0)
    0x6ea: v6ea(0x0) = ISZERO v6e9(0x1)
    0x6eb: v6eb(0x1) = ISZERO v6ea(0x0)
    0x6ec: v6ec(0x0) = ISZERO v6eb(0x1)
    0x6ee: MSTORE v6e7, v6ec(0x0)
    0x6ef: v6ef(0x20) = CONST 
    0x6f1: v6f1 = ADD v6ef(0x20), v6e7
    0x6f7: v6f7(0x40) = CONST 
    0x6f9: v6f9 = MLOAD v6f7(0x40)
    0x6fc: v6fc = SUB v6f1, v6f9
    0x6fe: LOG1 v6f9, v6fc, v687(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x6ff: v6ff(0x748) = CONST 
    0x702: JUMP v6ff(0x748)

    Begin block 0x748
    prev=[0x687, 0x703], succ=[0x749]
    =================================
    0x5824: v5824(0x749) = CONST 
    0x5844: JUMP v5824(0x749)

    Begin block 0x749
    prev=[0x5bd, 0x748], succ=[0x74a]
    =================================
    0x6224: v6224(0x74a) = CONST 
    0x6244: JUMP v6224(0x74a)

    Begin block 0x74a
    prev=[0x5a7, 0x749], succ=[0x761, 0x7b2]
    =================================
    0x74b: v74b(0x7) = CONST 
    0x74d: v74d(0x0) = CONST 
    0x750: v750 = SLOAD v74b(0x7)
    0x752: v752(0x100) = CONST 
    0x755: v755(0x1) = EXP v752(0x100), v74d(0x0)
    0x757: v757 = DIV v750, v755(0x1)
    0x758: v758(0xff) = CONST 
    0x75a: v75a = AND v758(0xff), v757
    0x75c: v75c = ISZERO v75a
    0x75d: v75d(0x7b2) = CONST 
    0x760: JUMPI v75d(0x7b2), v75c

    Begin block 0x761
    prev=[0x74a], succ=[0x7b2]
    =================================
    0x762: v762 = CALLER 
    0x763: v763(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x778: v778 = AND v763(0xffffffffffffffffffffffffffffffffffffffff), v762
    0x779: v779(0x0) = CONST 
    0x77d: v77d = SLOAD v779(0x0)
    0x77f: v77f(0x100) = CONST 
    0x782: v782(0x1) = EXP v77f(0x100), v779(0x0)
    0x784: v784 = DIV v77d, v782(0x1)
    0x785: v785(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x79a: v79a = AND v785(0xffffffffffffffffffffffffffffffffffffffff), v784
    0x79b: v79b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7b0: v7b0 = AND v79b(0xffffffffffffffffffffffffffffffffffffffff), v79a
    0x7b1: v7b1 = EQ v7b0, v778
    0x6c24: v6c24(0x7b2) = CONST 
    0x6c44: JUMP v6c24(0x7b2)

    Begin block 0x7b2
    prev=[0x74a, 0x761], succ=[0x7b8, 0x8d1]
    =================================
    0x7b2_0x0: v7b2_0 = PHI v75a, v7b1
    0x7b3: v7b3 = ISZERO v7b2_0
    0x7b4: v7b4(0x8d1) = CONST 
    0x7b7: JUMPI v7b4(0x8d1), v7b3

    Begin block 0x7b8
    prev=[0x7b2], succ=[0x815, 0x8b4]
    =================================
    0x7b8: v7b8(0x0) = CONST 
    0x7bc: v7bc = SLOAD v7b8(0x0)
    0x7be: v7be(0x100) = CONST 
    0x7c1: v7c1(0x1) = EXP v7be(0x100), v7b8(0x0)
    0x7c3: v7c3 = DIV v7bc, v7c1(0x1)
    0x7c4: v7c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d9: v7d9 = AND v7c4(0xffffffffffffffffffffffffffffffffffffffff), v7c3
    0x7da: v7da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ef: v7ef = AND v7da(0xffffffffffffffffffffffffffffffffffffffff), v7d9
    0x7f0: v7f0(0x8fc) = CONST 
    0x7f3: v7f3(0x2) = CONST 
    0x7f5: v7f5 = SLOAD v7f3(0x2)
    0x7f8: v7f8 = ISZERO v7f5
    0x7f9: v7f9 = MUL v7f8, v7f0(0x8fc)
    0x7fb: v7fb(0x40) = CONST 
    0x7fd: v7fd = MLOAD v7fb(0x40)
    0x7fe: v7fe(0x0) = CONST 
    0x800: v800(0x40) = CONST 
    0x802: v802 = MLOAD v800(0x40)
    0x805: v805 = SUB v7fd, v802
    0x80a: v80a = CALL v7f9, v7ef, v7f5, v802, v805, v802, v7fe(0x0)
    0x810: v810 = ISZERO v80a
    0x811: v811(0x8b4) = CONST 
    0x814: JUMPI v811(0x8b4), v810

    Begin block 0x815
    prev=[0x7b8], succ=[0x8d0]
    =================================
    0x815: v815(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x836: v836(0x0) = CONST 
    0x83a: v83a = SLOAD v836(0x0)
    0x83c: v83c(0x100) = CONST 
    0x83f: v83f(0x1) = EXP v83c(0x100), v836(0x0)
    0x841: v841 = DIV v83a, v83f(0x1)
    0x842: v842(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x857: v857 = AND v842(0xffffffffffffffffffffffffffffffffffffffff), v841
    0x858: v858(0x2) = CONST 
    0x85a: v85a = SLOAD v858(0x2)
    0x85b: v85b(0x0) = CONST 
    0x85d: v85d(0x40) = CONST 
    0x85f: v85f = MLOAD v85d(0x40)
    0x862: v862(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x877: v877 = AND v862(0xffffffffffffffffffffffffffffffffffffffff), v857
    0x878: v878(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x88d: v88d = AND v878(0xffffffffffffffffffffffffffffffffffffffff), v877
    0x88f: MSTORE v85f, v88d
    0x890: v890(0x20) = CONST 
    0x892: v892 = ADD v890(0x20), v85f
    0x895: MSTORE v892, v85a
    0x896: v896(0x20) = CONST 
    0x898: v898 = ADD v896(0x20), v892
    0x89a: v89a(0x1) = ISZERO v85b(0x0)
    0x89b: v89b(0x0) = ISZERO v89a(0x1)
    0x89c: v89c(0x1) = ISZERO v89b(0x0)
    0x89d: v89d(0x0) = ISZERO v89c(0x1)
    0x89f: MSTORE v898, v89d(0x0)
    0x8a0: v8a0(0x20) = CONST 
    0x8a2: v8a2 = ADD v8a0(0x20), v898
    0x8a8: v8a8(0x40) = CONST 
    0x8aa: v8aa = MLOAD v8a8(0x40)
    0x8ad: v8ad = SUB v8a2, v8aa
    0x8af: LOG1 v8aa, v8ad, v815(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x8b0: v8b0(0x8d0) = CONST 
    0x8b3: JUMP v8b0(0x8d0)

    Begin block 0x8d0
    prev=[0x815, 0x8b4], succ=[0x8d1]
    =================================
    0x8024: v8024(0x8d1) = CONST 
    0x8044: JUMP v8024(0x8d1)

    Begin block 0x8d1
    prev=[0x7b2, 0x8d0], succ=[0x8d2]
    =================================
    0x8a24: v8a24(0x8d2) = CONST 
    0x8a44: JUMP v8a24(0x8d2)

    Begin block 0x8d2
    prev=[0x8d1], succ=[0x250ec]
    =================================
    0x9424: v9424(0x250ec) = CONST 
    0x9444: JUMP v9424(0x250ec)

    Begin block 0x250ec
    prev=[0x8d2], succ=[0x2e6e2]
    =================================
    0x2e63d: v2e63d(0x2e6e2) = CONST 
    0x2e65d: JUMP v2e63d(0x2e6e2)

    Begin block 0x2e6e2
    prev=[0x250ec], succ=[]
    =================================
    0x2e6e4: RETURNPRIVATE v599arg0

    Begin block 0x8b4
    prev=[0x7b8], succ=[0x8d0]
    =================================
    0x8b5: v8b5(0x0) = CONST 
    0x8b7: v8b7(0x7) = CONST 
    0x8b9: v8b9(0x0) = CONST 
    0x8bb: v8bb(0x100) = CONST 
    0x8be: v8be(0x1) = EXP v8bb(0x100), v8b9(0x0)
    0x8c0: v8c0 = SLOAD v8b7(0x7)
    0x8c2: v8c2(0xff) = CONST 
    0x8c4: v8c4(0xff) = MUL v8c2(0xff), v8be(0x1)
    0x8c5: v8c5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v8c4(0xff)
    0x8c6: v8c6 = AND v8c5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v8c0
    0x8c9: v8c9(0x1) = ISZERO v8b5(0x0)
    0x8ca: v8ca(0x0) = ISZERO v8c9(0x1)
    0x8cb: v8cb(0x0) = MUL v8ca(0x0), v8be(0x1)
    0x8cc: v8cc = OR v8cb(0x0), v8c6
    0x8ce: SSTORE v8b7(0x7), v8cc
    0x7624: v7624(0x8d0) = CONST 
    0x7644: JUMP v7624(0x8d0)

    Begin block 0x703
    prev=[0x64d], succ=[0x748]
    =================================
    0x705: v705(0x6) = CONST 
    0x707: v707(0x0) = CONST 
    0x709: v709 = CALLER 
    0x70a: v70a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x71f: v71f = AND v70a(0xffffffffffffffffffffffffffffffffffffffff), v709
    0x720: v720(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x735: v735 = AND v720(0xffffffffffffffffffffffffffffffffffffffff), v71f
    0x737: MSTORE v707(0x0), v735
    0x738: v738(0x20) = CONST 
    0x73a: v73a(0x20) = ADD v738(0x20), v707(0x0)
    0x73d: MSTORE v73a(0x20), v705(0x6)
    0x73e: v73e(0x20) = CONST 
    0x740: v740(0x40) = ADD v73e(0x20), v73a(0x20)
    0x741: v741(0x0) = CONST 
    0x743: v743 = SHA3 v741(0x0), v740(0x40)
    0x746: SSTORE v743, v5fc
    0x4e24: v4e24(0x748) = CONST 
    0x4e44: JUMP v4e24(0x748)

    Begin block 0x17bf1
    prev=[0x599], succ=[0x2e69f]
    =================================
    0x21142: v21142(0x2e69f) = CONST 
    0x21162: JUMP v21142(0x2e69f)

    Begin block 0x2e69f
    prev=[0x17bf1], succ=[]
    =================================
    0x2e6a1: RETURNPRIVATE v599arg0

}

