// ---- Gigahorse recovered facts ----
// Contract: b05_contract_073
// Public functions (17):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   burnFrom(address,uint256)  [0x79cc6790]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   icoEndtime()  [0xd211fe86]
//   icoHolder()  [0xa2ebb20b]
//   icoRatio()  [0xb3b8c620]
//   icoSender()  [0xde28fc1d]
//   name()  [0x6fdde03]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   withdraw()  [0x3ccfd60b]
// Storage (10 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
// Access-guarded functions (3):
//   burn(uint256) guarded by 0x4
//   burnFrom(address,uint256) guarded by 0x5
//   transferFrom(address,address,uint256) guarded by 0x5
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x283fc]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1d9fc: v1d9fc(0x283fc) = CONST 
    0x1da1c: JUMPI v1d9fc(0x283fc), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x28dfc]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x1e3fc: v1e3fc(0x28dfc) = CONST 
    0x1e41c: JUMPI v1e3fc(0x28dfc), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x297fc]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x1edfc: v1edfc(0x297fc) = CONST 
    0x1ee1c: JUMPI v1edfc(0x297fc), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x2a1fc]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x1f7fc: v1f7fc(0x2a1fc) = CONST 
    0x1f81c: JUMPI v1f7fc(0x2a1fc), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x2abfc]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x201fc: v201fc(0x2abfc) = CONST 
    0x2021c: JUMPI v201fc(0x2abfc), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x2b5fc]
    =================================
    0x63: v63(0x313ce567) = CONST 
    0x68: v68 = EQ v63(0x313ce567), v35
    0x20bfc: v20bfc(0x2b5fc) = CONST 
    0x20c1c: JUMPI v20bfc(0x2b5fc), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x2bffc]
    =================================
    0x6e: v6e(0x3ccfd60b) = CONST 
    0x73: v73 = EQ v6e(0x3ccfd60b), v35
    0x215fc: v215fc(0x2bffc) = CONST 
    0x2161c: JUMPI v215fc(0x2bffc), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x2c9fc]
    =================================
    0x79: v79(0x42966c68) = CONST 
    0x7e: v7e = EQ v79(0x42966c68), v35
    0x21ffc: v21ffc(0x2c9fc) = CONST 
    0x2201c: JUMPI v21ffc(0x2c9fc), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x2d3fc]
    =================================
    0x84: v84(0x70a08231) = CONST 
    0x89: v89 = EQ v84(0x70a08231), v35
    0x229fc: v229fc(0x2d3fc) = CONST 
    0x22a1c: JUMPI v229fc(0x2d3fc), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x2ddfc]
    =================================
    0x8f: v8f(0x79cc6790) = CONST 
    0x94: v94 = EQ v8f(0x79cc6790), v35
    0x233fc: v233fc(0x2ddfc) = CONST 
    0x2341c: JUMPI v233fc(0x2ddfc), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x2e7fc]
    =================================
    0x9a: v9a(0x95d89b41) = CONST 
    0x9f: v9f = EQ v9a(0x95d89b41), v35
    0x23dfc: v23dfc(0x2e7fc) = CONST 
    0x23e1c: JUMPI v23dfc(0x2e7fc), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x2f1fc]
    =================================
    0xa5: va5(0xa2ebb20b) = CONST 
    0xaa: vaa = EQ va5(0xa2ebb20b), v35
    0x247fc: v247fc(0x2f1fc) = CONST 
    0x2481c: JUMPI v247fc(0x2f1fc), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x2fbfc]
    =================================
    0xb0: vb0(0xa9059cbb) = CONST 
    0xb5: vb5 = EQ vb0(0xa9059cbb), v35
    0x251fc: v251fc(0x2fbfc) = CONST 
    0x2521c: JUMPI v251fc(0x2fbfc), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x305fc]
    =================================
    0xbb: vbb(0xb3b8c620) = CONST 
    0xc0: vc0 = EQ vbb(0xb3b8c620), v35
    0x25bfc: v25bfc(0x305fc) = CONST 
    0x25c1c: JUMPI v25bfc(0x305fc), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x30ffc]
    =================================
    0xc6: vc6(0xd211fe86) = CONST 
    0xcb: vcb = EQ vc6(0xd211fe86), v35
    0x265fc: v265fc(0x30ffc) = CONST 
    0x2661c: JUMPI v265fc(0x30ffc), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x319fc]
    =================================
    0xd1: vd1(0xdd62ed3e) = CONST 
    0xd6: vd6 = EQ vd1(0xdd62ed3e), v35
    0x26ffc: v26ffc(0x319fc) = CONST 
    0x2701c: JUMPI v26ffc(0x319fc), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0x283fc, 0x323fc]
    =================================
    0xdc: vdc(0xde28fc1d) = CONST 
    0xe1: ve1 = EQ vdc(0xde28fc1d), v35
    0x279fc: v279fc(0x323fc) = CONST 
    0x27a1c: JUMPI v279fc(0x323fc), ve1

    Begin block 0x283fc
    prev=[0x0, 0xdb], succ=[]
    =================================
    0x2841c: v2841c(0xe6) = CONST 
    0x2843c: CALLPRIVATE v2841c(0xe6)

    Begin block 0x323fc
    prev=[0xdb], succ=[]
    =================================
    0x3241c: v3241c(0x70f) = CONST 
    0x3243c: CALLPRIVATE v3241c(0x70f)

    Begin block 0x319fc
    prev=[0xd0], succ=[]
    =================================
    0x31a1c: v31a1c(0x698) = CONST 
    0x31a3c: CALLPRIVATE v31a1c(0x698)

    Begin block 0x30ffc
    prev=[0xc5], succ=[]
    =================================
    0x3101c: v3101c(0x66d) = CONST 
    0x3103c: CALLPRIVATE v3101c(0x66d)

    Begin block 0x305fc
    prev=[0xba], succ=[]
    =================================
    0x3061c: v3061c(0x642) = CONST 
    0x3063c: CALLPRIVATE v3061c(0x642)

    Begin block 0x2fbfc
    prev=[0xaf], succ=[]
    =================================
    0x2fc1c: v2fc1c(0x5f5) = CONST 
    0x2fc3c: CALLPRIVATE v2fc1c(0x5f5)

    Begin block 0x2f1fc
    prev=[0xa4], succ=[]
    =================================
    0x2f21c: v2f21c(0x59e) = CONST 
    0x2f23c: CALLPRIVATE v2f21c(0x59e)

    Begin block 0x2e7fc
    prev=[0x99], succ=[]
    =================================
    0x2e81c: v2e81c(0x50e) = CONST 
    0x2e83c: CALLPRIVATE v2e81c(0x50e)

    Begin block 0x2ddfc
    prev=[0x8e], succ=[]
    =================================
    0x2de1c: v2de1c(0x4a9) = CONST 
    0x2de3c: CALLPRIVATE v2de1c(0x4a9)

    Begin block 0x2d3fc
    prev=[0x83], succ=[]
    =================================
    0x2d41c: v2d41c(0x452) = CONST 
    0x2d43c: CALLPRIVATE v2d41c(0x452)

    Begin block 0x2c9fc
    prev=[0x78], succ=[]
    =================================
    0x2ca1c: v2ca1c(0x40d) = CONST 
    0x2ca3c: CALLPRIVATE v2ca1c(0x40d)

    Begin block 0x2bffc
    prev=[0x6d], succ=[]
    =================================
    0x2c01c: v2c01c(0x3f6) = CONST 
    0x2c03c: CALLPRIVATE v2c01c(0x3f6)

    Begin block 0x2b5fc
    prev=[0x62], succ=[]
    =================================
    0x2b61c: v2b61c(0x3c5) = CONST 
    0x2b63c: CALLPRIVATE v2b61c(0x3c5)

    Begin block 0x2abfc
    prev=[0x57], succ=[]
    =================================
    0x2ac1c: v2ac1c(0x340) = CONST 
    0x2ac3c: CALLPRIVATE v2ac1c(0x340)

    Begin block 0x2a1fc
    prev=[0x4c], succ=[]
    =================================
    0x2a21c: v2a21c(0x315) = CONST 
    0x2a23c: CALLPRIVATE v2a21c(0x315)

    Begin block 0x297fc
    prev=[0x41], succ=[]
    =================================
    0x2981c: v2981c(0x2b0) = CONST 
    0x2983c: CALLPRIVATE v2981c(0x2b0)

    Begin block 0x28dfc
    prev=[0xd], succ=[]
    =================================
    0x28e1c: v28e1c(0x220) = CONST 
    0x28e3c: CALLPRIVATE v28e1c(0x220)

}

function 0x1197(v1197arg0) private {
    Begin block 0x1197
    prev=[], succ=[0x11e7, 0xec72]
    =================================
    0x1198: v1198(0x1) = CONST 
    0x119b: v119b = SLOAD v1198(0x1)
    0x119c: v119c(0x1) = CONST 
    0x119f: v119f(0x1) = CONST 
    0x11a1: v11a1 = AND v119f(0x1), v119b
    0x11a2: v11a2 = ISZERO v11a1
    0x11a3: v11a3(0x100) = CONST 
    0x11a6: v11a6 = MUL v11a3(0x100), v11a2
    0x11a7: v11a7 = SUB v11a6, v119c(0x1)
    0x11a8: v11a8 = AND v11a7, v119b
    0x11a9: v11a9(0x2) = CONST 
    0x11ac: v11ac = DIV v11a8, v11a9(0x2)
    0x11ae: v11ae(0x1f) = CONST 
    0x11b0: v11b0 = ADD v11ae(0x1f), v11ac
    0x11b1: v11b1(0x20) = CONST 
    0x11b5: v11b5 = DIV v11b0, v11b1(0x20)
    0x11b6: v11b6 = MUL v11b5, v11b1(0x20)
    0x11b7: v11b7(0x20) = CONST 
    0x11b9: v11b9 = ADD v11b7(0x20), v11b6
    0x11ba: v11ba(0x40) = CONST 
    0x11bc: v11bc = MLOAD v11ba(0x40)
    0x11bf: v11bf = ADD v11bc, v11b9
    0x11c0: v11c0(0x40) = CONST 
    0x11c2: MSTORE v11c0(0x40), v11bf
    0x11c9: MSTORE v11bc, v11ac
    0x11ca: v11ca(0x20) = CONST 
    0x11cc: v11cc = ADD v11ca(0x20), v11bc
    0x11cf: v11cf = SLOAD v1198(0x1)
    0x11d0: v11d0(0x1) = CONST 
    0x11d3: v11d3(0x1) = CONST 
    0x11d5: v11d5 = AND v11d3(0x1), v11cf
    0x11d6: v11d6 = ISZERO v11d5
    0x11d7: v11d7(0x100) = CONST 
    0x11da: v11da = MUL v11d7(0x100), v11d6
    0x11db: v11db = SUB v11da, v11d0(0x1)
    0x11dc: v11dc = AND v11db, v11cf
    0x11dd: v11dd(0x2) = CONST 
    0x11e0: v11e0 = DIV v11dc, v11dd(0x2)
    0x11e2: v11e2 = ISZERO v11e0
    0x11e3: v11e3(0xec72) = CONST 
    0x11e6: JUMPI v11e3(0xec72), v11e2

    Begin block 0x11e7
    prev=[0x1197], succ=[0x11ef, 0x1202]
    =================================
    0x11e8: v11e8(0x1f) = CONST 
    0x11ea: v11ea = LT v11e8(0x1f), v11e0
    0x11eb: v11eb(0x1202) = CONST 
    0x11ee: JUMPI v11eb(0x1202), v11ea

    Begin block 0x11ef
    prev=[0x11e7], succ=[0xec99]
    =================================
    0x11ef: v11ef(0x100) = CONST 
    0x11f4: v11f4 = SLOAD v1198(0x1)
    0x11f5: v11f5 = DIV v11f4, v11ef(0x100)
    0x11f6: v11f6 = MUL v11f5, v11ef(0x100)
    0x11f8: MSTORE v11cc, v11f6
    0x11fa: v11fa(0x20) = CONST 
    0x11fc: v11fc = ADD v11fa(0x20), v11cc
    0x11fe: v11fe(0xec99) = CONST 
    0x1201: JUMP v11fe(0xec99)

    Begin block 0xec99
    prev=[0x11ef], succ=[]
    =================================
    0xeca0: RETURNPRIVATE v1197arg0, v11bc, v1197arg0

    Begin block 0x1202
    prev=[0x11e7], succ=[0x1210]
    =================================
    0x1204: v1204 = ADD v11cc, v11e0
    0x1207: v1207(0x0) = CONST 
    0x1209: MSTORE v1207(0x0), v1198(0x1)
    0x120a: v120a(0x20) = CONST 
    0x120c: v120c(0x0) = CONST 
    0x120e: v120e = SHA3 v120c(0x0), v120a(0x20)
    0x6be2: v6be2(0x1210) = CONST 
    0x6c02: JUMP v6be2(0x1210)

    Begin block 0x1210
    prev=[0x1202, 0x1210], succ=[0x1210, 0x1224]
    =================================
    0x1210_0x0: v1210_0 = PHI v11cc, v121c
    0x1210_0x1: v1210_1 = PHI v120e, v1218
    0x1212: v1212 = SLOAD v1210_1
    0x1214: MSTORE v1210_0, v1212
    0x1216: v1216(0x1) = CONST 
    0x1218: v1218 = ADD v1216(0x1), v1210_1
    0x121a: v121a(0x20) = CONST 
    0x121c: v121c = ADD v121a(0x20), v1210_0
    0x121f: v121f = GT v1204, v121c
    0x1220: v1220(0x1210) = CONST 
    0x1223: JUMPI v1220(0x1210), v121f

    Begin block 0x1224
    prev=[0x1210], succ=[0xecc0]
    =================================
    0x1226: v1226 = SUB v121c, v1204
    0x1227: v1227(0x1f) = CONST 
    0x1229: v1229 = AND v1227(0x1f), v1226
    0x122b: v122b = ADD v1204, v1229
    0x75e2: v75e2(0xecc0) = CONST 
    0x7602: JUMP v75e2(0xecc0)

    Begin block 0xecc0
    prev=[0x1224], succ=[]
    =================================
    0xecc7: RETURNPRIVATE v1197arg0, v11bc, v1197arg0

    Begin block 0xec72
    prev=[0x1197], succ=[]
    =================================
    0xec79: RETURNPRIVATE v1197arg0, v11bc, v1197arg0

}

function 0x125b(v125barg0, v125barg1, v125barg2) private {
    Begin block 0x125b
    prev=[], succ=[0x1266]
    =================================
    0x125c: v125c(0x1266) = CONST 
    0x125f: v125f = CALLER 
    0x1262: v1262(0x766) = CONST 
    0x1265: CALLPRIVATE v1262(0x766), v125barg0, v125barg1, v125f, v125c(0x1266)

    Begin block 0x1266
    prev=[0x125b], succ=[]
    =================================
    0x1269: RETURNPRIVATE v125barg2

}

function name()() public {
    Begin block 0x220
    prev=[], succ=[0x228, 0x22c]
    =================================
    0x221: v221 = CALLVALUE 
    0x223: v223 = ISZERO v221
    0x224: v224(0x22c) = CONST 
    0x227: JUMPI v224(0x22c), v223

    Begin block 0x228
    prev=[0x220], succ=[]
    =================================
    0x228: v228(0x0) = CONST 
    0x22b: REVERT v228(0x0), v228(0x0)

    Begin block 0x22c
    prev=[0x220], succ=[0x235]
    =================================
    0x22e: v22e(0x235) = CONST 
    0x231: v231(0xa7c) = CONST 
    0x234: v234_0, v234_1 = CALLPRIVATE v231(0xa7c), v22e(0x235)

    Begin block 0x235
    prev=[0x22c], succ=[0x25a]
    =================================
    0x236: v236(0x40) = CONST 
    0x238: v238 = MLOAD v236(0x40)
    0x23b: v23b(0x20) = CONST 
    0x23d: v23d = ADD v23b(0x20), v238
    0x240: v240 = SUB v23d, v238
    0x242: MSTORE v238, v240
    0x246: v246 = MLOAD v234_0
    0x248: MSTORE v23d, v246
    0x249: v249(0x20) = CONST 
    0x24b: v24b = ADD v249(0x20), v23d
    0x24f: v24f = MLOAD v234_0
    0x251: v251(0x20) = CONST 
    0x253: v253 = ADD v251(0x20), v234_0
    0x258: v258(0x0) = CONST 
    0x2fe2: v2fe2(0x25a) = CONST 
    0x3002: JUMP v2fe2(0x25a)

    Begin block 0x25a
    prev=[0x235, 0x263], succ=[0x263, 0x275]
    =================================
    0x25a_0x0: v25a_0 = PHI v258(0x0), v26e
    0x25d: v25d = LT v25a_0, v24f
    0x25e: v25e = ISZERO v25d
    0x25f: v25f(0x275) = CONST 
    0x262: JUMPI v25f(0x275), v25e

    Begin block 0x263
    prev=[0x25a], succ=[0x25a]
    =================================
    0x263_0x0: v263_0 = PHI v258(0x0), v26e
    0x265: v265 = ADD v253, v263_0
    0x266: v266 = MLOAD v265
    0x269: v269 = ADD v24b, v263_0
    0x26a: MSTORE v269, v266
    0x26b: v26b(0x20) = CONST 
    0x26e: v26e = ADD v263_0, v26b(0x20)
    0x271: v271(0x25a) = CONST 
    0x274: JUMP v271(0x25a)

    Begin block 0x275
    prev=[0x25a], succ=[0x289, 0x2a2]
    =================================
    0x27e: v27e = ADD v24f, v24b
    0x280: v280(0x1f) = CONST 
    0x282: v282 = AND v280(0x1f), v24f
    0x284: v284 = ISZERO v282
    0x285: v285(0x2a2) = CONST 
    0x288: JUMPI v285(0x2a2), v284

    Begin block 0x289
    prev=[0x275], succ=[0x2a2]
    =================================
    0x28b: v28b = SUB v27e, v282
    0x28d: v28d = MLOAD v28b
    0x28e: v28e(0x1) = CONST 
    0x291: v291(0x20) = CONST 
    0x293: v293 = SUB v291(0x20), v282
    0x294: v294(0x100) = CONST 
    0x297: v297 = EXP v294(0x100), v293
    0x298: v298 = SUB v297, v28e(0x1)
    0x299: v299 = NOT v298
    0x29a: v29a = AND v299, v28d
    0x29c: MSTORE v28b, v29a
    0x29d: v29d(0x20) = CONST 
    0x29f: v29f = ADD v29d(0x20), v28b
    0x39e2: v39e2(0x2a2) = CONST 
    0x3a02: JUMP v39e2(0x2a2)

    Begin block 0x2a2
    prev=[0x275, 0x289], succ=[]
    =================================
    0x2a2_0x1: v2a2_1 = PHI v27e, v29f
    0x2a8: v2a8(0x40) = CONST 
    0x2aa: v2aa = MLOAD v2a8(0x40)
    0x2ad: v2ad = SUB v2a2_1, v2aa
    0x2af: RETURN v2aa, v2ad

}

function approve(address,uint256)() public {
    Begin block 0x2b0
    prev=[], succ=[0x2b8, 0x2bc]
    =================================
    0x2b1: v2b1 = CALLVALUE 
    0x2b3: v2b3 = ISZERO v2b1
    0x2b4: v2b4(0x2bc) = CONST 
    0x2b7: JUMPI v2b4(0x2bc), v2b3

    Begin block 0x2b8
    prev=[0x2b0], succ=[]
    =================================
    0x2b8: v2b8(0x0) = CONST 
    0x2bb: REVERT v2b8(0x0), v2b8(0x0)

    Begin block 0x2bc
    prev=[0x2b0], succ=[0xb1a]
    =================================
    0x2be: v2be(0x2fb) = CONST 
    0x2c1: v2c1(0x4) = CONST 
    0x2c4: v2c4 = CALLDATASIZE 
    0x2c5: v2c5 = SUB v2c4, v2c1(0x4)
    0x2c7: v2c7 = ADD v2c1(0x4), v2c5
    0x2cb: v2cb = CALLDATALOAD v2c1(0x4)
    0x2cc: v2cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e1: v2e1 = AND v2cc(0xffffffffffffffffffffffffffffffffffffffff), v2cb
    0x2e3: v2e3(0x20) = CONST 
    0x2e5: v2e5(0x24) = ADD v2e3(0x20), v2c1(0x4)
    0x2eb: v2eb = CALLDATALOAD v2e5(0x24)
    0x2ed: v2ed(0x20) = CONST 
    0x2ef: v2ef(0x44) = ADD v2ed(0x20), v2e5(0x24)
    0x2f7: v2f7(0xb1a) = CONST 
    0x2fa: JUMP v2f7(0xb1a)

    Begin block 0xb1a
    prev=[0x2bc], succ=[0x2fb]
    =================================
    0xb1b: vb1b(0x0) = CONST 
    0xb1e: vb1e(0x5) = CONST 
    0xb20: vb20(0x0) = CONST 
    0xb22: vb22 = CALLER 
    0xb23: vb23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb38: vb38 = AND vb23(0xffffffffffffffffffffffffffffffffffffffff), vb22
    0xb39: vb39(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb4e: vb4e = AND vb39(0xffffffffffffffffffffffffffffffffffffffff), vb38
    0xb50: MSTORE vb20(0x0), vb4e
    0xb51: vb51(0x20) = CONST 
    0xb53: vb53(0x20) = ADD vb51(0x20), vb20(0x0)
    0xb56: MSTORE vb53(0x20), vb1e(0x5)
    0xb57: vb57(0x20) = CONST 
    0xb59: vb59(0x40) = ADD vb57(0x20), vb53(0x20)
    0xb5a: vb5a(0x0) = CONST 
    0xb5c: vb5c = SHA3 vb5a(0x0), vb59(0x40)
    0xb5d: vb5d(0x0) = CONST 
    0xb60: vb60(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb75: vb75 = AND vb60(0xffffffffffffffffffffffffffffffffffffffff), v2e1
    0xb76: vb76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8b: vb8b = AND vb76(0xffffffffffffffffffffffffffffffffffffffff), vb75
    0xb8d: MSTORE vb5d(0x0), vb8b
    0xb8e: vb8e(0x20) = CONST 
    0xb90: vb90(0x20) = ADD vb8e(0x20), vb5d(0x0)
    0xb93: MSTORE vb90(0x20), vb5c
    0xb94: vb94(0x20) = CONST 
    0xb96: vb96(0x40) = ADD vb94(0x20), vb90(0x20)
    0xb97: vb97(0x0) = CONST 
    0xb99: vb99 = SHA3 vb97(0x0), vb96(0x40)
    0xb9c: SSTORE vb99, v2eb
    0xb9f: vb9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb4: vbb4 = AND vb9f(0xffffffffffffffffffffffffffffffffffffffff), v2e1
    0xbb5: vbb5 = CALLER 
    0xbb6: vbb6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbcb: vbcb = AND vbb6(0xffffffffffffffffffffffffffffffffffffffff), vbb5
    0xbcc: vbcc(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xbee: vbee(0x40) = CONST 
    0xbf0: vbf0 = MLOAD vbee(0x40)
    0xbf4: MSTORE vbf0, v2eb
    0xbf5: vbf5(0x20) = CONST 
    0xbf7: vbf7 = ADD vbf5(0x20), vbf0
    0xbfb: vbfb(0x40) = CONST 
    0xbfd: vbfd = MLOAD vbfb(0x40)
    0xc00: vc00 = SUB vbf7, vbfd
    0xc02: LOG3 vbfd, vc00, vbcc(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vbcb, vbb4
    0xc03: vc03(0x1) = CONST 
    0xc0b: JUMP v2be(0x2fb)

    Begin block 0x2fb
    prev=[0xb1a], succ=[]
    =================================
    0x2fc: v2fc(0x40) = CONST 
    0x2fe: v2fe = MLOAD v2fc(0x40)
    0x301: v301 = ISZERO vc03(0x1)
    0x302: v302 = ISZERO v301
    0x303: v303 = ISZERO v302
    0x304: v304 = ISZERO v303
    0x306: MSTORE v2fe, v304
    0x307: v307(0x20) = CONST 
    0x309: v309 = ADD v307(0x20), v2fe
    0x30d: v30d(0x40) = CONST 
    0x30f: v30f = MLOAD v30d(0x40)
    0x312: v312 = SUB v309, v30f
    0x314: RETURN v30f, v312

}

function totalSupply()() public {
    Begin block 0x315
    prev=[], succ=[0x31d, 0x321]
    =================================
    0x316: v316 = CALLVALUE 
    0x318: v318 = ISZERO v316
    0x319: v319(0x321) = CONST 
    0x31c: JUMPI v319(0x321), v318

    Begin block 0x31d
    prev=[0x315], succ=[]
    =================================
    0x31d: v31d(0x0) = CONST 
    0x320: REVERT v31d(0x0), v31d(0x0)

    Begin block 0x321
    prev=[0x315], succ=[0xc0c]
    =================================
    0x323: v323(0x32a) = CONST 
    0x326: v326(0xc0c) = CONST 
    0x329: JUMP v326(0xc0c)

    Begin block 0xc0c
    prev=[0x321], succ=[0x32a]
    =================================
    0xc0d: vc0d(0x3) = CONST 
    0xc0f: vc0f = SLOAD vc0d(0x3)
    0xc11: JUMP v323(0x32a)

    Begin block 0x32a
    prev=[0xc0c], succ=[]
    =================================
    0x32b: v32b(0x40) = CONST 
    0x32d: v32d = MLOAD v32b(0x40)
    0x331: MSTORE v32d, vc0f
    0x332: v332(0x20) = CONST 
    0x334: v334 = ADD v332(0x20), v32d
    0x338: v338(0x40) = CONST 
    0x33a: v33a = MLOAD v338(0x40)
    0x33d: v33d = SUB v334, v33a
    0x33f: RETURN v33a, v33d

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x340
    prev=[], succ=[0x348, 0x34c]
    =================================
    0x341: v341 = CALLVALUE 
    0x343: v343 = ISZERO v341
    0x344: v344(0x34c) = CONST 
    0x347: JUMPI v344(0x34c), v343

    Begin block 0x348
    prev=[0x340], succ=[]
    =================================
    0x348: v348(0x0) = CONST 
    0x34b: REVERT v348(0x0), v348(0x0)

    Begin block 0x34c
    prev=[0x340], succ=[0xc12]
    =================================
    0x34e: v34e(0x3ab) = CONST 
    0x351: v351(0x4) = CONST 
    0x354: v354 = CALLDATASIZE 
    0x355: v355 = SUB v354, v351(0x4)
    0x357: v357 = ADD v351(0x4), v355
    0x35b: v35b = CALLDATALOAD v351(0x4)
    0x35c: v35c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x371: v371 = AND v35c(0xffffffffffffffffffffffffffffffffffffffff), v35b
    0x373: v373(0x20) = CONST 
    0x375: v375(0x24) = ADD v373(0x20), v351(0x4)
    0x37b: v37b = CALLDATALOAD v375(0x24)
    0x37c: v37c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x391: v391 = AND v37c(0xffffffffffffffffffffffffffffffffffffffff), v37b
    0x393: v393(0x20) = CONST 
    0x395: v395(0x44) = ADD v393(0x20), v375(0x24)
    0x39b: v39b = CALLDATALOAD v395(0x44)
    0x39d: v39d(0x20) = CONST 
    0x39f: v39f(0x64) = ADD v39d(0x20), v395(0x44)
    0x3a7: v3a7(0xc12) = CONST 
    0x3aa: JUMP v3a7(0xc12)

    Begin block 0xc12
    prev=[0x34c], succ=[0xc9b, 0xc9f]
    =================================
    0xc13: vc13(0x0) = CONST 
    0xc15: vc15(0x5) = CONST 
    0xc17: vc17(0x0) = CONST 
    0xc1a: vc1a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc2f: vc2f = AND vc1a(0xffffffffffffffffffffffffffffffffffffffff), v371
    0xc30: vc30(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc45: vc45 = AND vc30(0xffffffffffffffffffffffffffffffffffffffff), vc2f
    0xc47: MSTORE vc17(0x0), vc45
    0xc48: vc48(0x20) = CONST 
    0xc4a: vc4a(0x20) = ADD vc48(0x20), vc17(0x0)
    0xc4d: MSTORE vc4a(0x20), vc15(0x5)
    0xc4e: vc4e(0x20) = CONST 
    0xc50: vc50(0x40) = ADD vc4e(0x20), vc4a(0x20)
    0xc51: vc51(0x0) = CONST 
    0xc53: vc53 = SHA3 vc51(0x0), vc50(0x40)
    0xc54: vc54(0x0) = CONST 
    0xc56: vc56 = CALLER 
    0xc57: vc57(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc6c: vc6c = AND vc57(0xffffffffffffffffffffffffffffffffffffffff), vc56
    0xc6d: vc6d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc82: vc82 = AND vc6d(0xffffffffffffffffffffffffffffffffffffffff), vc6c
    0xc84: MSTORE vc54(0x0), vc82
    0xc85: vc85(0x20) = CONST 
    0xc87: vc87(0x20) = ADD vc85(0x20), vc54(0x0)
    0xc8a: MSTORE vc87(0x20), vc53
    0xc8b: vc8b(0x20) = CONST 
    0xc8d: vc8d(0x40) = ADD vc8b(0x20), vc87(0x20)
    0xc8e: vc8e(0x0) = CONST 
    0xc90: vc90 = SHA3 vc8e(0x0), vc8d(0x40)
    0xc91: vc91 = SLOAD vc90
    0xc93: vc93 = GT v39b, vc91
    0xc94: vc94 = ISZERO vc93
    0xc95: vc95 = ISZERO vc94
    0xc96: vc96 = ISZERO vc95
    0xc97: vc97(0xc9f) = CONST 
    0xc9a: JUMPI vc97(0xc9f), vc96

    Begin block 0xc9b
    prev=[0xc12], succ=[]
    =================================
    0xc9b: vc9b(0x0) = CONST 
    0xc9e: REVERT vc9b(0x0), vc9b(0x0)

    Begin block 0xc9f
    prev=[0xc12], succ=[0xd34]
    =================================
    0xca1: vca1(0x5) = CONST 
    0xca3: vca3(0x0) = CONST 
    0xca6: vca6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcbb: vcbb = AND vca6(0xffffffffffffffffffffffffffffffffffffffff), v371
    0xcbc: vcbc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd1: vcd1 = AND vcbc(0xffffffffffffffffffffffffffffffffffffffff), vcbb
    0xcd3: MSTORE vca3(0x0), vcd1
    0xcd4: vcd4(0x20) = CONST 
    0xcd6: vcd6(0x20) = ADD vcd4(0x20), vca3(0x0)
    0xcd9: MSTORE vcd6(0x20), vca1(0x5)
    0xcda: vcda(0x20) = CONST 
    0xcdc: vcdc(0x40) = ADD vcda(0x20), vcd6(0x20)
    0xcdd: vcdd(0x0) = CONST 
    0xcdf: vcdf = SHA3 vcdd(0x0), vcdc(0x40)
    0xce0: vce0(0x0) = CONST 
    0xce2: vce2 = CALLER 
    0xce3: vce3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf8: vcf8 = AND vce3(0xffffffffffffffffffffffffffffffffffffffff), vce2
    0xcf9: vcf9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd0e: vd0e = AND vcf9(0xffffffffffffffffffffffffffffffffffffffff), vcf8
    0xd10: MSTORE vce0(0x0), vd0e
    0xd11: vd11(0x20) = CONST 
    0xd13: vd13(0x20) = ADD vd11(0x20), vce0(0x0)
    0xd16: MSTORE vd13(0x20), vcdf
    0xd17: vd17(0x20) = CONST 
    0xd19: vd19(0x40) = ADD vd17(0x20), vd13(0x20)
    0xd1a: vd1a(0x0) = CONST 
    0xd1c: vd1c = SHA3 vd1a(0x0), vd19(0x40)
    0xd1d: vd1d(0x0) = CONST 
    0xd21: vd21 = SLOAD vd1c
    0xd22: vd22 = SUB vd21, v39b
    0xd28: SSTORE vd1c, vd22
    0xd2a: vd2a(0xd34) = CONST 
    0xd30: vd30(0x766) = CONST 
    0xd33: CALLPRIVATE vd30(0x766), v39b, v391, v371, vd2a(0xd34)

    Begin block 0xd34
    prev=[0xc9f], succ=[0x3ab]
    =================================
    0xd35: vd35(0x1) = CONST 
    0xd3e: JUMP v34e(0x3ab)

    Begin block 0x3ab
    prev=[0xd34], succ=[]
    =================================
    0x3ac: v3ac(0x40) = CONST 
    0x3ae: v3ae = MLOAD v3ac(0x40)
    0x3b1: v3b1 = ISZERO vd35(0x1)
    0x3b2: v3b2 = ISZERO v3b1
    0x3b3: v3b3 = ISZERO v3b2
    0x3b4: v3b4 = ISZERO v3b3
    0x3b6: MSTORE v3ae, v3b4
    0x3b7: v3b7(0x20) = CONST 
    0x3b9: v3b9 = ADD v3b7(0x20), v3ae
    0x3bd: v3bd(0x40) = CONST 
    0x3bf: v3bf = MLOAD v3bd(0x40)
    0x3c2: v3c2 = SUB v3b9, v3bf
    0x3c4: RETURN v3bf, v3c2

}

function decimals()() public {
    Begin block 0x3c5
    prev=[], succ=[0x3cd, 0x3d1]
    =================================
    0x3c6: v3c6 = CALLVALUE 
    0x3c8: v3c8 = ISZERO v3c6
    0x3c9: v3c9(0x3d1) = CONST 
    0x3cc: JUMPI v3c9(0x3d1), v3c8

    Begin block 0x3cd
    prev=[0x3c5], succ=[]
    =================================
    0x3cd: v3cd(0x0) = CONST 
    0x3d0: REVERT v3cd(0x0), v3cd(0x0)

    Begin block 0x3d1
    prev=[0x3c5], succ=[0xd3f]
    =================================
    0x3d3: v3d3(0x3da) = CONST 
    0x3d6: v3d6(0xd3f) = CONST 
    0x3d9: JUMP v3d6(0xd3f)

    Begin block 0xd3f
    prev=[0x3d1], succ=[0x3da]
    =================================
    0xd40: vd40(0x2) = CONST 
    0xd42: vd42(0x0) = CONST 
    0xd45: vd45 = SLOAD vd40(0x2)
    0xd47: vd47(0x100) = CONST 
    0xd4a: vd4a(0x1) = EXP vd47(0x100), vd42(0x0)
    0xd4c: vd4c = DIV vd45, vd4a(0x1)
    0xd4d: vd4d(0xff) = CONST 
    0xd4f: vd4f = AND vd4d(0xff), vd4c
    0xd51: JUMP v3d3(0x3da)

    Begin block 0x3da
    prev=[0xd3f], succ=[]
    =================================
    0x3db: v3db(0x40) = CONST 
    0x3dd: v3dd = MLOAD v3db(0x40)
    0x3e0: v3e0(0xff) = CONST 
    0x3e2: v3e2 = AND v3e0(0xff), vd4f
    0x3e3: v3e3(0xff) = CONST 
    0x3e5: v3e5 = AND v3e3(0xff), v3e2
    0x3e7: MSTORE v3dd, v3e5
    0x3e8: v3e8(0x20) = CONST 
    0x3ea: v3ea = ADD v3e8(0x20), v3dd
    0x3ee: v3ee(0x40) = CONST 
    0x3f0: v3f0 = MLOAD v3ee(0x40)
    0x3f3: v3f3 = SUB v3ea, v3f0
    0x3f5: RETURN v3f0, v3f3

}

function withdraw()() public {
    Begin block 0x3f6
    prev=[], succ=[0x3fe, 0x402]
    =================================
    0x3f7: v3f7 = CALLVALUE 
    0x3f9: v3f9 = ISZERO v3f7
    0x3fa: v3fa(0x402) = CONST 
    0x3fd: JUMPI v3fa(0x402), v3f9

    Begin block 0x3fe
    prev=[0x3f6], succ=[]
    =================================
    0x3fe: v3fe(0x0) = CONST 
    0x401: REVERT v3fe(0x0), v3fe(0x0)

    Begin block 0x402
    prev=[0x3f6], succ=[0xd52]
    =================================
    0x404: v404(0x40b) = CONST 
    0x407: v407(0xd52) = CONST 
    0x40a: JUMP v407(0xd52)

    Begin block 0xd52
    prev=[0x402], succ=[0xdcd, 0xdd6]
    =================================
    0xd53: vd53(0x0) = CONST 
    0xd55: vd55 = ADDRESS 
    0xd56: vd56(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd6b: vd6b = AND vd56(0xffffffffffffffffffffffffffffffffffffffff), vd55
    0xd6c: vd6c = BALANCE vd6b
    0xd6f: vd6f(0x9) = CONST 
    0xd71: vd71(0x0) = CONST 
    0xd74: vd74 = SLOAD vd6f(0x9)
    0xd76: vd76(0x100) = CONST 
    0xd79: vd79(0x1) = EXP vd76(0x100), vd71(0x0)
    0xd7b: vd7b = DIV vd74, vd79(0x1)
    0xd7c: vd7c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd91: vd91 = AND vd7c(0xffffffffffffffffffffffffffffffffffffffff), vd7b
    0xd92: vd92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda7: vda7 = AND vd92(0xffffffffffffffffffffffffffffffffffffffff), vd91
    0xda8: vda8(0x8fc) = CONST 
    0xdae: vdae = ISZERO vd6c
    0xdaf: vdaf = MUL vdae, vda8(0x8fc)
    0xdb1: vdb1(0x40) = CONST 
    0xdb3: vdb3 = MLOAD vdb1(0x40)
    0xdb4: vdb4(0x0) = CONST 
    0xdb6: vdb6(0x40) = CONST 
    0xdb8: vdb8 = MLOAD vdb6(0x40)
    0xdbb: vdbb = SUB vdb3, vdb8
    0xdc0: vdc0 = CALL vdaf, vda7, vd6c, vdb8, vdbb, vdb8, vdb4(0x0)
    0xdc6: vdc6 = ISZERO vdc0
    0xdc8: vdc8 = ISZERO vdc6
    0xdc9: vdc9(0xdd6) = CONST 
    0xdcc: JUMPI vdc9(0xdd6), vdc8

    Begin block 0xdcd
    prev=[0xd52], succ=[]
    =================================
    0xdcd: vdcd = RETURNDATASIZE 
    0xdce: vdce(0x0) = CONST 
    0xdd1: RETURNDATACOPY vdce(0x0), vdce(0x0), vdcd
    0xdd2: vdd2 = RETURNDATASIZE 
    0xdd3: vdd3(0x0) = CONST 
    0xdd5: REVERT vdd3(0x0), vdd2

    Begin block 0xdd6
    prev=[0xd52], succ=[0x40b]
    =================================
    0xdd8: vdd8(0x9) = CONST 
    0xdda: vdda(0x0) = CONST 
    0xddd: vddd = SLOAD vdd8(0x9)
    0xddf: vddf(0x100) = CONST 
    0xde2: vde2(0x1) = EXP vddf(0x100), vdda(0x0)
    0xde4: vde4 = DIV vddd, vde2(0x1)
    0xde5: vde5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdfa: vdfa = AND vde5(0xffffffffffffffffffffffffffffffffffffffff), vde4
    0xdfb: vdfb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe10: ve10 = AND vdfb(0xffffffffffffffffffffffffffffffffffffffff), vdfa
    0xe11: ve11 = CALLER 
    0xe12: ve12(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe27: ve27 = AND ve12(0xffffffffffffffffffffffffffffffffffffffff), ve11
    0xe28: ve28(0x9b1bfa7fa9ee420a16e124f794c35ac9f90472acc99140eb2f6447c714cad8eb) = CONST 
    0xe4a: ve4a(0x40) = CONST 
    0xe4c: ve4c = MLOAD ve4a(0x40)
    0xe50: MSTORE ve4c, vd6c
    0xe51: ve51(0x20) = CONST 
    0xe53: ve53 = ADD ve51(0x20), ve4c
    0xe57: ve57(0x40) = CONST 
    0xe59: ve59 = MLOAD ve57(0x40)
    0xe5c: ve5c = SUB ve53, ve59
    0xe5e: LOG3 ve59, ve5c, ve28(0x9b1bfa7fa9ee420a16e124f794c35ac9f90472acc99140eb2f6447c714cad8eb), ve27, ve10
    0xe60: JUMP v404(0x40b)

    Begin block 0x40b
    prev=[0xdd6], succ=[]
    =================================
    0x40c: STOP 

}

function burn(uint256)() public {
    Begin block 0x40d
    prev=[], succ=[0x415, 0x419]
    =================================
    0x40e: v40e = CALLVALUE 
    0x410: v410 = ISZERO v40e
    0x411: v411(0x419) = CONST 
    0x414: JUMPI v411(0x419), v410

    Begin block 0x415
    prev=[0x40d], succ=[]
    =================================
    0x415: v415(0x0) = CONST 
    0x418: REVERT v415(0x0), v415(0x0)

    Begin block 0x419
    prev=[0x40d], succ=[0xe61]
    =================================
    0x41b: v41b(0x438) = CONST 
    0x41e: v41e(0x4) = CONST 
    0x421: v421 = CALLDATASIZE 
    0x422: v422 = SUB v421, v41e(0x4)
    0x424: v424 = ADD v41e(0x4), v422
    0x428: v428 = CALLDATALOAD v41e(0x4)
    0x42a: v42a(0x20) = CONST 
    0x42c: v42c(0x24) = ADD v42a(0x20), v41e(0x4)
    0x434: v434(0xe61) = CONST 
    0x437: JUMP v434(0xe61)

    Begin block 0xe61
    prev=[0x419], succ=[0xead, 0xeb1]
    =================================
    0xe62: ve62(0x0) = CONST 
    0xe65: ve65(0x4) = CONST 
    0xe67: ve67(0x0) = CONST 
    0xe69: ve69 = CALLER 
    0xe6a: ve6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe7f: ve7f = AND ve6a(0xffffffffffffffffffffffffffffffffffffffff), ve69
    0xe80: ve80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe95: ve95 = AND ve80(0xffffffffffffffffffffffffffffffffffffffff), ve7f
    0xe97: MSTORE ve67(0x0), ve95
    0xe98: ve98(0x20) = CONST 
    0xe9a: ve9a(0x20) = ADD ve98(0x20), ve67(0x0)
    0xe9d: MSTORE ve9a(0x20), ve65(0x4)
    0xe9e: ve9e(0x20) = CONST 
    0xea0: vea0(0x40) = ADD ve9e(0x20), ve9a(0x20)
    0xea1: vea1(0x0) = CONST 
    0xea3: vea3 = SHA3 vea1(0x0), vea0(0x40)
    0xea4: vea4 = SLOAD vea3
    0xea5: vea5 = LT vea4, v428
    0xea6: vea6 = ISZERO vea5
    0xea7: vea7 = ISZERO vea6
    0xea8: vea8 = ISZERO vea7
    0xea9: vea9(0xeb1) = CONST 
    0xeac: JUMPI vea9(0xeb1), vea8

    Begin block 0xead
    prev=[0xe61], succ=[]
    =================================
    0xead: vead(0x0) = CONST 
    0xeb0: REVERT vead(0x0), vead(0x0)

    Begin block 0xeb1
    prev=[0xe61], succ=[0x438]
    =================================
    0xeb3: veb3(0x4) = CONST 
    0xeb5: veb5(0x0) = CONST 
    0xeb7: veb7 = CALLER 
    0xeb8: veb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xecd: vecd = AND veb8(0xffffffffffffffffffffffffffffffffffffffff), veb7
    0xece: vece(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xee3: vee3 = AND vece(0xffffffffffffffffffffffffffffffffffffffff), vecd
    0xee5: MSTORE veb5(0x0), vee3
    0xee6: vee6(0x20) = CONST 
    0xee8: vee8(0x20) = ADD vee6(0x20), veb5(0x0)
    0xeeb: MSTORE vee8(0x20), veb3(0x4)
    0xeec: veec(0x20) = CONST 
    0xeee: veee(0x40) = ADD veec(0x20), vee8(0x20)
    0xeef: veef(0x0) = CONST 
    0xef1: vef1 = SHA3 veef(0x0), veee(0x40)
    0xef2: vef2(0x0) = CONST 
    0xef6: vef6 = SLOAD vef1
    0xef7: vef7 = SUB vef6, v428
    0xefd: SSTORE vef1, vef7
    0xf00: vf00(0x3) = CONST 
    0xf02: vf02(0x0) = CONST 
    0xf06: vf06 = SLOAD vf00(0x3)
    0xf07: vf07 = SUB vf06, v428
    0xf0d: SSTORE vf00(0x3), vf07
    0xf0f: vf0f = CALLER 
    0xf10: vf10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf25: vf25 = AND vf10(0xffffffffffffffffffffffffffffffffffffffff), vf0f
    0xf26: vf26(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xf48: vf48(0x40) = CONST 
    0xf4a: vf4a = MLOAD vf48(0x40)
    0xf4e: MSTORE vf4a, v428
    0xf4f: vf4f(0x20) = CONST 
    0xf51: vf51 = ADD vf4f(0x20), vf4a
    0xf55: vf55(0x40) = CONST 
    0xf57: vf57 = MLOAD vf55(0x40)
    0xf5a: vf5a = SUB vf51, vf57
    0xf5c: LOG2 vf57, vf5a, vf26(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), vf25
    0xf5d: vf5d(0x1) = CONST 
    0xf64: JUMP v41b(0x438)

    Begin block 0x438
    prev=[0xeb1], succ=[]
    =================================
    0x439: v439(0x40) = CONST 
    0x43b: v43b = MLOAD v439(0x40)
    0x43e: v43e = ISZERO vf5d(0x1)
    0x43f: v43f = ISZERO v43e
    0x440: v440 = ISZERO v43f
    0x441: v441 = ISZERO v440
    0x443: MSTORE v43b, v441
    0x444: v444(0x20) = CONST 
    0x446: v446 = ADD v444(0x20), v43b
    0x44a: v44a(0x40) = CONST 
    0x44c: v44c = MLOAD v44a(0x40)
    0x44f: v44f = SUB v446, v44c
    0x451: RETURN v44c, v44f

}

function balanceOf(address)() public {
    Begin block 0x452
    prev=[], succ=[0x45a, 0x45e]
    =================================
    0x453: v453 = CALLVALUE 
    0x455: v455 = ISZERO v453
    0x456: v456(0x45e) = CONST 
    0x459: JUMPI v456(0x45e), v455

    Begin block 0x45a
    prev=[0x452], succ=[]
    =================================
    0x45a: v45a(0x0) = CONST 
    0x45d: REVERT v45a(0x0), v45a(0x0)

    Begin block 0x45e
    prev=[0x452], succ=[0xf65]
    =================================
    0x460: v460(0x493) = CONST 
    0x463: v463(0x4) = CONST 
    0x466: v466 = CALLDATASIZE 
    0x467: v467 = SUB v466, v463(0x4)
    0x469: v469 = ADD v463(0x4), v467
    0x46d: v46d = CALLDATALOAD v463(0x4)
    0x46e: v46e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x483: v483 = AND v46e(0xffffffffffffffffffffffffffffffffffffffff), v46d
    0x485: v485(0x20) = CONST 
    0x487: v487(0x24) = ADD v485(0x20), v463(0x4)
    0x48f: v48f(0xf65) = CONST 
    0x492: JUMP v48f(0xf65)

    Begin block 0xf65
    prev=[0x45e], succ=[0x493]
    =================================
    0xf66: vf66(0x4) = CONST 
    0xf68: vf68(0x20) = CONST 
    0xf6a: MSTORE vf68(0x20), vf66(0x4)
    0xf6c: vf6c(0x0) = CONST 
    0xf6e: MSTORE vf6c(0x0), v483
    0xf6f: vf6f(0x40) = CONST 
    0xf71: vf71(0x0) = CONST 
    0xf73: vf73 = SHA3 vf71(0x0), vf6f(0x40)
    0xf74: vf74(0x0) = CONST 
    0xf7a: vf7a = SLOAD vf73
    0xf7c: JUMP v460(0x493)

    Begin block 0x493
    prev=[0xf65], succ=[]
    =================================
    0x494: v494(0x40) = CONST 
    0x496: v496 = MLOAD v494(0x40)
    0x49a: MSTORE v496, vf7a
    0x49b: v49b(0x20) = CONST 
    0x49d: v49d = ADD v49b(0x20), v496
    0x4a1: v4a1(0x40) = CONST 
    0x4a3: v4a3 = MLOAD v4a1(0x40)
    0x4a6: v4a6 = SUB v49d, v4a3
    0x4a8: RETURN v4a3, v4a6

}

function burnFrom(address,uint256)() public {
    Begin block 0x4a9
    prev=[], succ=[0x4b1, 0x4b5]
    =================================
    0x4aa: v4aa = CALLVALUE 
    0x4ac: v4ac = ISZERO v4aa
    0x4ad: v4ad(0x4b5) = CONST 
    0x4b0: JUMPI v4ad(0x4b5), v4ac

    Begin block 0x4b1
    prev=[0x4a9], succ=[]
    =================================
    0x4b1: v4b1(0x0) = CONST 
    0x4b4: REVERT v4b1(0x0), v4b1(0x0)

    Begin block 0x4b5
    prev=[0x4a9], succ=[0xf7d]
    =================================
    0x4b7: v4b7(0x4f4) = CONST 
    0x4ba: v4ba(0x4) = CONST 
    0x4bd: v4bd = CALLDATASIZE 
    0x4be: v4be = SUB v4bd, v4ba(0x4)
    0x4c0: v4c0 = ADD v4ba(0x4), v4be
    0x4c4: v4c4 = CALLDATALOAD v4ba(0x4)
    0x4c5: v4c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4da: v4da = AND v4c5(0xffffffffffffffffffffffffffffffffffffffff), v4c4
    0x4dc: v4dc(0x20) = CONST 
    0x4de: v4de(0x24) = ADD v4dc(0x20), v4ba(0x4)
    0x4e4: v4e4 = CALLDATALOAD v4de(0x24)
    0x4e6: v4e6(0x20) = CONST 
    0x4e8: v4e8(0x44) = ADD v4e6(0x20), v4de(0x24)
    0x4f0: v4f0(0xf7d) = CONST 
    0x4f3: JUMP v4f0(0xf7d)

    Begin block 0xf7d
    prev=[0x4b5], succ=[0xfc9, 0xfcd]
    =================================
    0xf7e: vf7e(0x0) = CONST 
    0xf81: vf81(0x4) = CONST 
    0xf83: vf83(0x0) = CONST 
    0xf86: vf86(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf9b: vf9b = AND vf86(0xffffffffffffffffffffffffffffffffffffffff), v4da
    0xf9c: vf9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfb1: vfb1 = AND vf9c(0xffffffffffffffffffffffffffffffffffffffff), vf9b
    0xfb3: MSTORE vf83(0x0), vfb1
    0xfb4: vfb4(0x20) = CONST 
    0xfb6: vfb6(0x20) = ADD vfb4(0x20), vf83(0x0)
    0xfb9: MSTORE vfb6(0x20), vf81(0x4)
    0xfba: vfba(0x20) = CONST 
    0xfbc: vfbc(0x40) = ADD vfba(0x20), vfb6(0x20)
    0xfbd: vfbd(0x0) = CONST 
    0xfbf: vfbf = SHA3 vfbd(0x0), vfbc(0x40)
    0xfc0: vfc0 = SLOAD vfbf
    0xfc1: vfc1 = LT vfc0, v4e4
    0xfc2: vfc2 = ISZERO vfc1
    0xfc3: vfc3 = ISZERO vfc2
    0xfc4: vfc4 = ISZERO vfc3
    0xfc5: vfc5(0xfcd) = CONST 
    0xfc8: JUMPI vfc5(0xfcd), vfc4

    Begin block 0xfc9
    prev=[0xf7d], succ=[]
    =================================
    0xfc9: vfc9(0x0) = CONST 
    0xfcc: REVERT vfc9(0x0), vfc9(0x0)

    Begin block 0xfcd
    prev=[0xf7d], succ=[0x1054, 0x1058]
    =================================
    0xfce: vfce(0x5) = CONST 
    0xfd0: vfd0(0x0) = CONST 
    0xfd3: vfd3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe8: vfe8 = AND vfd3(0xffffffffffffffffffffffffffffffffffffffff), v4da
    0xfe9: vfe9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xffe: vffe = AND vfe9(0xffffffffffffffffffffffffffffffffffffffff), vfe8
    0x1000: MSTORE vfd0(0x0), vffe
    0x1001: v1001(0x20) = CONST 
    0x1003: v1003(0x20) = ADD v1001(0x20), vfd0(0x0)
    0x1006: MSTORE v1003(0x20), vfce(0x5)
    0x1007: v1007(0x20) = CONST 
    0x1009: v1009(0x40) = ADD v1007(0x20), v1003(0x20)
    0x100a: v100a(0x0) = CONST 
    0x100c: v100c = SHA3 v100a(0x0), v1009(0x40)
    0x100d: v100d(0x0) = CONST 
    0x100f: v100f = CALLER 
    0x1010: v1010(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1025: v1025 = AND v1010(0xffffffffffffffffffffffffffffffffffffffff), v100f
    0x1026: v1026(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x103b: v103b = AND v1026(0xffffffffffffffffffffffffffffffffffffffff), v1025
    0x103d: MSTORE v100d(0x0), v103b
    0x103e: v103e(0x20) = CONST 
    0x1040: v1040(0x20) = ADD v103e(0x20), v100d(0x0)
    0x1043: MSTORE v1040(0x20), v100c
    0x1044: v1044(0x20) = CONST 
    0x1046: v1046(0x40) = ADD v1044(0x20), v1040(0x20)
    0x1047: v1047(0x0) = CONST 
    0x1049: v1049 = SHA3 v1047(0x0), v1046(0x40)
    0x104a: v104a = SLOAD v1049
    0x104c: v104c = GT v4e4, v104a
    0x104d: v104d = ISZERO v104c
    0x104e: v104e = ISZERO v104d
    0x104f: v104f = ISZERO v104e
    0x1050: v1050(0x1058) = CONST 
    0x1053: JUMPI v1050(0x1058), v104f

    Begin block 0x1054
    prev=[0xfcd], succ=[]
    =================================
    0x1054: v1054(0x0) = CONST 
    0x1057: REVERT v1054(0x0), v1054(0x0)

    Begin block 0x1058
    prev=[0xfcd], succ=[0x4f4]
    =================================
    0x105a: v105a(0x4) = CONST 
    0x105c: v105c(0x0) = CONST 
    0x105f: v105f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1074: v1074 = AND v105f(0xffffffffffffffffffffffffffffffffffffffff), v4da
    0x1075: v1075(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x108a: v108a = AND v1075(0xffffffffffffffffffffffffffffffffffffffff), v1074
    0x108c: MSTORE v105c(0x0), v108a
    0x108d: v108d(0x20) = CONST 
    0x108f: v108f(0x20) = ADD v108d(0x20), v105c(0x0)
    0x1092: MSTORE v108f(0x20), v105a(0x4)
    0x1093: v1093(0x20) = CONST 
    0x1095: v1095(0x40) = ADD v1093(0x20), v108f(0x20)
    0x1096: v1096(0x0) = CONST 
    0x1098: v1098 = SHA3 v1096(0x0), v1095(0x40)
    0x1099: v1099(0x0) = CONST 
    0x109d: v109d = SLOAD v1098
    0x109e: v109e = SUB v109d, v4e4
    0x10a4: SSTORE v1098, v109e
    0x10a7: v10a7(0x5) = CONST 
    0x10a9: v10a9(0x0) = CONST 
    0x10ac: v10ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10c1: v10c1 = AND v10ac(0xffffffffffffffffffffffffffffffffffffffff), v4da
    0x10c2: v10c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d7: v10d7 = AND v10c2(0xffffffffffffffffffffffffffffffffffffffff), v10c1
    0x10d9: MSTORE v10a9(0x0), v10d7
    0x10da: v10da(0x20) = CONST 
    0x10dc: v10dc(0x20) = ADD v10da(0x20), v10a9(0x0)
    0x10df: MSTORE v10dc(0x20), v10a7(0x5)
    0x10e0: v10e0(0x20) = CONST 
    0x10e2: v10e2(0x40) = ADD v10e0(0x20), v10dc(0x20)
    0x10e3: v10e3(0x0) = CONST 
    0x10e5: v10e5 = SHA3 v10e3(0x0), v10e2(0x40)
    0x10e6: v10e6(0x0) = CONST 
    0x10e8: v10e8 = CALLER 
    0x10e9: v10e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10fe: v10fe = AND v10e9(0xffffffffffffffffffffffffffffffffffffffff), v10e8
    0x10ff: v10ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1114: v1114 = AND v10ff(0xffffffffffffffffffffffffffffffffffffffff), v10fe
    0x1116: MSTORE v10e6(0x0), v1114
    0x1117: v1117(0x20) = CONST 
    0x1119: v1119(0x20) = ADD v1117(0x20), v10e6(0x0)
    0x111c: MSTORE v1119(0x20), v10e5
    0x111d: v111d(0x20) = CONST 
    0x111f: v111f(0x40) = ADD v111d(0x20), v1119(0x20)
    0x1120: v1120(0x0) = CONST 
    0x1122: v1122 = SHA3 v1120(0x0), v111f(0x40)
    0x1123: v1123(0x0) = CONST 
    0x1127: v1127 = SLOAD v1122
    0x1128: v1128 = SUB v1127, v4e4
    0x112e: SSTORE v1122, v1128
    0x1131: v1131(0x3) = CONST 
    0x1133: v1133(0x0) = CONST 
    0x1137: v1137 = SLOAD v1131(0x3)
    0x1138: v1138 = SUB v1137, v4e4
    0x113e: SSTORE v1131(0x3), v1138
    0x1141: v1141(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1156: v1156 = AND v1141(0xffffffffffffffffffffffffffffffffffffffff), v4da
    0x1157: v1157(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x1179: v1179(0x40) = CONST 
    0x117b: v117b = MLOAD v1179(0x40)
    0x117f: MSTORE v117b, v4e4
    0x1180: v1180(0x20) = CONST 
    0x1182: v1182 = ADD v1180(0x20), v117b
    0x1186: v1186(0x40) = CONST 
    0x1188: v1188 = MLOAD v1186(0x40)
    0x118b: v118b = SUB v1182, v1188
    0x118d: LOG2 v1188, v118b, v1157(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v1156
    0x118e: v118e(0x1) = CONST 
    0x1196: JUMP v4b7(0x4f4)

    Begin block 0x4f4
    prev=[0x1058], succ=[]
    =================================
    0x4f5: v4f5(0x40) = CONST 
    0x4f7: v4f7 = MLOAD v4f5(0x40)
    0x4fa: v4fa = ISZERO v118e(0x1)
    0x4fb: v4fb = ISZERO v4fa
    0x4fc: v4fc = ISZERO v4fb
    0x4fd: v4fd = ISZERO v4fc
    0x4ff: MSTORE v4f7, v4fd
    0x500: v500(0x20) = CONST 
    0x502: v502 = ADD v500(0x20), v4f7
    0x506: v506(0x40) = CONST 
    0x508: v508 = MLOAD v506(0x40)
    0x50b: v50b = SUB v502, v508
    0x50d: RETURN v508, v50b

}

function symbol()() public {
    Begin block 0x50e
    prev=[], succ=[0x516, 0x51a]
    =================================
    0x50f: v50f = CALLVALUE 
    0x511: v511 = ISZERO v50f
    0x512: v512(0x51a) = CONST 
    0x515: JUMPI v512(0x51a), v511

    Begin block 0x516
    prev=[0x50e], succ=[]
    =================================
    0x516: v516(0x0) = CONST 
    0x519: REVERT v516(0x0), v516(0x0)

    Begin block 0x51a
    prev=[0x50e], succ=[0x523]
    =================================
    0x51c: v51c(0x523) = CONST 
    0x51f: v51f(0x1197) = CONST 
    0x522: v522_0, v522_1 = CALLPRIVATE v51f(0x1197), v51c(0x523)

    Begin block 0x523
    prev=[0x51a], succ=[0x548]
    =================================
    0x524: v524(0x40) = CONST 
    0x526: v526 = MLOAD v524(0x40)
    0x529: v529(0x20) = CONST 
    0x52b: v52b = ADD v529(0x20), v526
    0x52e: v52e = SUB v52b, v526
    0x530: MSTORE v526, v52e
    0x534: v534 = MLOAD v522_0
    0x536: MSTORE v52b, v534
    0x537: v537(0x20) = CONST 
    0x539: v539 = ADD v537(0x20), v52b
    0x53d: v53d = MLOAD v522_0
    0x53f: v53f(0x20) = CONST 
    0x541: v541 = ADD v53f(0x20), v522_0
    0x546: v546(0x0) = CONST 
    0x43e2: v43e2(0x548) = CONST 
    0x4402: JUMP v43e2(0x548)

    Begin block 0x548
    prev=[0x523, 0x551], succ=[0x551, 0x563]
    =================================
    0x548_0x0: v548_0 = PHI v546(0x0), v55c
    0x54b: v54b = LT v548_0, v53d
    0x54c: v54c = ISZERO v54b
    0x54d: v54d(0x563) = CONST 
    0x550: JUMPI v54d(0x563), v54c

    Begin block 0x551
    prev=[0x548], succ=[0x548]
    =================================
    0x551_0x0: v551_0 = PHI v546(0x0), v55c
    0x553: v553 = ADD v541, v551_0
    0x554: v554 = MLOAD v553
    0x557: v557 = ADD v539, v551_0
    0x558: MSTORE v557, v554
    0x559: v559(0x20) = CONST 
    0x55c: v55c = ADD v551_0, v559(0x20)
    0x55f: v55f(0x548) = CONST 
    0x562: JUMP v55f(0x548)

    Begin block 0x563
    prev=[0x548], succ=[0x577, 0x590]
    =================================
    0x56c: v56c = ADD v53d, v539
    0x56e: v56e(0x1f) = CONST 
    0x570: v570 = AND v56e(0x1f), v53d
    0x572: v572 = ISZERO v570
    0x573: v573(0x590) = CONST 
    0x576: JUMPI v573(0x590), v572

    Begin block 0x577
    prev=[0x563], succ=[0x590]
    =================================
    0x579: v579 = SUB v56c, v570
    0x57b: v57b = MLOAD v579
    0x57c: v57c(0x1) = CONST 
    0x57f: v57f(0x20) = CONST 
    0x581: v581 = SUB v57f(0x20), v570
    0x582: v582(0x100) = CONST 
    0x585: v585 = EXP v582(0x100), v581
    0x586: v586 = SUB v585, v57c(0x1)
    0x587: v587 = NOT v586
    0x588: v588 = AND v587, v57b
    0x58a: MSTORE v579, v588
    0x58b: v58b(0x20) = CONST 
    0x58d: v58d = ADD v58b(0x20), v579
    0x4de2: v4de2(0x590) = CONST 
    0x4e02: JUMP v4de2(0x590)

    Begin block 0x590
    prev=[0x563, 0x577], succ=[]
    =================================
    0x590_0x1: v590_1 = PHI v56c, v58d
    0x596: v596(0x40) = CONST 
    0x598: v598 = MLOAD v596(0x40)
    0x59b: v59b = SUB v590_1, v598
    0x59d: RETURN v598, v59b

}

function icoHolder()() public {
    Begin block 0x59e
    prev=[], succ=[0x5a6, 0x5aa]
    =================================
    0x59f: v59f = CALLVALUE 
    0x5a1: v5a1 = ISZERO v59f
    0x5a2: v5a2(0x5aa) = CONST 
    0x5a5: JUMPI v5a2(0x5aa), v5a1

    Begin block 0x5a6
    prev=[0x59e], succ=[]
    =================================
    0x5a6: v5a6(0x0) = CONST 
    0x5a9: REVERT v5a6(0x0), v5a6(0x0)

    Begin block 0x5aa
    prev=[0x59e], succ=[0x1235]
    =================================
    0x5ac: v5ac(0x5b3) = CONST 
    0x5af: v5af(0x1235) = CONST 
    0x5b2: JUMP v5af(0x1235)

    Begin block 0x1235
    prev=[0x5aa], succ=[0x5b3]
    =================================
    0x1236: v1236(0x9) = CONST 
    0x1238: v1238(0x0) = CONST 
    0x123b: v123b = SLOAD v1236(0x9)
    0x123d: v123d(0x100) = CONST 
    0x1240: v1240(0x1) = EXP v123d(0x100), v1238(0x0)
    0x1242: v1242 = DIV v123b, v1240(0x1)
    0x1243: v1243(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1258: v1258 = AND v1243(0xffffffffffffffffffffffffffffffffffffffff), v1242
    0x125a: JUMP v5ac(0x5b3)

    Begin block 0x5b3
    prev=[0x1235], succ=[]
    =================================
    0x5b4: v5b4(0x40) = CONST 
    0x5b6: v5b6 = MLOAD v5b4(0x40)
    0x5b9: v5b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ce: v5ce = AND v5b9(0xffffffffffffffffffffffffffffffffffffffff), v1258
    0x5cf: v5cf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5e4: v5e4 = AND v5cf(0xffffffffffffffffffffffffffffffffffffffff), v5ce
    0x5e6: MSTORE v5b6, v5e4
    0x5e7: v5e7(0x20) = CONST 
    0x5e9: v5e9 = ADD v5e7(0x20), v5b6
    0x5ed: v5ed(0x40) = CONST 
    0x5ef: v5ef = MLOAD v5ed(0x40)
    0x5f2: v5f2 = SUB v5e9, v5ef
    0x5f4: RETURN v5ef, v5f2

}

function transfer(address,uint256)() public {
    Begin block 0x5f5
    prev=[], succ=[0x5fd, 0x601]
    =================================
    0x5f6: v5f6 = CALLVALUE 
    0x5f8: v5f8 = ISZERO v5f6
    0x5f9: v5f9(0x601) = CONST 
    0x5fc: JUMPI v5f9(0x601), v5f8

    Begin block 0x5fd
    prev=[0x5f5], succ=[]
    =================================
    0x5fd: v5fd(0x0) = CONST 
    0x600: REVERT v5fd(0x0), v5fd(0x0)

    Begin block 0x601
    prev=[0x5f5], succ=[0x640]
    =================================
    0x603: v603(0x640) = CONST 
    0x606: v606(0x4) = CONST 
    0x609: v609 = CALLDATASIZE 
    0x60a: v60a = SUB v609, v606(0x4)
    0x60c: v60c = ADD v606(0x4), v60a
    0x610: v610 = CALLDATALOAD v606(0x4)
    0x611: v611(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x626: v626 = AND v611(0xffffffffffffffffffffffffffffffffffffffff), v610
    0x628: v628(0x20) = CONST 
    0x62a: v62a(0x24) = ADD v628(0x20), v606(0x4)
    0x630: v630 = CALLDATALOAD v62a(0x24)
    0x632: v632(0x20) = CONST 
    0x634: v634(0x44) = ADD v632(0x20), v62a(0x24)
    0x63c: v63c(0x125b) = CONST 
    0x63f: CALLPRIVATE v63c(0x125b), v630, v626, v603(0x640)

    Begin block 0x640
    prev=[0x601], succ=[]
    =================================
    0x641: STOP 

}

function icoRatio()() public {
    Begin block 0x642
    prev=[], succ=[0x64a, 0x64e]
    =================================
    0x643: v643 = CALLVALUE 
    0x645: v645 = ISZERO v643
    0x646: v646(0x64e) = CONST 
    0x649: JUMPI v646(0x64e), v645

    Begin block 0x64a
    prev=[0x642], succ=[]
    =================================
    0x64a: v64a(0x0) = CONST 
    0x64d: REVERT v64a(0x0), v64a(0x0)

    Begin block 0x64e
    prev=[0x642], succ=[0x126a]
    =================================
    0x650: v650(0x657) = CONST 
    0x653: v653(0x126a) = CONST 
    0x656: JUMP v653(0x126a)

    Begin block 0x126a
    prev=[0x64e], succ=[0x657]
    =================================
    0x126b: v126b(0x6) = CONST 
    0x126d: v126d = SLOAD v126b(0x6)
    0x126f: JUMP v650(0x657)

    Begin block 0x657
    prev=[0x126a], succ=[]
    =================================
    0x658: v658(0x40) = CONST 
    0x65a: v65a = MLOAD v658(0x40)
    0x65e: MSTORE v65a, v126d
    0x65f: v65f(0x20) = CONST 
    0x661: v661 = ADD v65f(0x20), v65a
    0x665: v665(0x40) = CONST 
    0x667: v667 = MLOAD v665(0x40)
    0x66a: v66a = SUB v661, v667
    0x66c: RETURN v667, v66a

}

function icoEndtime()() public {
    Begin block 0x66d
    prev=[], succ=[0x675, 0x679]
    =================================
    0x66e: v66e = CALLVALUE 
    0x670: v670 = ISZERO v66e
    0x671: v671(0x679) = CONST 
    0x674: JUMPI v671(0x679), v670

    Begin block 0x675
    prev=[0x66d], succ=[]
    =================================
    0x675: v675(0x0) = CONST 
    0x678: REVERT v675(0x0), v675(0x0)

    Begin block 0x679
    prev=[0x66d], succ=[0x1270]
    =================================
    0x67b: v67b(0x682) = CONST 
    0x67e: v67e(0x1270) = CONST 
    0x681: JUMP v67e(0x1270)

    Begin block 0x1270
    prev=[0x679], succ=[0x682]
    =================================
    0x1271: v1271(0x7) = CONST 
    0x1273: v1273 = SLOAD v1271(0x7)
    0x1275: JUMP v67b(0x682)

    Begin block 0x682
    prev=[0x1270], succ=[]
    =================================
    0x683: v683(0x40) = CONST 
    0x685: v685 = MLOAD v683(0x40)
    0x689: MSTORE v685, v1273
    0x68a: v68a(0x20) = CONST 
    0x68c: v68c = ADD v68a(0x20), v685
    0x690: v690(0x40) = CONST 
    0x692: v692 = MLOAD v690(0x40)
    0x695: v695 = SUB v68c, v692
    0x697: RETURN v692, v695

}

function allowance(address,address)() public {
    Begin block 0x698
    prev=[], succ=[0x6a0, 0x6a4]
    =================================
    0x699: v699 = CALLVALUE 
    0x69b: v69b = ISZERO v699
    0x69c: v69c(0x6a4) = CONST 
    0x69f: JUMPI v69c(0x6a4), v69b

    Begin block 0x6a0
    prev=[0x698], succ=[]
    =================================
    0x6a0: v6a0(0x0) = CONST 
    0x6a3: REVERT v6a0(0x0), v6a0(0x0)

    Begin block 0x6a4
    prev=[0x698], succ=[0x1276]
    =================================
    0x6a6: v6a6(0x6f9) = CONST 
    0x6a9: v6a9(0x4) = CONST 
    0x6ac: v6ac = CALLDATASIZE 
    0x6ad: v6ad = SUB v6ac, v6a9(0x4)
    0x6af: v6af = ADD v6a9(0x4), v6ad
    0x6b3: v6b3 = CALLDATALOAD v6a9(0x4)
    0x6b4: v6b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6c9: v6c9 = AND v6b4(0xffffffffffffffffffffffffffffffffffffffff), v6b3
    0x6cb: v6cb(0x20) = CONST 
    0x6cd: v6cd(0x24) = ADD v6cb(0x20), v6a9(0x4)
    0x6d3: v6d3 = CALLDATALOAD v6cd(0x24)
    0x6d4: v6d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6e9: v6e9 = AND v6d4(0xffffffffffffffffffffffffffffffffffffffff), v6d3
    0x6eb: v6eb(0x20) = CONST 
    0x6ed: v6ed(0x44) = ADD v6eb(0x20), v6cd(0x24)
    0x6f5: v6f5(0x1276) = CONST 
    0x6f8: JUMP v6f5(0x1276)

    Begin block 0x1276
    prev=[0x6a4], succ=[0x6f9]
    =================================
    0x1277: v1277(0x5) = CONST 
    0x1279: v1279(0x20) = CONST 
    0x127b: MSTORE v1279(0x20), v1277(0x5)
    0x127d: v127d(0x0) = CONST 
    0x127f: MSTORE v127d(0x0), v6c9
    0x1280: v1280(0x40) = CONST 
    0x1282: v1282(0x0) = CONST 
    0x1284: v1284 = SHA3 v1282(0x0), v1280(0x40)
    0x1285: v1285(0x20) = CONST 
    0x1287: MSTORE v1285(0x20), v1284
    0x1289: v1289(0x0) = CONST 
    0x128b: MSTORE v1289(0x0), v6e9
    0x128c: v128c(0x40) = CONST 
    0x128e: v128e(0x0) = CONST 
    0x1290: v1290 = SHA3 v128e(0x0), v128c(0x40)
    0x1291: v1291(0x0) = CONST 
    0x1298: v1298 = SLOAD v1290
    0x129a: JUMP v6a6(0x6f9)

    Begin block 0x6f9
    prev=[0x1276], succ=[]
    =================================
    0x6fa: v6fa(0x40) = CONST 
    0x6fc: v6fc = MLOAD v6fa(0x40)
    0x700: MSTORE v6fc, v1298
    0x701: v701(0x20) = CONST 
    0x703: v703 = ADD v701(0x20), v6fc
    0x707: v707(0x40) = CONST 
    0x709: v709 = MLOAD v707(0x40)
    0x70c: v70c = SUB v703, v709
    0x70e: RETURN v709, v70c

}

function icoSender()() public {
    Begin block 0x70f
    prev=[], succ=[0x717, 0x71b]
    =================================
    0x710: v710 = CALLVALUE 
    0x712: v712 = ISZERO v710
    0x713: v713(0x71b) = CONST 
    0x716: JUMPI v713(0x71b), v712

    Begin block 0x717
    prev=[0x70f], succ=[]
    =================================
    0x717: v717(0x0) = CONST 
    0x71a: REVERT v717(0x0), v717(0x0)

    Begin block 0x71b
    prev=[0x70f], succ=[0x129b]
    =================================
    0x71d: v71d(0x724) = CONST 
    0x720: v720(0x129b) = CONST 
    0x723: JUMP v720(0x129b)

    Begin block 0x129b
    prev=[0x71b], succ=[0x724]
    =================================
    0x129c: v129c(0x8) = CONST 
    0x129e: v129e(0x0) = CONST 
    0x12a1: v12a1 = SLOAD v129c(0x8)
    0x12a3: v12a3(0x100) = CONST 
    0x12a6: v12a6(0x1) = EXP v12a3(0x100), v129e(0x0)
    0x12a8: v12a8 = DIV v12a1, v12a6(0x1)
    0x12a9: v12a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12be: v12be = AND v12a9(0xffffffffffffffffffffffffffffffffffffffff), v12a8
    0x12c0: JUMP v71d(0x724)

    Begin block 0x724
    prev=[0x129b], succ=[]
    =================================
    0x725: v725(0x40) = CONST 
    0x727: v727 = MLOAD v725(0x40)
    0x72a: v72a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x73f: v73f = AND v72a(0xffffffffffffffffffffffffffffffffffffffff), v12be
    0x740: v740(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x755: v755 = AND v740(0xffffffffffffffffffffffffffffffffffffffff), v73f
    0x757: MSTORE v727, v755
    0x758: v758(0x20) = CONST 
    0x75a: v75a = ADD v758(0x20), v727
    0x75e: v75e(0x40) = CONST 
    0x760: v760 = MLOAD v75e(0x40)
    0x763: v763 = SUB v75a, v760
    0x765: RETURN v760, v763

}

function 0x766(v766arg0, v766arg1, v766arg2, v766arg3) private {
    Begin block 0x766
    prev=[], succ=[0x789, 0x78d]
    =================================
    0x767: v767(0x0) = CONST 
    0x76b: v76b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x780: v780 = AND v76b(0xffffffffffffffffffffffffffffffffffffffff), v766arg1
    0x781: v781 = EQ v780, v767(0x0)
    0x782: v782 = ISZERO v781
    0x783: v783 = ISZERO v782
    0x784: v784 = ISZERO v783
    0x785: v785(0x78d) = CONST 
    0x788: JUMPI v785(0x78d), v784

    Begin block 0x789
    prev=[0x766], succ=[]
    =================================
    0x789: v789(0x0) = CONST 
    0x78c: REVERT v789(0x0), v789(0x0)

    Begin block 0x78d
    prev=[0x766], succ=[0x7d7, 0x7db]
    =================================
    0x78f: v78f(0x4) = CONST 
    0x791: v791(0x0) = CONST 
    0x794: v794(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7a9: v7a9 = AND v794(0xffffffffffffffffffffffffffffffffffffffff), v766arg2
    0x7aa: v7aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7bf: v7bf = AND v7aa(0xffffffffffffffffffffffffffffffffffffffff), v7a9
    0x7c1: MSTORE v791(0x0), v7bf
    0x7c2: v7c2(0x20) = CONST 
    0x7c4: v7c4(0x20) = ADD v7c2(0x20), v791(0x0)
    0x7c7: MSTORE v7c4(0x20), v78f(0x4)
    0x7c8: v7c8(0x20) = CONST 
    0x7ca: v7ca(0x40) = ADD v7c8(0x20), v7c4(0x20)
    0x7cb: v7cb(0x0) = CONST 
    0x7cd: v7cd = SHA3 v7cb(0x0), v7ca(0x40)
    0x7ce: v7ce = SLOAD v7cd
    0x7cf: v7cf = LT v7ce, v766arg0
    0x7d0: v7d0 = ISZERO v7cf
    0x7d1: v7d1 = ISZERO v7d0
    0x7d2: v7d2 = ISZERO v7d1
    0x7d3: v7d3(0x7db) = CONST 
    0x7d6: JUMPI v7d3(0x7db), v7d2

    Begin block 0x7d7
    prev=[0x78d], succ=[]
    =================================
    0x7d7: v7d7(0x0) = CONST 
    0x7da: REVERT v7d7(0x0), v7d7(0x0)

    Begin block 0x7db
    prev=[0x78d], succ=[0x865, 0x869]
    =================================
    0x7dc: v7dc(0x4) = CONST 
    0x7de: v7de(0x0) = CONST 
    0x7e1: v7e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7f6: v7f6 = AND v7e1(0xffffffffffffffffffffffffffffffffffffffff), v766arg1
    0x7f7: v7f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x80c: v80c = AND v7f7(0xffffffffffffffffffffffffffffffffffffffff), v7f6
    0x80e: MSTORE v7de(0x0), v80c
    0x80f: v80f(0x20) = CONST 
    0x811: v811(0x20) = ADD v80f(0x20), v7de(0x0)
    0x814: MSTORE v811(0x20), v7dc(0x4)
    0x815: v815(0x20) = CONST 
    0x817: v817(0x40) = ADD v815(0x20), v811(0x20)
    0x818: v818(0x0) = CONST 
    0x81a: v81a = SHA3 v818(0x0), v817(0x40)
    0x81b: v81b = SLOAD v81a
    0x81d: v81d(0x4) = CONST 
    0x81f: v81f(0x0) = CONST 
    0x822: v822(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x837: v837 = AND v822(0xffffffffffffffffffffffffffffffffffffffff), v766arg1
    0x838: v838(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x84d: v84d = AND v838(0xffffffffffffffffffffffffffffffffffffffff), v837
    0x84f: MSTORE v81f(0x0), v84d
    0x850: v850(0x20) = CONST 
    0x852: v852(0x20) = ADD v850(0x20), v81f(0x0)
    0x855: MSTORE v852(0x20), v81d(0x4)
    0x856: v856(0x20) = CONST 
    0x858: v858(0x40) = ADD v856(0x20), v852(0x20)
    0x859: v859(0x0) = CONST 
    0x85b: v85b = SHA3 v859(0x0), v858(0x40)
    0x85c: v85c = SLOAD v85b
    0x85d: v85d = ADD v85c, v766arg0
    0x85e: v85e = GT v85d, v81b
    0x85f: v85f = ISZERO v85e
    0x860: v860 = ISZERO v85f
    0x861: v861(0x869) = CONST 
    0x864: JUMPI v861(0x869), v860

    Begin block 0x865
    prev=[0x7db], succ=[]
    =================================
    0x865: v865(0x0) = CONST 
    0x868: REVERT v865(0x0), v865(0x0)

    Begin block 0x869
    prev=[0x7db], succ=[0xa10, 0xa11]
    =================================
    0x86a: v86a(0x4) = CONST 
    0x86c: v86c(0x0) = CONST 
    0x86f: v86f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x884: v884 = AND v86f(0xffffffffffffffffffffffffffffffffffffffff), v766arg1
    0x885: v885(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x89a: v89a = AND v885(0xffffffffffffffffffffffffffffffffffffffff), v884
    0x89c: MSTORE v86c(0x0), v89a
    0x89d: v89d(0x20) = CONST 
    0x89f: v89f(0x20) = ADD v89d(0x20), v86c(0x0)
    0x8a2: MSTORE v89f(0x20), v86a(0x4)
    0x8a3: v8a3(0x20) = CONST 
    0x8a5: v8a5(0x40) = ADD v8a3(0x20), v89f(0x20)
    0x8a6: v8a6(0x0) = CONST 
    0x8a8: v8a8 = SHA3 v8a6(0x0), v8a5(0x40)
    0x8a9: v8a9 = SLOAD v8a8
    0x8aa: v8aa(0x4) = CONST 
    0x8ac: v8ac(0x0) = CONST 
    0x8af: v8af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8c4: v8c4 = AND v8af(0xffffffffffffffffffffffffffffffffffffffff), v766arg2
    0x8c5: v8c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8da: v8da = AND v8c5(0xffffffffffffffffffffffffffffffffffffffff), v8c4
    0x8dc: MSTORE v8ac(0x0), v8da
    0x8dd: v8dd(0x20) = CONST 
    0x8df: v8df(0x20) = ADD v8dd(0x20), v8ac(0x0)
    0x8e2: MSTORE v8df(0x20), v8aa(0x4)
    0x8e3: v8e3(0x20) = CONST 
    0x8e5: v8e5(0x40) = ADD v8e3(0x20), v8df(0x20)
    0x8e6: v8e6(0x0) = CONST 
    0x8e8: v8e8 = SHA3 v8e6(0x0), v8e5(0x40)
    0x8e9: v8e9 = SLOAD v8e8
    0x8ea: v8ea = ADD v8e9, v8a9
    0x8ee: v8ee(0x4) = CONST 
    0x8f0: v8f0(0x0) = CONST 
    0x8f3: v8f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x908: v908 = AND v8f3(0xffffffffffffffffffffffffffffffffffffffff), v766arg2
    0x909: v909(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x91e: v91e = AND v909(0xffffffffffffffffffffffffffffffffffffffff), v908
    0x920: MSTORE v8f0(0x0), v91e
    0x921: v921(0x20) = CONST 
    0x923: v923(0x20) = ADD v921(0x20), v8f0(0x0)
    0x926: MSTORE v923(0x20), v8ee(0x4)
    0x927: v927(0x20) = CONST 
    0x929: v929(0x40) = ADD v927(0x20), v923(0x20)
    0x92a: v92a(0x0) = CONST 
    0x92c: v92c = SHA3 v92a(0x0), v929(0x40)
    0x92d: v92d(0x0) = CONST 
    0x931: v931 = SLOAD v92c
    0x932: v932 = SUB v931, v766arg0
    0x938: SSTORE v92c, v932
    0x93b: v93b(0x4) = CONST 
    0x93d: v93d(0x0) = CONST 
    0x940: v940(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x955: v955 = AND v940(0xffffffffffffffffffffffffffffffffffffffff), v766arg1
    0x956: v956(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x96b: v96b = AND v956(0xffffffffffffffffffffffffffffffffffffffff), v955
    0x96d: MSTORE v93d(0x0), v96b
    0x96e: v96e(0x20) = CONST 
    0x970: v970(0x20) = ADD v96e(0x20), v93d(0x0)
    0x973: MSTORE v970(0x20), v93b(0x4)
    0x974: v974(0x20) = CONST 
    0x976: v976(0x40) = ADD v974(0x20), v970(0x20)
    0x977: v977(0x0) = CONST 
    0x979: v979 = SHA3 v977(0x0), v976(0x40)
    0x97a: v97a(0x0) = CONST 
    0x97e: v97e = SLOAD v979
    0x97f: v97f = ADD v97e, v766arg0
    0x985: SSTORE v979, v97f
    0x988: v988(0x4) = CONST 
    0x98a: v98a(0x0) = CONST 
    0x98d: v98d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a2: v9a2 = AND v98d(0xffffffffffffffffffffffffffffffffffffffff), v766arg1
    0x9a3: v9a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b8: v9b8 = AND v9a3(0xffffffffffffffffffffffffffffffffffffffff), v9a2
    0x9ba: MSTORE v98a(0x0), v9b8
    0x9bb: v9bb(0x20) = CONST 
    0x9bd: v9bd(0x20) = ADD v9bb(0x20), v98a(0x0)
    0x9c0: MSTORE v9bd(0x20), v988(0x4)
    0x9c1: v9c1(0x20) = CONST 
    0x9c3: v9c3(0x40) = ADD v9c1(0x20), v9bd(0x20)
    0x9c4: v9c4(0x0) = CONST 
    0x9c6: v9c6 = SHA3 v9c4(0x0), v9c3(0x40)
    0x9c7: v9c7 = SLOAD v9c6
    0x9c8: v9c8(0x4) = CONST 
    0x9ca: v9ca(0x0) = CONST 
    0x9cd: v9cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e2: v9e2 = AND v9cd(0xffffffffffffffffffffffffffffffffffffffff), v766arg2
    0x9e3: v9e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9f8: v9f8 = AND v9e3(0xffffffffffffffffffffffffffffffffffffffff), v9e2
    0x9fa: MSTORE v9ca(0x0), v9f8
    0x9fb: v9fb(0x20) = CONST 
    0x9fd: v9fd(0x20) = ADD v9fb(0x20), v9ca(0x0)
    0xa00: MSTORE v9fd(0x20), v9c8(0x4)
    0xa01: va01(0x20) = CONST 
    0xa03: va03(0x40) = ADD va01(0x20), v9fd(0x20)
    0xa04: va04(0x0) = CONST 
    0xa06: va06 = SHA3 va04(0x0), va03(0x40)
    0xa07: va07 = SLOAD va06
    0xa08: va08 = ADD va07, v9c7
    0xa09: va09 = EQ va08, v8ea
    0xa0a: va0a = ISZERO va09
    0xa0b: va0b = ISZERO va0a
    0xa0c: va0c(0xa11) = CONST 
    0xa0f: JUMPI va0c(0xa11), va0b

    Begin block 0xa10
    prev=[0x869], succ=[]
    =================================
    0xa10: THROW 

    Begin block 0xa11
    prev=[0x869], succ=[]
    =================================
    0xa13: va13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa28: va28 = AND va13(0xffffffffffffffffffffffffffffffffffffffff), v766arg1
    0xa2a: va2a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa3f: va3f = AND va2a(0xffffffffffffffffffffffffffffffffffffffff), v766arg2
    0xa40: va40(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xa62: va62(0x40) = CONST 
    0xa64: va64 = MLOAD va62(0x40)
    0xa68: MSTORE va64, v766arg0
    0xa69: va69(0x20) = CONST 
    0xa6b: va6b = ADD va69(0x20), va64
    0xa6f: va6f(0x40) = CONST 
    0xa71: va71 = MLOAD va6f(0x40)
    0xa74: va74 = SUB va6b, va71
    0xa76: LOG3 va71, va74, va40(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), va3f, va28
    0xa7b: RETURNPRIVATE v766arg3

}

function 0xa7c(va7carg0) private {
    Begin block 0xa7c
    prev=[], succ=[0xacc, 0xec24]
    =================================
    0xa7d: va7d(0x0) = CONST 
    0xa80: va80 = SLOAD va7d(0x0)
    0xa81: va81(0x1) = CONST 
    0xa84: va84(0x1) = CONST 
    0xa86: va86 = AND va84(0x1), va80
    0xa87: va87 = ISZERO va86
    0xa88: va88(0x100) = CONST 
    0xa8b: va8b = MUL va88(0x100), va87
    0xa8c: va8c = SUB va8b, va81(0x1)
    0xa8d: va8d = AND va8c, va80
    0xa8e: va8e(0x2) = CONST 
    0xa91: va91 = DIV va8d, va8e(0x2)
    0xa93: va93(0x1f) = CONST 
    0xa95: va95 = ADD va93(0x1f), va91
    0xa96: va96(0x20) = CONST 
    0xa9a: va9a = DIV va95, va96(0x20)
    0xa9b: va9b = MUL va9a, va96(0x20)
    0xa9c: va9c(0x20) = CONST 
    0xa9e: va9e = ADD va9c(0x20), va9b
    0xa9f: va9f(0x40) = CONST 
    0xaa1: vaa1 = MLOAD va9f(0x40)
    0xaa4: vaa4 = ADD vaa1, va9e
    0xaa5: vaa5(0x40) = CONST 
    0xaa7: MSTORE vaa5(0x40), vaa4
    0xaae: MSTORE vaa1, va91
    0xaaf: vaaf(0x20) = CONST 
    0xab1: vab1 = ADD vaaf(0x20), vaa1
    0xab4: vab4 = SLOAD va7d(0x0)
    0xab5: vab5(0x1) = CONST 
    0xab8: vab8(0x1) = CONST 
    0xaba: vaba = AND vab8(0x1), vab4
    0xabb: vabb = ISZERO vaba
    0xabc: vabc(0x100) = CONST 
    0xabf: vabf = MUL vabc(0x100), vabb
    0xac0: vac0 = SUB vabf, vab5(0x1)
    0xac1: vac1 = AND vac0, vab4
    0xac2: vac2(0x2) = CONST 
    0xac5: vac5 = DIV vac1, vac2(0x2)
    0xac7: vac7 = ISZERO vac5
    0xac8: vac8(0xec24) = CONST 
    0xacb: JUMPI vac8(0xec24), vac7

    Begin block 0xacc
    prev=[0xa7c], succ=[0xad4, 0xae7]
    =================================
    0xacd: vacd(0x1f) = CONST 
    0xacf: vacf = LT vacd(0x1f), vac5
    0xad0: vad0(0xae7) = CONST 
    0xad3: JUMPI vad0(0xae7), vacf

    Begin block 0xad4
    prev=[0xacc], succ=[0xec4b]
    =================================
    0xad4: vad4(0x100) = CONST 
    0xad9: vad9 = SLOAD va7d(0x0)
    0xada: vada = DIV vad9, vad4(0x100)
    0xadb: vadb = MUL vada, vad4(0x100)
    0xadd: MSTORE vab1, vadb
    0xadf: vadf(0x20) = CONST 
    0xae1: vae1 = ADD vadf(0x20), vab1
    0xae3: vae3(0xec4b) = CONST 
    0xae6: JUMP vae3(0xec4b)

    Begin block 0xec4b
    prev=[0xad4], succ=[]
    =================================
    0xec52: RETURNPRIVATE va7carg0, vaa1, va7carg0

    Begin block 0xae7
    prev=[0xacc], succ=[0xaf5]
    =================================
    0xae9: vae9 = ADD vab1, vac5
    0xaec: vaec(0x0) = CONST 
    0xaee: MSTORE vaec(0x0), va7d(0x0)
    0xaef: vaef(0x20) = CONST 
    0xaf1: vaf1(0x0) = CONST 
    0xaf3: vaf3 = SHA3 vaf1(0x0), vaef(0x20)
    0x57e2: v57e2(0xaf5) = CONST 
    0x5802: JUMP v57e2(0xaf5)

    Begin block 0xaf5
    prev=[0xae7, 0xaf5], succ=[0xaf5, 0xb09]
    =================================
    0xaf5_0x0: vaf5_0 = PHI vab1, vb01
    0xaf5_0x1: vaf5_1 = PHI vaf3, vafd
    0xaf7: vaf7 = SLOAD vaf5_1
    0xaf9: MSTORE vaf5_0, vaf7
    0xafb: vafb(0x1) = CONST 
    0xafd: vafd = ADD vafb(0x1), vaf5_1
    0xaff: vaff(0x20) = CONST 
    0xb01: vb01 = ADD vaff(0x20), vaf5_0
    0xb04: vb04 = GT vae9, vb01
    0xb05: vb05(0xaf5) = CONST 
    0xb08: JUMPI vb05(0xaf5), vb04

    Begin block 0xb09
    prev=[0xaf5], succ=[0xece7]
    =================================
    0xb0b: vb0b = SUB vb01, vae9
    0xb0c: vb0c(0x1f) = CONST 
    0xb0e: vb0e = AND vb0c(0x1f), vb0b
    0xb10: vb10 = ADD vae9, vb0e
    0x61e2: v61e2(0xece7) = CONST 
    0x6202: JUMP v61e2(0xece7)

    Begin block 0xece7
    prev=[0xb09], succ=[]
    =================================
    0xecee: RETURNPRIVATE va7carg0, vaa1, va7carg0

    Begin block 0xec24
    prev=[0xa7c], succ=[]
    =================================
    0xec2b: RETURNPRIVATE va7carg0, vaa1, va7carg0

}

function fallback()() public {
    Begin block 0xe6
    prev=[], succ=[0xf3, 0xf7]
    =================================
    0xe7: ve7(0x0) = CONST 
    0xe9: ve9(0x7) = CONST 
    0xeb: veb = SLOAD ve9(0x7)
    0xec: vec = TIMESTAMP 
    0xed: ved = GT vec, veb
    0xee: vee = ISZERO ved
    0xef: vef(0xf7) = CONST 
    0xf2: JUMPI vef(0xf7), vee

    Begin block 0xf3
    prev=[0xe6], succ=[]
    =================================
    0xf3: vf3(0x0) = CONST 
    0xf6: REVERT vf3(0x0), vf3(0x0)

    Begin block 0xf7
    prev=[0xe6], succ=[0x124, 0x125]
    =================================
    0xf8: vf8(0xde0b6b3a7640000) = CONST 
    0x101: v101(0x2) = CONST 
    0x103: v103(0x0) = CONST 
    0x106: v106 = SLOAD v101(0x2)
    0x108: v108(0x100) = CONST 
    0x10b: v10b(0x1) = EXP v108(0x100), v103(0x0)
    0x10d: v10d = DIV v106, v10b(0x1)
    0x10e: v10e(0xff) = CONST 
    0x110: v110 = AND v10e(0xff), v10d
    0x111: v111(0xff) = CONST 
    0x113: v113 = AND v111(0xff), v110
    0x114: v114(0xa) = CONST 
    0x116: v116 = EXP v114(0xa), v113
    0x117: v117(0x6) = CONST 
    0x119: v119 = SLOAD v117(0x6)
    0x11a: v11a = CALLVALUE 
    0x11b: v11b = MUL v11a, v119
    0x11c: v11c = MUL v11b, v116
    0x11e: v11e(0x0) = ISZERO vf8(0xde0b6b3a7640000)
    0x11f: v11f(0x1) = ISZERO v11e(0x0)
    0x120: v120(0x125) = CONST 
    0x123: JUMPI v120(0x125), v11f(0x1)

    Begin block 0x124
    prev=[0xf7], succ=[]
    =================================
    0x124: THROW 

    Begin block 0x125
    prev=[0xf7], succ=[0x132, 0x197]
    =================================
    0x126: v126 = DIV v11c, vf8(0xde0b6b3a7640000)
    0x129: v129(0x0) = CONST 
    0x12c: v12c = EQ v126, v129(0x0)
    0x12e: v12e(0x197) = CONST 
    0x131: JUMPI v12e(0x197), v12c

    Begin block 0x132
    prev=[0x125], succ=[0x197]
    =================================
    0x134: v134(0x4) = CONST 
    0x136: v136(0x0) = CONST 
    0x138: v138(0x8) = CONST 
    0x13a: v13a(0x0) = CONST 
    0x13d: v13d = SLOAD v138(0x8)
    0x13f: v13f(0x100) = CONST 
    0x142: v142(0x1) = EXP v13f(0x100), v13a(0x0)
    0x144: v144 = DIV v13d, v142(0x1)
    0x145: v145(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15a: v15a = AND v145(0xffffffffffffffffffffffffffffffffffffffff), v144
    0x15b: v15b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x170: v170 = AND v15b(0xffffffffffffffffffffffffffffffffffffffff), v15a
    0x171: v171(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x186: v186 = AND v171(0xffffffffffffffffffffffffffffffffffffffff), v170
    0x188: MSTORE v136(0x0), v186
    0x189: v189(0x20) = CONST 
    0x18b: v18b(0x20) = ADD v189(0x20), v136(0x0)
    0x18e: MSTORE v18b(0x20), v134(0x4)
    0x18f: v18f(0x20) = CONST 
    0x191: v191(0x40) = ADD v18f(0x20), v18b(0x20)
    0x192: v192(0x0) = CONST 
    0x194: v194 = SHA3 v192(0x0), v191(0x40)
    0x195: v195 = SLOAD v194
    0x196: v196 = LT v195, v126
    0x25e2: v25e2(0x197) = CONST 
    0x2602: JUMP v25e2(0x197)

    Begin block 0x197
    prev=[0x125, 0x132], succ=[0x19d, 0x1a1]
    =================================
    0x197_0x0: v197_0 = PHI v12c, v196
    0x198: v198 = ISZERO v197_0
    0x199: v199(0x1a1) = CONST 
    0x19c: JUMPI v199(0x1a1), v198

    Begin block 0x19d
    prev=[0x197], succ=[]
    =================================
    0x19d: v19d(0x0) = CONST 
    0x1a0: REVERT v19d(0x0), v19d(0x0)

    Begin block 0x1a1
    prev=[0x197], succ=[0x1ce]
    =================================
    0x1a2: v1a2(0x1ce) = CONST 
    0x1a5: v1a5(0x8) = CONST 
    0x1a7: v1a7(0x0) = CONST 
    0x1aa: v1aa = SLOAD v1a5(0x8)
    0x1ac: v1ac(0x100) = CONST 
    0x1af: v1af(0x1) = EXP v1ac(0x100), v1a7(0x0)
    0x1b1: v1b1 = DIV v1aa, v1af(0x1)
    0x1b2: v1b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c7: v1c7 = AND v1b2(0xffffffffffffffffffffffffffffffffffffffff), v1b1
    0x1c8: v1c8 = CALLER 
    0x1ca: v1ca(0x766) = CONST 
    0x1cd: CALLPRIVATE v1ca(0x766), v126, v1c8, v1c7, v1a2(0x1ce)

    Begin block 0x1ce
    prev=[0x1a1], succ=[]
    =================================
    0x1cf: v1cf = CALLVALUE 
    0x1d0: v1d0 = CALLER 
    0x1d1: v1d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e6: v1e6 = AND v1d1(0xffffffffffffffffffffffffffffffffffffffff), v1d0
    0x1e7: v1e7(0x4a987bc3d04b32db133ad9a3c7c0d8ecc441eb56f45a62b92c38384c095e7ac0) = CONST 
    0x209: v209(0x40) = CONST 
    0x20b: v20b = MLOAD v209(0x40)
    0x20f: MSTORE v20b, v126
    0x210: v210(0x20) = CONST 
    0x212: v212 = ADD v210(0x20), v20b
    0x216: v216(0x40) = CONST 
    0x218: v218 = MLOAD v216(0x40)
    0x21b: v21b = SUB v212, v218
    0x21d: LOG3 v218, v21b, v1e7(0x4a987bc3d04b32db133ad9a3c7c0d8ecc441eb56f45a62b92c38384c095e7ac0), v1e6, v1cf
    0x21f: STOP 

}

