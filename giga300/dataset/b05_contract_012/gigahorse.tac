// ---- Gigahorse recovered facts ----
// Contract: b05_contract_012
// Public functions (14):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   mint(address,uint256)  [0x40c10f19]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   remainingSupply()  [0xda0239a6]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (8 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x8, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (4):
//   mint(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x7
//   transferFrom(address,address,uint256) guarded by 0x8
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x24144]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1b544: v1b544(0x24144) = CONST 
    0x1b564: JUMPI v1b544(0x24144), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x24b44]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x1bf44: v1bf44(0x24b44) = CONST 
    0x1bf64: JUMPI v1bf44(0x24b44), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x25544]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x1c944: v1c944(0x25544) = CONST 
    0x1c964: JUMPI v1c944(0x25544), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x25f44]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x1d344: v1d344(0x25f44) = CONST 
    0x1d364: JUMPI v1d344(0x25f44), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x26944]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x1dd44: v1dd44(0x26944) = CONST 
    0x1dd64: JUMPI v1dd44(0x26944), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x27344]
    =================================
    0x63: v63(0x313ce567) = CONST 
    0x68: v68 = EQ v63(0x313ce567), v35
    0x1e744: v1e744(0x27344) = CONST 
    0x1e764: JUMPI v1e744(0x27344), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x27d44]
    =================================
    0x6e: v6e(0x40c10f19) = CONST 
    0x73: v73 = EQ v6e(0x40c10f19), v35
    0x1f144: v1f144(0x27d44) = CONST 
    0x1f164: JUMPI v1f144(0x27d44), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x28744]
    =================================
    0x79: v79(0x70a08231) = CONST 
    0x7e: v7e = EQ v79(0x70a08231), v35
    0x1fb44: v1fb44(0x28744) = CONST 
    0x1fb64: JUMPI v1fb44(0x28744), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x29144]
    =================================
    0x84: v84(0x8da5cb5b) = CONST 
    0x89: v89 = EQ v84(0x8da5cb5b), v35
    0x20544: v20544(0x29144) = CONST 
    0x20564: JUMPI v20544(0x29144), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x29b44]
    =================================
    0x8f: v8f(0x95d89b41) = CONST 
    0x94: v94 = EQ v8f(0x95d89b41), v35
    0x20f44: v20f44(0x29b44) = CONST 
    0x20f64: JUMPI v20f44(0x29b44), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x2a544]
    =================================
    0x9a: v9a(0xa9059cbb) = CONST 
    0x9f: v9f = EQ v9a(0xa9059cbb), v35
    0x21944: v21944(0x2a544) = CONST 
    0x21964: JUMPI v21944(0x2a544), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x2af44]
    =================================
    0xa5: va5(0xda0239a6) = CONST 
    0xaa: vaa = EQ va5(0xda0239a6), v35
    0x22344: v22344(0x2af44) = CONST 
    0x22364: JUMPI v22344(0x2af44), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x2b944]
    =================================
    0xb0: vb0(0xdd62ed3e) = CONST 
    0xb5: vb5 = EQ vb0(0xdd62ed3e), v35
    0x22d44: v22d44(0x2b944) = CONST 
    0x22d64: JUMPI v22d44(0x2b944), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0x24144, 0x2c344]
    =================================
    0xbb: vbb(0xf2fde38b) = CONST 
    0xc0: vc0 = EQ vbb(0xf2fde38b), v35
    0x23744: v23744(0x2c344) = CONST 
    0x23764: JUMPI v23744(0x2c344), vc0

    Begin block 0x24144
    prev=[0x0, 0xba], succ=[]
    =================================
    0x24164: v24164(0xc5) = CONST 
    0x24184: CALLPRIVATE v24164(0xc5)

    Begin block 0x2c344
    prev=[0xba], succ=[]
    =================================
    0x2c364: v2c364(0x54a) = CONST 
    0x2c384: CALLPRIVATE v2c364(0x54a)

    Begin block 0x2b944
    prev=[0xaf], succ=[]
    =================================
    0x2b964: v2b964(0x4d3) = CONST 
    0x2b984: CALLPRIVATE v2b964(0x4d3)

    Begin block 0x2af44
    prev=[0xa4], succ=[]
    =================================
    0x2af64: v2af64(0x4a8) = CONST 
    0x2af84: CALLPRIVATE v2af64(0x4a8)

    Begin block 0x2a544
    prev=[0x99], succ=[]
    =================================
    0x2a564: v2a564(0x443) = CONST 
    0x2a584: CALLPRIVATE v2a564(0x443)

    Begin block 0x29b44
    prev=[0x8e], succ=[]
    =================================
    0x29b64: v29b64(0x3b3) = CONST 
    0x29b84: CALLPRIVATE v29b64(0x3b3)

    Begin block 0x29144
    prev=[0x83], succ=[]
    =================================
    0x29164: v29164(0x35c) = CONST 
    0x29184: CALLPRIVATE v29164(0x35c)

    Begin block 0x28744
    prev=[0x78], succ=[]
    =================================
    0x28764: v28764(0x305) = CONST 
    0x28784: CALLPRIVATE v28764(0x305)

    Begin block 0x27d44
    prev=[0x6d], succ=[]
    =================================
    0x27d64: v27d64(0x2a0) = CONST 
    0x27d84: CALLPRIVATE v27d64(0x2a0)

    Begin block 0x27344
    prev=[0x62], succ=[]
    =================================
    0x27364: v27364(0x26f) = CONST 
    0x27384: CALLPRIVATE v27364(0x26f)

    Begin block 0x26944
    prev=[0x57], succ=[]
    =================================
    0x26964: v26964(0x1ea) = CONST 
    0x26984: CALLPRIVATE v26964(0x1ea)

    Begin block 0x25f44
    prev=[0x4c], succ=[]
    =================================
    0x25f64: v25f64(0x1bf) = CONST 
    0x25f84: CALLPRIVATE v25f64(0x1bf)

    Begin block 0x25544
    prev=[0x41], succ=[]
    =================================
    0x25564: v25564(0x15a) = CONST 
    0x25584: CALLPRIVATE v25564(0x15a)

    Begin block 0x24b44
    prev=[0xd], succ=[]
    =================================
    0x24b64: v24b64(0xca) = CONST 
    0x24b84: CALLPRIVATE v24b64(0xca)

}

function 0x12f1(v12f1arg0, v12f1arg1, v12f1arg2) private {
    Begin block 0x12f1
    prev=[], succ=[0x12fe, 0x12ff]
    =================================
    0x12f2: v12f2(0x0) = CONST 
    0x12f6: v12f6 = GT v12f1arg0, v12f1arg1
    0x12f7: v12f7 = ISZERO v12f6
    0x12f8: v12f8 = ISZERO v12f7
    0x12f9: v12f9 = ISZERO v12f8
    0x12fa: v12fa(0x12ff) = CONST 
    0x12fd: JUMPI v12fa(0x12ff), v12f9

    Begin block 0x12fe
    prev=[0x12f1], succ=[]
    =================================
    0x12fe: THROW 

    Begin block 0x12ff
    prev=[0x12f1], succ=[]
    =================================
    0x1302: v1302 = SUB v12f1arg1, v12f1arg0
    0x1309: RETURNPRIVATE v12f1arg2, v1302

}

function 0x130a(v130aarg0, v130aarg1, v130aarg2) private {
    Begin block 0x130a
    prev=[], succ=[0x131c, 0x131d]
    =================================
    0x130b: v130b(0x0) = CONST 
    0x130f: v130f = ADD v130aarg1, v130aarg0
    0x1314: v1314 = LT v130f, v130aarg1
    0x1315: v1315 = ISZERO v1314
    0x1316: v1316 = ISZERO v1315
    0x1317: v1317 = ISZERO v1316
    0x1318: v1318(0x131d) = CONST 
    0x131b: JUMPI v1318(0x131d), v1317

    Begin block 0x131c
    prev=[0x130a], succ=[]
    =================================
    0x131c: THROW 

    Begin block 0x131d
    prev=[0x130a], succ=[]
    =================================
    0x1325: RETURNPRIVATE v130aarg2, v130f

}

function approve(address,uint256)() public {
    Begin block 0x15a
    prev=[], succ=[0x162, 0x166]
    =================================
    0x15b: v15b = CALLVALUE 
    0x15d: v15d = ISZERO v15b
    0x15e: v15e(0x166) = CONST 
    0x161: JUMPI v15e(0x166), v15d

    Begin block 0x162
    prev=[0x15a], succ=[]
    =================================
    0x162: v162(0x0) = CONST 
    0x165: REVERT v162(0x0), v162(0x0)

    Begin block 0x166
    prev=[0x15a], succ=[0x62b]
    =================================
    0x168: v168(0x1a5) = CONST 
    0x16b: v16b(0x4) = CONST 
    0x16e: v16e = CALLDATASIZE 
    0x16f: v16f = SUB v16e, v16b(0x4)
    0x171: v171 = ADD v16b(0x4), v16f
    0x175: v175 = CALLDATALOAD v16b(0x4)
    0x176: v176(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18b: v18b = AND v176(0xffffffffffffffffffffffffffffffffffffffff), v175
    0x18d: v18d(0x20) = CONST 
    0x18f: v18f(0x24) = ADD v18d(0x20), v16b(0x4)
    0x195: v195 = CALLDATALOAD v18f(0x24)
    0x197: v197(0x20) = CONST 
    0x199: v199(0x44) = ADD v197(0x20), v18f(0x24)
    0x1a1: v1a1(0x62b) = CONST 
    0x1a4: JUMP v1a1(0x62b)

    Begin block 0x62b
    prev=[0x166], succ=[0x1a5]
    =================================
    0x62c: v62c(0x0) = CONST 
    0x62f: v62f(0x8) = CONST 
    0x631: v631(0x0) = CONST 
    0x633: v633 = CALLER 
    0x634: v634(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x649: v649 = AND v634(0xffffffffffffffffffffffffffffffffffffffff), v633
    0x64a: v64a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x65f: v65f = AND v64a(0xffffffffffffffffffffffffffffffffffffffff), v649
    0x661: MSTORE v631(0x0), v65f
    0x662: v662(0x20) = CONST 
    0x664: v664(0x20) = ADD v662(0x20), v631(0x0)
    0x667: MSTORE v664(0x20), v62f(0x8)
    0x668: v668(0x20) = CONST 
    0x66a: v66a(0x40) = ADD v668(0x20), v664(0x20)
    0x66b: v66b(0x0) = CONST 
    0x66d: v66d = SHA3 v66b(0x0), v66a(0x40)
    0x66e: v66e(0x0) = CONST 
    0x671: v671(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x686: v686 = AND v671(0xffffffffffffffffffffffffffffffffffffffff), v18b
    0x687: v687(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x69c: v69c = AND v687(0xffffffffffffffffffffffffffffffffffffffff), v686
    0x69e: MSTORE v66e(0x0), v69c
    0x69f: v69f(0x20) = CONST 
    0x6a1: v6a1(0x20) = ADD v69f(0x20), v66e(0x0)
    0x6a4: MSTORE v6a1(0x20), v66d
    0x6a5: v6a5(0x20) = CONST 
    0x6a7: v6a7(0x40) = ADD v6a5(0x20), v6a1(0x20)
    0x6a8: v6a8(0x0) = CONST 
    0x6aa: v6aa = SHA3 v6a8(0x0), v6a7(0x40)
    0x6ad: SSTORE v6aa, v195
    0x6b0: v6b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6c5: v6c5 = AND v6b0(0xffffffffffffffffffffffffffffffffffffffff), v18b
    0x6c6: v6c6 = CALLER 
    0x6c7: v6c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6dc: v6dc = AND v6c7(0xffffffffffffffffffffffffffffffffffffffff), v6c6
    0x6dd: v6dd(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x6ff: v6ff(0x40) = CONST 
    0x701: v701 = MLOAD v6ff(0x40)
    0x705: MSTORE v701, v195
    0x706: v706(0x20) = CONST 
    0x708: v708 = ADD v706(0x20), v701
    0x70c: v70c(0x40) = CONST 
    0x70e: v70e = MLOAD v70c(0x40)
    0x711: v711 = SUB v708, v70e
    0x713: LOG3 v70e, v711, v6dd(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v6dc, v6c5
    0x714: v714(0x1) = CONST 
    0x71c: JUMP v168(0x1a5)

    Begin block 0x1a5
    prev=[0x62b], succ=[]
    =================================
    0x1a6: v1a6(0x40) = CONST 
    0x1a8: v1a8 = MLOAD v1a6(0x40)
    0x1ab: v1ab = ISZERO v714(0x1)
    0x1ac: v1ac = ISZERO v1ab
    0x1ad: v1ad = ISZERO v1ac
    0x1ae: v1ae = ISZERO v1ad
    0x1b0: MSTORE v1a8, v1ae
    0x1b1: v1b1(0x20) = CONST 
    0x1b3: v1b3 = ADD v1b1(0x20), v1a8
    0x1b7: v1b7(0x40) = CONST 
    0x1b9: v1b9 = MLOAD v1b7(0x40)
    0x1bc: v1bc = SUB v1b3, v1b9
    0x1be: RETURN v1b9, v1bc

}

function totalSupply()() public {
    Begin block 0x1bf
    prev=[], succ=[0x1c7, 0x1cb]
    =================================
    0x1c0: v1c0 = CALLVALUE 
    0x1c2: v1c2 = ISZERO v1c0
    0x1c3: v1c3(0x1cb) = CONST 
    0x1c6: JUMPI v1c3(0x1cb), v1c2

    Begin block 0x1c7
    prev=[0x1bf], succ=[]
    =================================
    0x1c7: v1c7(0x0) = CONST 
    0x1ca: REVERT v1c7(0x0), v1c7(0x0)

    Begin block 0x1cb
    prev=[0x1bf], succ=[0x71d]
    =================================
    0x1cd: v1cd(0x1d4) = CONST 
    0x1d0: v1d0(0x71d) = CONST 
    0x1d3: JUMP v1d0(0x71d)

    Begin block 0x71d
    prev=[0x1cb], succ=[0x1d4]
    =================================
    0x71e: v71e(0x0) = CONST 
    0x720: v720(0x4) = CONST 
    0x722: v722 = SLOAD v720(0x4)
    0x726: JUMP v1cd(0x1d4)

    Begin block 0x1d4
    prev=[0x71d], succ=[]
    =================================
    0x1d5: v1d5(0x40) = CONST 
    0x1d7: v1d7 = MLOAD v1d5(0x40)
    0x1db: MSTORE v1d7, v722
    0x1dc: v1dc(0x20) = CONST 
    0x1de: v1de = ADD v1dc(0x20), v1d7
    0x1e2: v1e2(0x40) = CONST 
    0x1e4: v1e4 = MLOAD v1e2(0x40)
    0x1e7: v1e7 = SUB v1de, v1e4
    0x1e9: RETURN v1e4, v1e7

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x1ea
    prev=[], succ=[0x1f2, 0x1f6]
    =================================
    0x1eb: v1eb = CALLVALUE 
    0x1ed: v1ed = ISZERO v1eb
    0x1ee: v1ee(0x1f6) = CONST 
    0x1f1: JUMPI v1ee(0x1f6), v1ed

    Begin block 0x1f2
    prev=[0x1ea], succ=[]
    =================================
    0x1f2: v1f2(0x0) = CONST 
    0x1f5: REVERT v1f2(0x0), v1f2(0x0)

    Begin block 0x1f6
    prev=[0x1ea], succ=[0x727]
    =================================
    0x1f8: v1f8(0x255) = CONST 
    0x1fb: v1fb(0x4) = CONST 
    0x1fe: v1fe = CALLDATASIZE 
    0x1ff: v1ff = SUB v1fe, v1fb(0x4)
    0x201: v201 = ADD v1fb(0x4), v1ff
    0x205: v205 = CALLDATALOAD v1fb(0x4)
    0x206: v206(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21b: v21b = AND v206(0xffffffffffffffffffffffffffffffffffffffff), v205
    0x21d: v21d(0x20) = CONST 
    0x21f: v21f(0x24) = ADD v21d(0x20), v1fb(0x4)
    0x225: v225 = CALLDATALOAD v21f(0x24)
    0x226: v226(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23b: v23b = AND v226(0xffffffffffffffffffffffffffffffffffffffff), v225
    0x23d: v23d(0x20) = CONST 
    0x23f: v23f(0x44) = ADD v23d(0x20), v21f(0x24)
    0x245: v245 = CALLDATALOAD v23f(0x44)
    0x247: v247(0x20) = CONST 
    0x249: v249(0x64) = ADD v247(0x20), v23f(0x44)
    0x251: v251(0x727) = CONST 
    0x254: JUMP v251(0x727)

    Begin block 0x727
    prev=[0x1f6], succ=[0x760, 0x764]
    =================================
    0x728: v728(0x0) = CONST 
    0x72b: v72b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x740: v740(0x0) = AND v72b(0xffffffffffffffffffffffffffffffffffffffff), v728(0x0)
    0x742: v742(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x757: v757 = AND v742(0xffffffffffffffffffffffffffffffffffffffff), v23b
    0x758: v758 = EQ v757, v740(0x0)
    0x759: v759 = ISZERO v758
    0x75a: v75a = ISZERO v759
    0x75b: v75b = ISZERO v75a
    0x75c: v75c(0x764) = CONST 
    0x75f: JUMPI v75c(0x764), v75b

    Begin block 0x760
    prev=[0x727], succ=[]
    =================================
    0x760: v760(0x0) = CONST 
    0x763: REVERT v760(0x0), v760(0x0)

    Begin block 0x764
    prev=[0x727], succ=[0x770, 0x774]
    =================================
    0x765: v765(0x0) = CONST 
    0x768: v768 = EQ v245, v765(0x0)
    0x769: v769 = ISZERO v768
    0x76a: v76a = ISZERO v769
    0x76b: v76b = ISZERO v76a
    0x76c: v76c(0x774) = CONST 
    0x76f: JUMPI v76c(0x774), v76b

    Begin block 0x770
    prev=[0x764], succ=[]
    =================================
    0x770: v770(0x0) = CONST 
    0x773: REVERT v770(0x0), v770(0x0)

    Begin block 0x774
    prev=[0x764], succ=[0x7be, 0x7c2]
    =================================
    0x775: v775(0x7) = CONST 
    0x777: v777(0x0) = CONST 
    0x77a: v77a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x78f: v78f = AND v77a(0xffffffffffffffffffffffffffffffffffffffff), v21b
    0x790: v790(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7a5: v7a5 = AND v790(0xffffffffffffffffffffffffffffffffffffffff), v78f
    0x7a7: MSTORE v777(0x0), v7a5
    0x7a8: v7a8(0x20) = CONST 
    0x7aa: v7aa(0x20) = ADD v7a8(0x20), v777(0x0)
    0x7ad: MSTORE v7aa(0x20), v775(0x7)
    0x7ae: v7ae(0x20) = CONST 
    0x7b0: v7b0(0x40) = ADD v7ae(0x20), v7aa(0x20)
    0x7b1: v7b1(0x0) = CONST 
    0x7b3: v7b3 = SHA3 v7b1(0x0), v7b0(0x40)
    0x7b4: v7b4 = SLOAD v7b3
    0x7b6: v7b6 = GT v245, v7b4
    0x7b7: v7b7 = ISZERO v7b6
    0x7b8: v7b8 = ISZERO v7b7
    0x7b9: v7b9 = ISZERO v7b8
    0x7ba: v7ba(0x7c2) = CONST 
    0x7bd: JUMPI v7ba(0x7c2), v7b9

    Begin block 0x7be
    prev=[0x774], succ=[]
    =================================
    0x7be: v7be(0x0) = CONST 
    0x7c1: REVERT v7be(0x0), v7be(0x0)

    Begin block 0x7c2
    prev=[0x774], succ=[0x849, 0x84d]
    =================================
    0x7c3: v7c3(0x8) = CONST 
    0x7c5: v7c5(0x0) = CONST 
    0x7c8: v7c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7dd: v7dd = AND v7c8(0xffffffffffffffffffffffffffffffffffffffff), v21b
    0x7de: v7de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7f3: v7f3 = AND v7de(0xffffffffffffffffffffffffffffffffffffffff), v7dd
    0x7f5: MSTORE v7c5(0x0), v7f3
    0x7f6: v7f6(0x20) = CONST 
    0x7f8: v7f8(0x20) = ADD v7f6(0x20), v7c5(0x0)
    0x7fb: MSTORE v7f8(0x20), v7c3(0x8)
    0x7fc: v7fc(0x20) = CONST 
    0x7fe: v7fe(0x40) = ADD v7fc(0x20), v7f8(0x20)
    0x7ff: v7ff(0x0) = CONST 
    0x801: v801 = SHA3 v7ff(0x0), v7fe(0x40)
    0x802: v802(0x0) = CONST 
    0x804: v804 = CALLER 
    0x805: v805(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x81a: v81a = AND v805(0xffffffffffffffffffffffffffffffffffffffff), v804
    0x81b: v81b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x830: v830 = AND v81b(0xffffffffffffffffffffffffffffffffffffffff), v81a
    0x832: MSTORE v802(0x0), v830
    0x833: v833(0x20) = CONST 
    0x835: v835(0x20) = ADD v833(0x20), v802(0x0)
    0x838: MSTORE v835(0x20), v801
    0x839: v839(0x20) = CONST 
    0x83b: v83b(0x40) = ADD v839(0x20), v835(0x20)
    0x83c: v83c(0x0) = CONST 
    0x83e: v83e = SHA3 v83c(0x0), v83b(0x40)
    0x83f: v83f = SLOAD v83e
    0x841: v841 = GT v245, v83f
    0x842: v842 = ISZERO v841
    0x843: v843 = ISZERO v842
    0x844: v844 = ISZERO v843
    0x845: v845(0x84d) = CONST 
    0x848: JUMPI v845(0x84d), v844

    Begin block 0x849
    prev=[0x7c2], succ=[]
    =================================
    0x849: v849(0x0) = CONST 
    0x84c: REVERT v849(0x0), v849(0x0)

    Begin block 0x84d
    prev=[0x7c2], succ=[0x89f]
    =================================
    0x84e: v84e(0x89f) = CONST 
    0x852: v852(0x7) = CONST 
    0x854: v854(0x0) = CONST 
    0x857: v857(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x86c: v86c = AND v857(0xffffffffffffffffffffffffffffffffffffffff), v21b
    0x86d: v86d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x882: v882 = AND v86d(0xffffffffffffffffffffffffffffffffffffffff), v86c
    0x884: MSTORE v854(0x0), v882
    0x885: v885(0x20) = CONST 
    0x887: v887(0x20) = ADD v885(0x20), v854(0x0)
    0x88a: MSTORE v887(0x20), v852(0x7)
    0x88b: v88b(0x20) = CONST 
    0x88d: v88d(0x40) = ADD v88b(0x20), v887(0x20)
    0x88e: v88e(0x0) = CONST 
    0x890: v890 = SHA3 v88e(0x0), v88d(0x40)
    0x891: v891 = SLOAD v890
    0x892: v892(0x12f1) = CONST 
    0x898: v898(0xffffffff) = CONST 
    0x89d: v89d(0x12f1) = AND v898(0xffffffff), v892(0x12f1)
    0x89e: v89e_0 = CALLPRIVATE v89d(0x12f1), v245, v891, v84e(0x89f)

    Begin block 0x89f
    prev=[0x84d], succ=[0x934]
    =================================
    0x8a0: v8a0(0x7) = CONST 
    0x8a2: v8a2(0x0) = CONST 
    0x8a5: v8a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ba: v8ba = AND v8a5(0xffffffffffffffffffffffffffffffffffffffff), v21b
    0x8bb: v8bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d0: v8d0 = AND v8bb(0xffffffffffffffffffffffffffffffffffffffff), v8ba
    0x8d2: MSTORE v8a2(0x0), v8d0
    0x8d3: v8d3(0x20) = CONST 
    0x8d5: v8d5(0x20) = ADD v8d3(0x20), v8a2(0x0)
    0x8d8: MSTORE v8d5(0x20), v8a0(0x7)
    0x8d9: v8d9(0x20) = CONST 
    0x8db: v8db(0x40) = ADD v8d9(0x20), v8d5(0x20)
    0x8dc: v8dc(0x0) = CONST 
    0x8de: v8de = SHA3 v8dc(0x0), v8db(0x40)
    0x8e1: SSTORE v8de, v89e_0
    0x8e3: v8e3(0x934) = CONST 
    0x8e7: v8e7(0x7) = CONST 
    0x8e9: v8e9(0x0) = CONST 
    0x8ec: v8ec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x901: v901 = AND v8ec(0xffffffffffffffffffffffffffffffffffffffff), v23b
    0x902: v902(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x917: v917 = AND v902(0xffffffffffffffffffffffffffffffffffffffff), v901
    0x919: MSTORE v8e9(0x0), v917
    0x91a: v91a(0x20) = CONST 
    0x91c: v91c(0x20) = ADD v91a(0x20), v8e9(0x0)
    0x91f: MSTORE v91c(0x20), v8e7(0x7)
    0x920: v920(0x20) = CONST 
    0x922: v922(0x40) = ADD v920(0x20), v91c(0x20)
    0x923: v923(0x0) = CONST 
    0x925: v925 = SHA3 v923(0x0), v922(0x40)
    0x926: v926 = SLOAD v925
    0x927: v927(0x130a) = CONST 
    0x92d: v92d(0xffffffff) = CONST 
    0x932: v932(0x130a) = AND v92d(0xffffffff), v927(0x130a)
    0x933: v933_0 = CALLPRIVATE v932(0x130a), v245, v926, v8e3(0x934)

    Begin block 0x934
    prev=[0x89f], succ=[0xa06]
    =================================
    0x935: v935(0x7) = CONST 
    0x937: v937(0x0) = CONST 
    0x93a: v93a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94f: v94f = AND v93a(0xffffffffffffffffffffffffffffffffffffffff), v23b
    0x950: v950(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x965: v965 = AND v950(0xffffffffffffffffffffffffffffffffffffffff), v94f
    0x967: MSTORE v937(0x0), v965
    0x968: v968(0x20) = CONST 
    0x96a: v96a(0x20) = ADD v968(0x20), v937(0x0)
    0x96d: MSTORE v96a(0x20), v935(0x7)
    0x96e: v96e(0x20) = CONST 
    0x970: v970(0x40) = ADD v96e(0x20), v96a(0x20)
    0x971: v971(0x0) = CONST 
    0x973: v973 = SHA3 v971(0x0), v970(0x40)
    0x976: SSTORE v973, v933_0
    0x978: v978(0xa06) = CONST 
    0x97c: v97c(0x8) = CONST 
    0x97e: v97e(0x0) = CONST 
    0x981: v981(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x996: v996 = AND v981(0xffffffffffffffffffffffffffffffffffffffff), v21b
    0x997: v997(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ac: v9ac = AND v997(0xffffffffffffffffffffffffffffffffffffffff), v996
    0x9ae: MSTORE v97e(0x0), v9ac
    0x9af: v9af(0x20) = CONST 
    0x9b1: v9b1(0x20) = ADD v9af(0x20), v97e(0x0)
    0x9b4: MSTORE v9b1(0x20), v97c(0x8)
    0x9b5: v9b5(0x20) = CONST 
    0x9b7: v9b7(0x40) = ADD v9b5(0x20), v9b1(0x20)
    0x9b8: v9b8(0x0) = CONST 
    0x9ba: v9ba = SHA3 v9b8(0x0), v9b7(0x40)
    0x9bb: v9bb(0x0) = CONST 
    0x9bd: v9bd = CALLER 
    0x9be: v9be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9d3: v9d3 = AND v9be(0xffffffffffffffffffffffffffffffffffffffff), v9bd
    0x9d4: v9d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e9: v9e9 = AND v9d4(0xffffffffffffffffffffffffffffffffffffffff), v9d3
    0x9eb: MSTORE v9bb(0x0), v9e9
    0x9ec: v9ec(0x20) = CONST 
    0x9ee: v9ee(0x20) = ADD v9ec(0x20), v9bb(0x0)
    0x9f1: MSTORE v9ee(0x20), v9ba
    0x9f2: v9f2(0x20) = CONST 
    0x9f4: v9f4(0x40) = ADD v9f2(0x20), v9ee(0x20)
    0x9f5: v9f5(0x0) = CONST 
    0x9f7: v9f7 = SHA3 v9f5(0x0), v9f4(0x40)
    0x9f8: v9f8 = SLOAD v9f7
    0x9f9: v9f9(0x12f1) = CONST 
    0x9ff: v9ff(0xffffffff) = CONST 
    0xa04: va04(0x12f1) = AND v9ff(0xffffffff), v9f9(0x12f1)
    0xa05: va05_0 = CALLPRIVATE va04(0x12f1), v245, v9f8, v978(0xa06)

    Begin block 0xa06
    prev=[0x934], succ=[0x255]
    =================================
    0xa07: va07(0x8) = CONST 
    0xa09: va09(0x0) = CONST 
    0xa0c: va0c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa21: va21 = AND va0c(0xffffffffffffffffffffffffffffffffffffffff), v21b
    0xa22: va22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa37: va37 = AND va22(0xffffffffffffffffffffffffffffffffffffffff), va21
    0xa39: MSTORE va09(0x0), va37
    0xa3a: va3a(0x20) = CONST 
    0xa3c: va3c(0x20) = ADD va3a(0x20), va09(0x0)
    0xa3f: MSTORE va3c(0x20), va07(0x8)
    0xa40: va40(0x20) = CONST 
    0xa42: va42(0x40) = ADD va40(0x20), va3c(0x20)
    0xa43: va43(0x0) = CONST 
    0xa45: va45 = SHA3 va43(0x0), va42(0x40)
    0xa46: va46(0x0) = CONST 
    0xa48: va48 = CALLER 
    0xa49: va49(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa5e: va5e = AND va49(0xffffffffffffffffffffffffffffffffffffffff), va48
    0xa5f: va5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa74: va74 = AND va5f(0xffffffffffffffffffffffffffffffffffffffff), va5e
    0xa76: MSTORE va46(0x0), va74
    0xa77: va77(0x20) = CONST 
    0xa79: va79(0x20) = ADD va77(0x20), va46(0x0)
    0xa7c: MSTORE va79(0x20), va45
    0xa7d: va7d(0x20) = CONST 
    0xa7f: va7f(0x40) = ADD va7d(0x20), va79(0x20)
    0xa80: va80(0x0) = CONST 
    0xa82: va82 = SHA3 va80(0x0), va7f(0x40)
    0xa85: SSTORE va82, va05_0
    0xa88: va88(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa9d: va9d = AND va88(0xffffffffffffffffffffffffffffffffffffffff), v23b
    0xa9f: va9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab4: vab4 = AND va9f(0xffffffffffffffffffffffffffffffffffffffff), v21b
    0xab5: vab5(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xad7: vad7(0x40) = CONST 
    0xad9: vad9 = MLOAD vad7(0x40)
    0xadd: MSTORE vad9, v245
    0xade: vade(0x20) = CONST 
    0xae0: vae0 = ADD vade(0x20), vad9
    0xae4: vae4(0x40) = CONST 
    0xae6: vae6 = MLOAD vae4(0x40)
    0xae9: vae9 = SUB vae0, vae6
    0xaeb: LOG3 vae6, vae9, vab5(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vab4, va9d
    0xaec: vaec(0x1) = CONST 
    0xaf5: JUMP v1f8(0x255)

    Begin block 0x255
    prev=[0xa06], succ=[]
    =================================
    0x256: v256(0x40) = CONST 
    0x258: v258 = MLOAD v256(0x40)
    0x25b: v25b = ISZERO vaec(0x1)
    0x25c: v25c = ISZERO v25b
    0x25d: v25d = ISZERO v25c
    0x25e: v25e = ISZERO v25d
    0x260: MSTORE v258, v25e
    0x261: v261(0x20) = CONST 
    0x263: v263 = ADD v261(0x20), v258
    0x267: v267(0x40) = CONST 
    0x269: v269 = MLOAD v267(0x40)
    0x26c: v26c = SUB v263, v269
    0x26e: RETURN v269, v26c

}

function decimals()() public {
    Begin block 0x26f
    prev=[], succ=[0x277, 0x27b]
    =================================
    0x270: v270 = CALLVALUE 
    0x272: v272 = ISZERO v270
    0x273: v273(0x27b) = CONST 
    0x276: JUMPI v273(0x27b), v272

    Begin block 0x277
    prev=[0x26f], succ=[]
    =================================
    0x277: v277(0x0) = CONST 
    0x27a: REVERT v277(0x0), v277(0x0)

    Begin block 0x27b
    prev=[0x26f], succ=[0xaf6]
    =================================
    0x27d: v27d(0x284) = CONST 
    0x280: v280(0xaf6) = CONST 
    0x283: JUMP v280(0xaf6)

    Begin block 0xaf6
    prev=[0x27b], succ=[0x284]
    =================================
    0xaf7: vaf7(0x3) = CONST 
    0xaf9: vaf9(0x0) = CONST 
    0xafc: vafc = SLOAD vaf7(0x3)
    0xafe: vafe(0x100) = CONST 
    0xb01: vb01(0x1) = EXP vafe(0x100), vaf9(0x0)
    0xb03: vb03 = DIV vafc, vb01(0x1)
    0xb04: vb04(0xff) = CONST 
    0xb06: vb06 = AND vb04(0xff), vb03
    0xb08: JUMP v27d(0x284)

    Begin block 0x284
    prev=[0xaf6], succ=[]
    =================================
    0x285: v285(0x40) = CONST 
    0x287: v287 = MLOAD v285(0x40)
    0x28a: v28a(0xff) = CONST 
    0x28c: v28c = AND v28a(0xff), vb06
    0x28d: v28d(0xff) = CONST 
    0x28f: v28f = AND v28d(0xff), v28c
    0x291: MSTORE v287, v28f
    0x292: v292(0x20) = CONST 
    0x294: v294 = ADD v292(0x20), v287
    0x298: v298(0x40) = CONST 
    0x29a: v29a = MLOAD v298(0x40)
    0x29d: v29d = SUB v294, v29a
    0x29f: RETURN v29a, v29d

}

function mint(address,uint256)() public {
    Begin block 0x2a0
    prev=[], succ=[0x2a8, 0x2ac]
    =================================
    0x2a1: v2a1 = CALLVALUE 
    0x2a3: v2a3 = ISZERO v2a1
    0x2a4: v2a4(0x2ac) = CONST 
    0x2a7: JUMPI v2a4(0x2ac), v2a3

    Begin block 0x2a8
    prev=[0x2a0], succ=[]
    =================================
    0x2a8: v2a8(0x0) = CONST 
    0x2ab: REVERT v2a8(0x0), v2a8(0x0)

    Begin block 0x2ac
    prev=[0x2a0], succ=[0xb09]
    =================================
    0x2ae: v2ae(0x2eb) = CONST 
    0x2b1: v2b1(0x4) = CONST 
    0x2b4: v2b4 = CALLDATASIZE 
    0x2b5: v2b5 = SUB v2b4, v2b1(0x4)
    0x2b7: v2b7 = ADD v2b1(0x4), v2b5
    0x2bb: v2bb = CALLDATALOAD v2b1(0x4)
    0x2bc: v2bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d1: v2d1 = AND v2bc(0xffffffffffffffffffffffffffffffffffffffff), v2bb
    0x2d3: v2d3(0x20) = CONST 
    0x2d5: v2d5(0x24) = ADD v2d3(0x20), v2b1(0x4)
    0x2db: v2db = CALLDATALOAD v2d5(0x24)
    0x2dd: v2dd(0x20) = CONST 
    0x2df: v2df(0x44) = ADD v2dd(0x20), v2d5(0x24)
    0x2e7: v2e7(0xb09) = CONST 
    0x2ea: JUMP v2e7(0xb09)

    Begin block 0xb09
    prev=[0x2ac], succ=[0xb62, 0xb66]
    =================================
    0xb0a: vb0a(0x0) = CONST 
    0xb0d: vb0d(0x0) = CONST 
    0xb10: vb10 = SLOAD vb0a(0x0)
    0xb12: vb12(0x100) = CONST 
    0xb15: vb15(0x1) = EXP vb12(0x100), vb0d(0x0)
    0xb17: vb17 = DIV vb10, vb15(0x1)
    0xb18: vb18(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2d: vb2d = AND vb18(0xffffffffffffffffffffffffffffffffffffffff), vb17
    0xb2e: vb2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb43: vb43 = AND vb2e(0xffffffffffffffffffffffffffffffffffffffff), vb2d
    0xb44: vb44 = CALLER 
    0xb45: vb45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb5a: vb5a = AND vb45(0xffffffffffffffffffffffffffffffffffffffff), vb44
    0xb5b: vb5b = EQ vb5a, vb43
    0xb5c: vb5c = ISZERO vb5b
    0xb5d: vb5d = ISZERO vb5c
    0xb5e: vb5e(0xb66) = CONST 
    0xb61: JUMPI vb5e(0xb66), vb5d

    Begin block 0xb62
    prev=[0xb09], succ=[]
    =================================
    0xb62: vb62(0x0) = CONST 
    0xb65: REVERT vb62(0x0), vb62(0x0)

    Begin block 0xb66
    prev=[0xb09], succ=[0xb9e, 0xba2]
    =================================
    0xb67: vb67(0x0) = CONST 
    0xb69: vb69(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb7e: vb7e(0x0) = AND vb69(0xffffffffffffffffffffffffffffffffffffffff), vb67(0x0)
    0xb80: vb80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb95: vb95 = AND vb80(0xffffffffffffffffffffffffffffffffffffffff), v2d1
    0xb96: vb96 = EQ vb95, vb7e(0x0)
    0xb97: vb97 = ISZERO vb96
    0xb98: vb98 = ISZERO vb97
    0xb99: vb99 = ISZERO vb98
    0xb9a: vb9a(0xba2) = CONST 
    0xb9d: JUMPI vb9a(0xba2), vb99

    Begin block 0xb9e
    prev=[0xb66], succ=[]
    =================================
    0xb9e: vb9e(0x0) = CONST 
    0xba1: REVERT vb9e(0x0), vb9e(0x0)

    Begin block 0xba2
    prev=[0xb66], succ=[0xbec, 0xbf0]
    =================================
    0xba3: vba3(0x7) = CONST 
    0xba5: vba5(0x0) = CONST 
    0xba7: vba7 = ADDRESS 
    0xba8: vba8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbbd: vbbd = AND vba8(0xffffffffffffffffffffffffffffffffffffffff), vba7
    0xbbe: vbbe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd3: vbd3 = AND vbbe(0xffffffffffffffffffffffffffffffffffffffff), vbbd
    0xbd5: MSTORE vba5(0x0), vbd3
    0xbd6: vbd6(0x20) = CONST 
    0xbd8: vbd8(0x20) = ADD vbd6(0x20), vba5(0x0)
    0xbdb: MSTORE vbd8(0x20), vba3(0x7)
    0xbdc: vbdc(0x20) = CONST 
    0xbde: vbde(0x40) = ADD vbdc(0x20), vbd8(0x20)
    0xbdf: vbdf(0x0) = CONST 
    0xbe1: vbe1 = SHA3 vbdf(0x0), vbde(0x40)
    0xbe2: vbe2 = SLOAD vbe1
    0xbe4: vbe4 = GT v2db, vbe2
    0xbe5: vbe5 = ISZERO vbe4
    0xbe6: vbe6 = ISZERO vbe5
    0xbe7: vbe7 = ISZERO vbe6
    0xbe8: vbe8(0xbf0) = CONST 
    0xbeb: JUMPI vbe8(0xbf0), vbe7

    Begin block 0xbec
    prev=[0xba2], succ=[]
    =================================
    0xbec: vbec(0x0) = CONST 
    0xbef: REVERT vbec(0x0), vbec(0x0)

    Begin block 0xbf0
    prev=[0xba2], succ=[0xc42]
    =================================
    0xbf1: vbf1(0xc42) = CONST 
    0xbf5: vbf5(0x7) = CONST 
    0xbf7: vbf7(0x0) = CONST 
    0xbf9: vbf9 = ADDRESS 
    0xbfa: vbfa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0f: vc0f = AND vbfa(0xffffffffffffffffffffffffffffffffffffffff), vbf9
    0xc10: vc10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc25: vc25 = AND vc10(0xffffffffffffffffffffffffffffffffffffffff), vc0f
    0xc27: MSTORE vbf7(0x0), vc25
    0xc28: vc28(0x20) = CONST 
    0xc2a: vc2a(0x20) = ADD vc28(0x20), vbf7(0x0)
    0xc2d: MSTORE vc2a(0x20), vbf5(0x7)
    0xc2e: vc2e(0x20) = CONST 
    0xc30: vc30(0x40) = ADD vc2e(0x20), vc2a(0x20)
    0xc31: vc31(0x0) = CONST 
    0xc33: vc33 = SHA3 vc31(0x0), vc30(0x40)
    0xc34: vc34 = SLOAD vc33
    0xc35: vc35(0x12f1) = CONST 
    0xc3b: vc3b(0xffffffff) = CONST 
    0xc40: vc40(0x12f1) = AND vc3b(0xffffffff), vc35(0x12f1)
    0xc41: vc41_0 = CALLPRIVATE vc40(0x12f1), v2db, vc34, vbf1(0xc42)

    Begin block 0xc42
    prev=[0xbf0], succ=[0xcd7]
    =================================
    0xc43: vc43(0x7) = CONST 
    0xc45: vc45(0x0) = CONST 
    0xc47: vc47 = ADDRESS 
    0xc48: vc48(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc5d: vc5d = AND vc48(0xffffffffffffffffffffffffffffffffffffffff), vc47
    0xc5e: vc5e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc73: vc73 = AND vc5e(0xffffffffffffffffffffffffffffffffffffffff), vc5d
    0xc75: MSTORE vc45(0x0), vc73
    0xc76: vc76(0x20) = CONST 
    0xc78: vc78(0x20) = ADD vc76(0x20), vc45(0x0)
    0xc7b: MSTORE vc78(0x20), vc43(0x7)
    0xc7c: vc7c(0x20) = CONST 
    0xc7e: vc7e(0x40) = ADD vc7c(0x20), vc78(0x20)
    0xc7f: vc7f(0x0) = CONST 
    0xc81: vc81 = SHA3 vc7f(0x0), vc7e(0x40)
    0xc84: SSTORE vc81, vc41_0
    0xc86: vc86(0xcd7) = CONST 
    0xc8a: vc8a(0x7) = CONST 
    0xc8c: vc8c(0x0) = CONST 
    0xc8f: vc8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca4: vca4 = AND vc8f(0xffffffffffffffffffffffffffffffffffffffff), v2d1
    0xca5: vca5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcba: vcba = AND vca5(0xffffffffffffffffffffffffffffffffffffffff), vca4
    0xcbc: MSTORE vc8c(0x0), vcba
    0xcbd: vcbd(0x20) = CONST 
    0xcbf: vcbf(0x20) = ADD vcbd(0x20), vc8c(0x0)
    0xcc2: MSTORE vcbf(0x20), vc8a(0x7)
    0xcc3: vcc3(0x20) = CONST 
    0xcc5: vcc5(0x40) = ADD vcc3(0x20), vcbf(0x20)
    0xcc6: vcc6(0x0) = CONST 
    0xcc8: vcc8 = SHA3 vcc6(0x0), vcc5(0x40)
    0xcc9: vcc9 = SLOAD vcc8
    0xcca: vcca(0x130a) = CONST 
    0xcd0: vcd0(0xffffffff) = CONST 
    0xcd5: vcd5(0x130a) = AND vcd0(0xffffffff), vcca(0x130a)
    0xcd6: vcd6_0 = CALLPRIVATE vcd5(0x130a), v2db, vcc9, vc86(0xcd7)

    Begin block 0xcd7
    prev=[0xc42], succ=[0x2eb]
    =================================
    0xcd8: vcd8(0x7) = CONST 
    0xcda: vcda(0x0) = CONST 
    0xcdd: vcdd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf2: vcf2 = AND vcdd(0xffffffffffffffffffffffffffffffffffffffff), v2d1
    0xcf3: vcf3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd08: vd08 = AND vcf3(0xffffffffffffffffffffffffffffffffffffffff), vcf2
    0xd0a: MSTORE vcda(0x0), vd08
    0xd0b: vd0b(0x20) = CONST 
    0xd0d: vd0d(0x20) = ADD vd0b(0x20), vcda(0x0)
    0xd10: MSTORE vd0d(0x20), vcd8(0x7)
    0xd11: vd11(0x20) = CONST 
    0xd13: vd13(0x40) = ADD vd11(0x20), vd0d(0x20)
    0xd14: vd14(0x0) = CONST 
    0xd16: vd16 = SHA3 vd14(0x0), vd13(0x40)
    0xd19: SSTORE vd16, vcd6_0
    0xd1c: vd1c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd31: vd31 = AND vd1c(0xffffffffffffffffffffffffffffffffffffffff), v2d1
    0xd32: vd32 = CALLER 
    0xd33: vd33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd48: vd48 = AND vd33(0xffffffffffffffffffffffffffffffffffffffff), vd32
    0xd49: vd49(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xd6b: vd6b(0x40) = CONST 
    0xd6d: vd6d = MLOAD vd6b(0x40)
    0xd71: MSTORE vd6d, v2db
    0xd72: vd72(0x20) = CONST 
    0xd74: vd74 = ADD vd72(0x20), vd6d
    0xd78: vd78(0x40) = CONST 
    0xd7a: vd7a = MLOAD vd78(0x40)
    0xd7d: vd7d = SUB vd74, vd7a
    0xd7f: LOG3 vd7a, vd7d, vd49(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vd48, vd31
    0xd80: vd80(0x7) = CONST 
    0xd82: vd82(0x0) = CONST 
    0xd84: vd84 = ADDRESS 
    0xd85: vd85(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd9a: vd9a = AND vd85(0xffffffffffffffffffffffffffffffffffffffff), vd84
    0xd9b: vd9b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdb0: vdb0 = AND vd9b(0xffffffffffffffffffffffffffffffffffffffff), vd9a
    0xdb2: MSTORE vd82(0x0), vdb0
    0xdb3: vdb3(0x20) = CONST 
    0xdb5: vdb5(0x20) = ADD vdb3(0x20), vd82(0x0)
    0xdb8: MSTORE vdb5(0x20), vd80(0x7)
    0xdb9: vdb9(0x20) = CONST 
    0xdbb: vdbb(0x40) = ADD vdb9(0x20), vdb5(0x20)
    0xdbc: vdbc(0x0) = CONST 
    0xdbe: vdbe = SHA3 vdbc(0x0), vdbb(0x40)
    0xdbf: vdbf = SLOAD vdbe
    0xdc0: vdc0(0x6) = CONST 
    0xdc4: SSTORE vdc0(0x6), vdbf
    0xdc6: vdc6(0x1) = CONST 
    0xdce: JUMP v2ae(0x2eb)

    Begin block 0x2eb
    prev=[0xcd7], succ=[]
    =================================
    0x2ec: v2ec(0x40) = CONST 
    0x2ee: v2ee = MLOAD v2ec(0x40)
    0x2f1: v2f1 = ISZERO vdc6(0x1)
    0x2f2: v2f2 = ISZERO v2f1
    0x2f3: v2f3 = ISZERO v2f2
    0x2f4: v2f4 = ISZERO v2f3
    0x2f6: MSTORE v2ee, v2f4
    0x2f7: v2f7(0x20) = CONST 
    0x2f9: v2f9 = ADD v2f7(0x20), v2ee
    0x2fd: v2fd(0x40) = CONST 
    0x2ff: v2ff = MLOAD v2fd(0x40)
    0x302: v302 = SUB v2f9, v2ff
    0x304: RETURN v2ff, v302

}

function balanceOf(address)() public {
    Begin block 0x305
    prev=[], succ=[0x30d, 0x311]
    =================================
    0x306: v306 = CALLVALUE 
    0x308: v308 = ISZERO v306
    0x309: v309(0x311) = CONST 
    0x30c: JUMPI v309(0x311), v308

    Begin block 0x30d
    prev=[0x305], succ=[]
    =================================
    0x30d: v30d(0x0) = CONST 
    0x310: REVERT v30d(0x0), v30d(0x0)

    Begin block 0x311
    prev=[0x305], succ=[0xdcf]
    =================================
    0x313: v313(0x346) = CONST 
    0x316: v316(0x4) = CONST 
    0x319: v319 = CALLDATASIZE 
    0x31a: v31a = SUB v319, v316(0x4)
    0x31c: v31c = ADD v316(0x4), v31a
    0x320: v320 = CALLDATALOAD v316(0x4)
    0x321: v321(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x336: v336 = AND v321(0xffffffffffffffffffffffffffffffffffffffff), v320
    0x338: v338(0x20) = CONST 
    0x33a: v33a(0x24) = ADD v338(0x20), v316(0x4)
    0x342: v342(0xdcf) = CONST 
    0x345: JUMP v342(0xdcf)

    Begin block 0xdcf
    prev=[0x311], succ=[0x346]
    =================================
    0xdd0: vdd0(0x0) = CONST 
    0xdd2: vdd2(0x7) = CONST 
    0xdd4: vdd4(0x0) = CONST 
    0xdd7: vdd7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdec: vdec = AND vdd7(0xffffffffffffffffffffffffffffffffffffffff), v336
    0xded: vded(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe02: ve02 = AND vded(0xffffffffffffffffffffffffffffffffffffffff), vdec
    0xe04: MSTORE vdd4(0x0), ve02
    0xe05: ve05(0x20) = CONST 
    0xe07: ve07(0x20) = ADD ve05(0x20), vdd4(0x0)
    0xe0a: MSTORE ve07(0x20), vdd2(0x7)
    0xe0b: ve0b(0x20) = CONST 
    0xe0d: ve0d(0x40) = ADD ve0b(0x20), ve07(0x20)
    0xe0e: ve0e(0x0) = CONST 
    0xe10: ve10 = SHA3 ve0e(0x0), ve0d(0x40)
    0xe11: ve11 = SLOAD ve10
    0xe17: JUMP v313(0x346)

    Begin block 0x346
    prev=[0xdcf], succ=[]
    =================================
    0x347: v347(0x40) = CONST 
    0x349: v349 = MLOAD v347(0x40)
    0x34d: MSTORE v349, ve11
    0x34e: v34e(0x20) = CONST 
    0x350: v350 = ADD v34e(0x20), v349
    0x354: v354(0x40) = CONST 
    0x356: v356 = MLOAD v354(0x40)
    0x359: v359 = SUB v350, v356
    0x35b: RETURN v356, v359

}

function owner()() public {
    Begin block 0x35c
    prev=[], succ=[0x364, 0x368]
    =================================
    0x35d: v35d = CALLVALUE 
    0x35f: v35f = ISZERO v35d
    0x360: v360(0x368) = CONST 
    0x363: JUMPI v360(0x368), v35f

    Begin block 0x364
    prev=[0x35c], succ=[]
    =================================
    0x364: v364(0x0) = CONST 
    0x367: REVERT v364(0x0), v364(0x0)

    Begin block 0x368
    prev=[0x35c], succ=[0xe18]
    =================================
    0x36a: v36a(0x371) = CONST 
    0x36d: v36d(0xe18) = CONST 
    0x370: JUMP v36d(0xe18)

    Begin block 0xe18
    prev=[0x368], succ=[0x371]
    =================================
    0xe19: ve19(0x0) = CONST 
    0xe1d: ve1d = SLOAD ve19(0x0)
    0xe1f: ve1f(0x100) = CONST 
    0xe22: ve22(0x1) = EXP ve1f(0x100), ve19(0x0)
    0xe24: ve24 = DIV ve1d, ve22(0x1)
    0xe25: ve25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe3a: ve3a = AND ve25(0xffffffffffffffffffffffffffffffffffffffff), ve24
    0xe3c: JUMP v36a(0x371)

    Begin block 0x371
    prev=[0xe18], succ=[]
    =================================
    0x372: v372(0x40) = CONST 
    0x374: v374 = MLOAD v372(0x40)
    0x377: v377(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x38c: v38c = AND v377(0xffffffffffffffffffffffffffffffffffffffff), ve3a
    0x38d: v38d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a2: v3a2 = AND v38d(0xffffffffffffffffffffffffffffffffffffffff), v38c
    0x3a4: MSTORE v374, v3a2
    0x3a5: v3a5(0x20) = CONST 
    0x3a7: v3a7 = ADD v3a5(0x20), v374
    0x3ab: v3ab(0x40) = CONST 
    0x3ad: v3ad = MLOAD v3ab(0x40)
    0x3b0: v3b0 = SUB v3a7, v3ad
    0x3b2: RETURN v3ad, v3b0

}

function symbol()() public {
    Begin block 0x3b3
    prev=[], succ=[0x3bb, 0x3bf]
    =================================
    0x3b4: v3b4 = CALLVALUE 
    0x3b6: v3b6 = ISZERO v3b4
    0x3b7: v3b7(0x3bf) = CONST 
    0x3ba: JUMPI v3b7(0x3bf), v3b6

    Begin block 0x3bb
    prev=[0x3b3], succ=[]
    =================================
    0x3bb: v3bb(0x0) = CONST 
    0x3be: REVERT v3bb(0x0), v3bb(0x0)

    Begin block 0x3bf
    prev=[0x3b3], succ=[0x3c8]
    =================================
    0x3c1: v3c1(0x3c8) = CONST 
    0x3c4: v3c4(0xe3d) = CONST 
    0x3c7: v3c7_0, v3c7_1 = CALLPRIVATE v3c4(0xe3d), v3c1(0x3c8)

    Begin block 0x3c8
    prev=[0x3bf], succ=[0x3ed]
    =================================
    0x3c9: v3c9(0x40) = CONST 
    0x3cb: v3cb = MLOAD v3c9(0x40)
    0x3ce: v3ce(0x20) = CONST 
    0x3d0: v3d0 = ADD v3ce(0x20), v3cb
    0x3d3: v3d3 = SUB v3d0, v3cb
    0x3d5: MSTORE v3cb, v3d3
    0x3d9: v3d9 = MLOAD v3c7_0
    0x3db: MSTORE v3d0, v3d9
    0x3dc: v3dc(0x20) = CONST 
    0x3de: v3de = ADD v3dc(0x20), v3d0
    0x3e2: v3e2 = MLOAD v3c7_0
    0x3e4: v3e4(0x20) = CONST 
    0x3e6: v3e6 = ADD v3e4(0x20), v3c7_0
    0x3eb: v3eb(0x0) = CONST 
    0x3ab4: v3ab4(0x3ed) = CONST 
    0x3ad4: JUMP v3ab4(0x3ed)

    Begin block 0x3ed
    prev=[0x3c8, 0x3f6], succ=[0x3f6, 0x408]
    =================================
    0x3ed_0x0: v3ed_0 = PHI v3eb(0x0), v401
    0x3f0: v3f0 = LT v3ed_0, v3e2
    0x3f1: v3f1 = ISZERO v3f0
    0x3f2: v3f2(0x408) = CONST 
    0x3f5: JUMPI v3f2(0x408), v3f1

    Begin block 0x3f6
    prev=[0x3ed], succ=[0x3ed]
    =================================
    0x3f6_0x0: v3f6_0 = PHI v3eb(0x0), v401
    0x3f8: v3f8 = ADD v3e6, v3f6_0
    0x3f9: v3f9 = MLOAD v3f8
    0x3fc: v3fc = ADD v3de, v3f6_0
    0x3fd: MSTORE v3fc, v3f9
    0x3fe: v3fe(0x20) = CONST 
    0x401: v401 = ADD v3f6_0, v3fe(0x20)
    0x404: v404(0x3ed) = CONST 
    0x407: JUMP v404(0x3ed)

    Begin block 0x408
    prev=[0x3ed], succ=[0x41c, 0x435]
    =================================
    0x411: v411 = ADD v3e2, v3de
    0x413: v413(0x1f) = CONST 
    0x415: v415 = AND v413(0x1f), v3e2
    0x417: v417 = ISZERO v415
    0x418: v418(0x435) = CONST 
    0x41b: JUMPI v418(0x435), v417

    Begin block 0x41c
    prev=[0x408], succ=[0x435]
    =================================
    0x41e: v41e = SUB v411, v415
    0x420: v420 = MLOAD v41e
    0x421: v421(0x1) = CONST 
    0x424: v424(0x20) = CONST 
    0x426: v426 = SUB v424(0x20), v415
    0x427: v427(0x100) = CONST 
    0x42a: v42a = EXP v427(0x100), v426
    0x42b: v42b = SUB v42a, v421(0x1)
    0x42c: v42c = NOT v42b
    0x42d: v42d = AND v42c, v420
    0x42f: MSTORE v41e, v42d
    0x430: v430(0x20) = CONST 
    0x432: v432 = ADD v430(0x20), v41e
    0x44b4: v44b4(0x435) = CONST 
    0x44d4: JUMP v44b4(0x435)

    Begin block 0x435
    prev=[0x408, 0x41c], succ=[]
    =================================
    0x435_0x1: v435_1 = PHI v411, v432
    0x43b: v43b(0x40) = CONST 
    0x43d: v43d = MLOAD v43b(0x40)
    0x440: v440 = SUB v435_1, v43d
    0x442: RETURN v43d, v440

}

function transfer(address,uint256)() public {
    Begin block 0x443
    prev=[], succ=[0x44b, 0x44f]
    =================================
    0x444: v444 = CALLVALUE 
    0x446: v446 = ISZERO v444
    0x447: v447(0x44f) = CONST 
    0x44a: JUMPI v447(0x44f), v446

    Begin block 0x44b
    prev=[0x443], succ=[]
    =================================
    0x44b: v44b(0x0) = CONST 
    0x44e: REVERT v44b(0x0), v44b(0x0)

    Begin block 0x44f
    prev=[0x443], succ=[0xedb]
    =================================
    0x451: v451(0x48e) = CONST 
    0x454: v454(0x4) = CONST 
    0x457: v457 = CALLDATASIZE 
    0x458: v458 = SUB v457, v454(0x4)
    0x45a: v45a = ADD v454(0x4), v458
    0x45e: v45e = CALLDATALOAD v454(0x4)
    0x45f: v45f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x474: v474 = AND v45f(0xffffffffffffffffffffffffffffffffffffffff), v45e
    0x476: v476(0x20) = CONST 
    0x478: v478(0x24) = ADD v476(0x20), v454(0x4)
    0x47e: v47e = CALLDATALOAD v478(0x24)
    0x480: v480(0x20) = CONST 
    0x482: v482(0x44) = ADD v480(0x20), v478(0x24)
    0x48a: v48a(0xedb) = CONST 
    0x48d: JUMP v48a(0xedb)

    Begin block 0xedb
    prev=[0x44f], succ=[0xf14, 0xf18]
    =================================
    0xedc: vedc(0x0) = CONST 
    0xedf: vedf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef4: vef4(0x0) = AND vedf(0xffffffffffffffffffffffffffffffffffffffff), vedc(0x0)
    0xef6: vef6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf0b: vf0b = AND vef6(0xffffffffffffffffffffffffffffffffffffffff), v474
    0xf0c: vf0c = EQ vf0b, vef4(0x0)
    0xf0d: vf0d = ISZERO vf0c
    0xf0e: vf0e = ISZERO vf0d
    0xf0f: vf0f = ISZERO vf0e
    0xf10: vf10(0xf18) = CONST 
    0xf13: JUMPI vf10(0xf18), vf0f

    Begin block 0xf14
    prev=[0xedb], succ=[]
    =================================
    0xf14: vf14(0x0) = CONST 
    0xf17: REVERT vf14(0x0), vf14(0x0)

    Begin block 0xf18
    prev=[0xedb], succ=[0xf24, 0xf28]
    =================================
    0xf19: vf19(0x0) = CONST 
    0xf1c: vf1c = EQ v47e, vf19(0x0)
    0xf1d: vf1d = ISZERO vf1c
    0xf1e: vf1e = ISZERO vf1d
    0xf1f: vf1f = ISZERO vf1e
    0xf20: vf20(0xf28) = CONST 
    0xf23: JUMPI vf20(0xf28), vf1f

    Begin block 0xf24
    prev=[0xf18], succ=[]
    =================================
    0xf24: vf24(0x0) = CONST 
    0xf27: REVERT vf24(0x0), vf24(0x0)

    Begin block 0xf28
    prev=[0xf18], succ=[0xf72, 0xf76]
    =================================
    0xf29: vf29(0x7) = CONST 
    0xf2b: vf2b(0x0) = CONST 
    0xf2d: vf2d = CALLER 
    0xf2e: vf2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf43: vf43 = AND vf2e(0xffffffffffffffffffffffffffffffffffffffff), vf2d
    0xf44: vf44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf59: vf59 = AND vf44(0xffffffffffffffffffffffffffffffffffffffff), vf43
    0xf5b: MSTORE vf2b(0x0), vf59
    0xf5c: vf5c(0x20) = CONST 
    0xf5e: vf5e(0x20) = ADD vf5c(0x20), vf2b(0x0)
    0xf61: MSTORE vf5e(0x20), vf29(0x7)
    0xf62: vf62(0x20) = CONST 
    0xf64: vf64(0x40) = ADD vf62(0x20), vf5e(0x20)
    0xf65: vf65(0x0) = CONST 
    0xf67: vf67 = SHA3 vf65(0x0), vf64(0x40)
    0xf68: vf68 = SLOAD vf67
    0xf6a: vf6a = GT v47e, vf68
    0xf6b: vf6b = ISZERO vf6a
    0xf6c: vf6c = ISZERO vf6b
    0xf6d: vf6d = ISZERO vf6c
    0xf6e: vf6e(0xf76) = CONST 
    0xf71: JUMPI vf6e(0xf76), vf6d

    Begin block 0xf72
    prev=[0xf28], succ=[]
    =================================
    0xf72: vf72(0x0) = CONST 
    0xf75: REVERT vf72(0x0), vf72(0x0)

    Begin block 0xf76
    prev=[0xf28], succ=[0xfc8]
    =================================
    0xf77: vf77(0xfc8) = CONST 
    0xf7b: vf7b(0x7) = CONST 
    0xf7d: vf7d(0x0) = CONST 
    0xf7f: vf7f = CALLER 
    0xf80: vf80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf95: vf95 = AND vf80(0xffffffffffffffffffffffffffffffffffffffff), vf7f
    0xf96: vf96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfab: vfab = AND vf96(0xffffffffffffffffffffffffffffffffffffffff), vf95
    0xfad: MSTORE vf7d(0x0), vfab
    0xfae: vfae(0x20) = CONST 
    0xfb0: vfb0(0x20) = ADD vfae(0x20), vf7d(0x0)
    0xfb3: MSTORE vfb0(0x20), vf7b(0x7)
    0xfb4: vfb4(0x20) = CONST 
    0xfb6: vfb6(0x40) = ADD vfb4(0x20), vfb0(0x20)
    0xfb7: vfb7(0x0) = CONST 
    0xfb9: vfb9 = SHA3 vfb7(0x0), vfb6(0x40)
    0xfba: vfba = SLOAD vfb9
    0xfbb: vfbb(0x12f1) = CONST 
    0xfc1: vfc1(0xffffffff) = CONST 
    0xfc6: vfc6(0x12f1) = AND vfc1(0xffffffff), vfbb(0x12f1)
    0xfc7: vfc7_0 = CALLPRIVATE vfc6(0x12f1), v47e, vfba, vf77(0xfc8)

    Begin block 0xfc8
    prev=[0xf76], succ=[0x105d]
    =================================
    0xfc9: vfc9(0x7) = CONST 
    0xfcb: vfcb(0x0) = CONST 
    0xfcd: vfcd = CALLER 
    0xfce: vfce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe3: vfe3 = AND vfce(0xffffffffffffffffffffffffffffffffffffffff), vfcd
    0xfe4: vfe4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff9: vff9 = AND vfe4(0xffffffffffffffffffffffffffffffffffffffff), vfe3
    0xffb: MSTORE vfcb(0x0), vff9
    0xffc: vffc(0x20) = CONST 
    0xffe: vffe(0x20) = ADD vffc(0x20), vfcb(0x0)
    0x1001: MSTORE vffe(0x20), vfc9(0x7)
    0x1002: v1002(0x20) = CONST 
    0x1004: v1004(0x40) = ADD v1002(0x20), vffe(0x20)
    0x1005: v1005(0x0) = CONST 
    0x1007: v1007 = SHA3 v1005(0x0), v1004(0x40)
    0x100a: SSTORE v1007, vfc7_0
    0x100c: v100c(0x105d) = CONST 
    0x1010: v1010(0x7) = CONST 
    0x1012: v1012(0x0) = CONST 
    0x1015: v1015(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x102a: v102a = AND v1015(0xffffffffffffffffffffffffffffffffffffffff), v474
    0x102b: v102b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1040: v1040 = AND v102b(0xffffffffffffffffffffffffffffffffffffffff), v102a
    0x1042: MSTORE v1012(0x0), v1040
    0x1043: v1043(0x20) = CONST 
    0x1045: v1045(0x20) = ADD v1043(0x20), v1012(0x0)
    0x1048: MSTORE v1045(0x20), v1010(0x7)
    0x1049: v1049(0x20) = CONST 
    0x104b: v104b(0x40) = ADD v1049(0x20), v1045(0x20)
    0x104c: v104c(0x0) = CONST 
    0x104e: v104e = SHA3 v104c(0x0), v104b(0x40)
    0x104f: v104f = SLOAD v104e
    0x1050: v1050(0x130a) = CONST 
    0x1056: v1056(0xffffffff) = CONST 
    0x105b: v105b(0x130a) = AND v1056(0xffffffff), v1050(0x130a)
    0x105c: v105c_0 = CALLPRIVATE v105b(0x130a), v47e, v104f, v100c(0x105d)

    Begin block 0x105d
    prev=[0xfc8], succ=[0x48e]
    =================================
    0x105e: v105e(0x7) = CONST 
    0x1060: v1060(0x0) = CONST 
    0x1063: v1063(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1078: v1078 = AND v1063(0xffffffffffffffffffffffffffffffffffffffff), v474
    0x1079: v1079(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x108e: v108e = AND v1079(0xffffffffffffffffffffffffffffffffffffffff), v1078
    0x1090: MSTORE v1060(0x0), v108e
    0x1091: v1091(0x20) = CONST 
    0x1093: v1093(0x20) = ADD v1091(0x20), v1060(0x0)
    0x1096: MSTORE v1093(0x20), v105e(0x7)
    0x1097: v1097(0x20) = CONST 
    0x1099: v1099(0x40) = ADD v1097(0x20), v1093(0x20)
    0x109a: v109a(0x0) = CONST 
    0x109c: v109c = SHA3 v109a(0x0), v1099(0x40)
    0x109f: SSTORE v109c, v105c_0
    0x10a2: v10a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b7: v10b7 = AND v10a2(0xffffffffffffffffffffffffffffffffffffffff), v474
    0x10b8: v10b8 = CALLER 
    0x10b9: v10b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10ce: v10ce = AND v10b9(0xffffffffffffffffffffffffffffffffffffffff), v10b8
    0x10cf: v10cf(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x10f1: v10f1(0x40) = CONST 
    0x10f3: v10f3 = MLOAD v10f1(0x40)
    0x10f7: MSTORE v10f3, v47e
    0x10f8: v10f8(0x20) = CONST 
    0x10fa: v10fa = ADD v10f8(0x20), v10f3
    0x10fe: v10fe(0x40) = CONST 
    0x1100: v1100 = MLOAD v10fe(0x40)
    0x1103: v1103 = SUB v10fa, v1100
    0x1105: LOG3 v1100, v1103, v10cf(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v10ce, v10b7
    0x1106: v1106(0x1) = CONST 
    0x110e: JUMP v451(0x48e)

    Begin block 0x48e
    prev=[0x105d], succ=[]
    =================================
    0x48f: v48f(0x40) = CONST 
    0x491: v491 = MLOAD v48f(0x40)
    0x494: v494 = ISZERO v1106(0x1)
    0x495: v495 = ISZERO v494
    0x496: v496 = ISZERO v495
    0x497: v497 = ISZERO v496
    0x499: MSTORE v491, v497
    0x49a: v49a(0x20) = CONST 
    0x49c: v49c = ADD v49a(0x20), v491
    0x4a0: v4a0(0x40) = CONST 
    0x4a2: v4a2 = MLOAD v4a0(0x40)
    0x4a5: v4a5 = SUB v49c, v4a2
    0x4a7: RETURN v4a2, v4a5

}

function remainingSupply()() public {
    Begin block 0x4a8
    prev=[], succ=[0x4b0, 0x4b4]
    =================================
    0x4a9: v4a9 = CALLVALUE 
    0x4ab: v4ab = ISZERO v4a9
    0x4ac: v4ac(0x4b4) = CONST 
    0x4af: JUMPI v4ac(0x4b4), v4ab

    Begin block 0x4b0
    prev=[0x4a8], succ=[]
    =================================
    0x4b0: v4b0(0x0) = CONST 
    0x4b3: REVERT v4b0(0x0), v4b0(0x0)

    Begin block 0x4b4
    prev=[0x4a8], succ=[0x110f]
    =================================
    0x4b6: v4b6(0x4bd) = CONST 
    0x4b9: v4b9(0x110f) = CONST 
    0x4bc: JUMP v4b9(0x110f)

    Begin block 0x110f
    prev=[0x4b4], succ=[0x4bd]
    =================================
    0x1110: v1110(0x6) = CONST 
    0x1112: v1112 = SLOAD v1110(0x6)
    0x1114: JUMP v4b6(0x4bd)

    Begin block 0x4bd
    prev=[0x110f], succ=[]
    =================================
    0x4be: v4be(0x40) = CONST 
    0x4c0: v4c0 = MLOAD v4be(0x40)
    0x4c4: MSTORE v4c0, v1112
    0x4c5: v4c5(0x20) = CONST 
    0x4c7: v4c7 = ADD v4c5(0x20), v4c0
    0x4cb: v4cb(0x40) = CONST 
    0x4cd: v4cd = MLOAD v4cb(0x40)
    0x4d0: v4d0 = SUB v4c7, v4cd
    0x4d2: RETURN v4cd, v4d0

}

function allowance(address,address)() public {
    Begin block 0x4d3
    prev=[], succ=[0x4db, 0x4df]
    =================================
    0x4d4: v4d4 = CALLVALUE 
    0x4d6: v4d6 = ISZERO v4d4
    0x4d7: v4d7(0x4df) = CONST 
    0x4da: JUMPI v4d7(0x4df), v4d6

    Begin block 0x4db
    prev=[0x4d3], succ=[]
    =================================
    0x4db: v4db(0x0) = CONST 
    0x4de: REVERT v4db(0x0), v4db(0x0)

    Begin block 0x4df
    prev=[0x4d3], succ=[0x1115]
    =================================
    0x4e1: v4e1(0x534) = CONST 
    0x4e4: v4e4(0x4) = CONST 
    0x4e7: v4e7 = CALLDATASIZE 
    0x4e8: v4e8 = SUB v4e7, v4e4(0x4)
    0x4ea: v4ea = ADD v4e4(0x4), v4e8
    0x4ee: v4ee = CALLDATALOAD v4e4(0x4)
    0x4ef: v4ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x504: v504 = AND v4ef(0xffffffffffffffffffffffffffffffffffffffff), v4ee
    0x506: v506(0x20) = CONST 
    0x508: v508(0x24) = ADD v506(0x20), v4e4(0x4)
    0x50e: v50e = CALLDATALOAD v508(0x24)
    0x50f: v50f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x524: v524 = AND v50f(0xffffffffffffffffffffffffffffffffffffffff), v50e
    0x526: v526(0x20) = CONST 
    0x528: v528(0x44) = ADD v526(0x20), v508(0x24)
    0x530: v530(0x1115) = CONST 
    0x533: JUMP v530(0x1115)

    Begin block 0x1115
    prev=[0x4df], succ=[0x534]
    =================================
    0x1116: v1116(0x0) = CONST 
    0x1118: v1118(0x8) = CONST 
    0x111a: v111a(0x0) = CONST 
    0x111d: v111d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1132: v1132 = AND v111d(0xffffffffffffffffffffffffffffffffffffffff), v504
    0x1133: v1133(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1148: v1148 = AND v1133(0xffffffffffffffffffffffffffffffffffffffff), v1132
    0x114a: MSTORE v111a(0x0), v1148
    0x114b: v114b(0x20) = CONST 
    0x114d: v114d(0x20) = ADD v114b(0x20), v111a(0x0)
    0x1150: MSTORE v114d(0x20), v1118(0x8)
    0x1151: v1151(0x20) = CONST 
    0x1153: v1153(0x40) = ADD v1151(0x20), v114d(0x20)
    0x1154: v1154(0x0) = CONST 
    0x1156: v1156 = SHA3 v1154(0x0), v1153(0x40)
    0x1157: v1157(0x0) = CONST 
    0x115a: v115a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x116f: v116f = AND v115a(0xffffffffffffffffffffffffffffffffffffffff), v524
    0x1170: v1170(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1185: v1185 = AND v1170(0xffffffffffffffffffffffffffffffffffffffff), v116f
    0x1187: MSTORE v1157(0x0), v1185
    0x1188: v1188(0x20) = CONST 
    0x118a: v118a(0x20) = ADD v1188(0x20), v1157(0x0)
    0x118d: MSTORE v118a(0x20), v1156
    0x118e: v118e(0x20) = CONST 
    0x1190: v1190(0x40) = ADD v118e(0x20), v118a(0x20)
    0x1191: v1191(0x0) = CONST 
    0x1193: v1193 = SHA3 v1191(0x0), v1190(0x40)
    0x1194: v1194 = SLOAD v1193
    0x119b: JUMP v4e1(0x534)

    Begin block 0x534
    prev=[0x1115], succ=[]
    =================================
    0x535: v535(0x40) = CONST 
    0x537: v537 = MLOAD v535(0x40)
    0x53b: MSTORE v537, v1194
    0x53c: v53c(0x20) = CONST 
    0x53e: v53e = ADD v53c(0x20), v537
    0x542: v542(0x40) = CONST 
    0x544: v544 = MLOAD v542(0x40)
    0x547: v547 = SUB v53e, v544
    0x549: RETURN v544, v547

}

function transferOwnership(address)() public {
    Begin block 0x54a
    prev=[], succ=[0x552, 0x556]
    =================================
    0x54b: v54b = CALLVALUE 
    0x54d: v54d = ISZERO v54b
    0x54e: v54e(0x556) = CONST 
    0x551: JUMPI v54e(0x556), v54d

    Begin block 0x552
    prev=[0x54a], succ=[]
    =================================
    0x552: v552(0x0) = CONST 
    0x555: REVERT v552(0x0), v552(0x0)

    Begin block 0x556
    prev=[0x54a], succ=[0x119c]
    =================================
    0x558: v558(0x58b) = CONST 
    0x55b: v55b(0x4) = CONST 
    0x55e: v55e = CALLDATASIZE 
    0x55f: v55f = SUB v55e, v55b(0x4)
    0x561: v561 = ADD v55b(0x4), v55f
    0x565: v565 = CALLDATALOAD v55b(0x4)
    0x566: v566(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x57b: v57b = AND v566(0xffffffffffffffffffffffffffffffffffffffff), v565
    0x57d: v57d(0x20) = CONST 
    0x57f: v57f(0x24) = ADD v57d(0x20), v55b(0x4)
    0x587: v587(0x119c) = CONST 
    0x58a: JUMP v587(0x119c)

    Begin block 0x119c
    prev=[0x556], succ=[0x11f3, 0x11f7]
    =================================
    0x119d: v119d(0x0) = CONST 
    0x11a1: v11a1 = SLOAD v119d(0x0)
    0x11a3: v11a3(0x100) = CONST 
    0x11a6: v11a6(0x1) = EXP v11a3(0x100), v119d(0x0)
    0x11a8: v11a8 = DIV v11a1, v11a6(0x1)
    0x11a9: v11a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11be: v11be = AND v11a9(0xffffffffffffffffffffffffffffffffffffffff), v11a8
    0x11bf: v11bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11d4: v11d4 = AND v11bf(0xffffffffffffffffffffffffffffffffffffffff), v11be
    0x11d5: v11d5 = CALLER 
    0x11d6: v11d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11eb: v11eb = AND v11d6(0xffffffffffffffffffffffffffffffffffffffff), v11d5
    0x11ec: v11ec = EQ v11eb, v11d4
    0x11ed: v11ed = ISZERO v11ec
    0x11ee: v11ee = ISZERO v11ed
    0x11ef: v11ef(0x11f7) = CONST 
    0x11f2: JUMPI v11ef(0x11f7), v11ee

    Begin block 0x11f3
    prev=[0x119c], succ=[]
    =================================
    0x11f3: v11f3(0x0) = CONST 
    0x11f6: REVERT v11f3(0x0), v11f3(0x0)

    Begin block 0x11f7
    prev=[0x119c], succ=[0x122f, 0x1233]
    =================================
    0x11f8: v11f8(0x0) = CONST 
    0x11fa: v11fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x120f: v120f(0x0) = AND v11fa(0xffffffffffffffffffffffffffffffffffffffff), v11f8(0x0)
    0x1211: v1211(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1226: v1226 = AND v1211(0xffffffffffffffffffffffffffffffffffffffff), v57b
    0x1227: v1227 = EQ v1226, v120f(0x0)
    0x1228: v1228 = ISZERO v1227
    0x1229: v1229 = ISZERO v1228
    0x122a: v122a = ISZERO v1229
    0x122b: v122b(0x1233) = CONST 
    0x122e: JUMPI v122b(0x1233), v122a

    Begin block 0x122f
    prev=[0x11f7], succ=[]
    =================================
    0x122f: v122f(0x0) = CONST 
    0x1232: REVERT v122f(0x0), v122f(0x0)

    Begin block 0x1233
    prev=[0x11f7], succ=[0x58b]
    =================================
    0x1235: v1235(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x124a: v124a = AND v1235(0xffffffffffffffffffffffffffffffffffffffff), v57b
    0x124b: v124b(0x0) = CONST 
    0x124f: v124f = SLOAD v124b(0x0)
    0x1251: v1251(0x100) = CONST 
    0x1254: v1254(0x1) = EXP v1251(0x100), v124b(0x0)
    0x1256: v1256 = DIV v124f, v1254(0x1)
    0x1257: v1257(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x126c: v126c = AND v1257(0xffffffffffffffffffffffffffffffffffffffff), v1256
    0x126d: v126d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1282: v1282 = AND v126d(0xffffffffffffffffffffffffffffffffffffffff), v126c
    0x1283: v1283(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x12a4: v12a4(0x40) = CONST 
    0x12a6: v12a6 = MLOAD v12a4(0x40)
    0x12a7: v12a7(0x40) = CONST 
    0x12a9: v12a9 = MLOAD v12a7(0x40)
    0x12ac: v12ac = SUB v12a6, v12a9
    0x12ae: LOG3 v12a9, v12ac, v1283(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v1282, v124a
    0x12b0: v12b0(0x0) = CONST 
    0x12b3: v12b3(0x100) = CONST 
    0x12b6: v12b6(0x1) = EXP v12b3(0x100), v12b0(0x0)
    0x12b8: v12b8 = SLOAD v12b0(0x0)
    0x12ba: v12ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12cf: v12cf(0xffffffffffffffffffffffffffffffffffffffff) = MUL v12ba(0xffffffffffffffffffffffffffffffffffffffff), v12b6(0x1)
    0x12d0: v12d0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v12cf(0xffffffffffffffffffffffffffffffffffffffff)
    0x12d1: v12d1 = AND v12d0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v12b8
    0x12d4: v12d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12e9: v12e9 = AND v12d4(0xffffffffffffffffffffffffffffffffffffffff), v57b
    0x12ea: v12ea = MUL v12e9, v12b6(0x1)
    0x12eb: v12eb = OR v12ea, v12d1
    0x12ed: SSTORE v12b0(0x0), v12eb
    0x12f0: JUMP v558(0x58b)

    Begin block 0x58b
    prev=[0x1233], succ=[]
    =================================
    0x58c: STOP 

}

function 0x58d(v58darg0) private {
    Begin block 0x58d
    prev=[], succ=[0x5dd, 0xd9c8]
    =================================
    0x58e: v58e(0x2) = CONST 
    0x591: v591 = SLOAD v58e(0x2)
    0x592: v592(0x1) = CONST 
    0x595: v595(0x1) = CONST 
    0x597: v597 = AND v595(0x1), v591
    0x598: v598 = ISZERO v597
    0x599: v599(0x100) = CONST 
    0x59c: v59c = MUL v599(0x100), v598
    0x59d: v59d = SUB v59c, v592(0x1)
    0x59e: v59e = AND v59d, v591
    0x59f: v59f(0x2) = CONST 
    0x5a2: v5a2 = DIV v59e, v59f(0x2)
    0x5a4: v5a4(0x1f) = CONST 
    0x5a6: v5a6 = ADD v5a4(0x1f), v5a2
    0x5a7: v5a7(0x20) = CONST 
    0x5ab: v5ab = DIV v5a6, v5a7(0x20)
    0x5ac: v5ac = MUL v5ab, v5a7(0x20)
    0x5ad: v5ad(0x20) = CONST 
    0x5af: v5af = ADD v5ad(0x20), v5ac
    0x5b0: v5b0(0x40) = CONST 
    0x5b2: v5b2 = MLOAD v5b0(0x40)
    0x5b5: v5b5 = ADD v5b2, v5af
    0x5b6: v5b6(0x40) = CONST 
    0x5b8: MSTORE v5b6(0x40), v5b5
    0x5bf: MSTORE v5b2, v5a2
    0x5c0: v5c0(0x20) = CONST 
    0x5c2: v5c2 = ADD v5c0(0x20), v5b2
    0x5c5: v5c5 = SLOAD v58e(0x2)
    0x5c6: v5c6(0x1) = CONST 
    0x5c9: v5c9(0x1) = CONST 
    0x5cb: v5cb = AND v5c9(0x1), v5c5
    0x5cc: v5cc = ISZERO v5cb
    0x5cd: v5cd(0x100) = CONST 
    0x5d0: v5d0 = MUL v5cd(0x100), v5cc
    0x5d1: v5d1 = SUB v5d0, v5c6(0x1)
    0x5d2: v5d2 = AND v5d1, v5c5
    0x5d3: v5d3(0x2) = CONST 
    0x5d6: v5d6 = DIV v5d2, v5d3(0x2)
    0x5d8: v5d8 = ISZERO v5d6
    0x5d9: v5d9(0xd9c8) = CONST 
    0x5dc: JUMPI v5d9(0xd9c8), v5d8

    Begin block 0x5dd
    prev=[0x58d], succ=[0x5e5, 0x5f8]
    =================================
    0x5de: v5de(0x1f) = CONST 
    0x5e0: v5e0 = LT v5de(0x1f), v5d6
    0x5e1: v5e1(0x5f8) = CONST 
    0x5e4: JUMPI v5e1(0x5f8), v5e0

    Begin block 0x5e5
    prev=[0x5dd], succ=[0xd9ef]
    =================================
    0x5e5: v5e5(0x100) = CONST 
    0x5ea: v5ea = SLOAD v58e(0x2)
    0x5eb: v5eb = DIV v5ea, v5e5(0x100)
    0x5ec: v5ec = MUL v5eb, v5e5(0x100)
    0x5ee: MSTORE v5c2, v5ec
    0x5f0: v5f0(0x20) = CONST 
    0x5f2: v5f2 = ADD v5f0(0x20), v5c2
    0x5f4: v5f4(0xd9ef) = CONST 
    0x5f7: JUMP v5f4(0xd9ef)

    Begin block 0xd9ef
    prev=[0x5e5], succ=[]
    =================================
    0xd9f6: RETURNPRIVATE v58darg0, v5b2, v58darg0

    Begin block 0x5f8
    prev=[0x5dd], succ=[0x606]
    =================================
    0x5fa: v5fa = ADD v5c2, v5d6
    0x5fd: v5fd(0x0) = CONST 
    0x5ff: MSTORE v5fd(0x0), v58e(0x2)
    0x600: v600(0x20) = CONST 
    0x602: v602(0x0) = CONST 
    0x604: v604 = SHA3 v602(0x0), v600(0x20)
    0x4eb4: v4eb4(0x606) = CONST 
    0x4ed4: JUMP v4eb4(0x606)

    Begin block 0x606
    prev=[0x5f8, 0x606], succ=[0x606, 0x61a]
    =================================
    0x606_0x0: v606_0 = PHI v5c2, v612
    0x606_0x1: v606_1 = PHI v604, v60e
    0x608: v608 = SLOAD v606_1
    0x60a: MSTORE v606_0, v608
    0x60c: v60c(0x1) = CONST 
    0x60e: v60e = ADD v60c(0x1), v606_1
    0x610: v610(0x20) = CONST 
    0x612: v612 = ADD v610(0x20), v606_0
    0x615: v615 = GT v5fa, v612
    0x616: v616(0x606) = CONST 
    0x619: JUMPI v616(0x606), v615

    Begin block 0x61a
    prev=[0x606], succ=[0xda64]
    =================================
    0x61c: v61c = SUB v612, v5fa
    0x61d: v61d(0x1f) = CONST 
    0x61f: v61f = AND v61d(0x1f), v61c
    0x621: v621 = ADD v5fa, v61f
    0x58b4: v58b4(0xda64) = CONST 
    0x58d4: JUMP v58b4(0xda64)

    Begin block 0xda64
    prev=[0x61a], succ=[]
    =================================
    0xda6b: RETURNPRIVATE v58darg0, v5b2, v58darg0

    Begin block 0xd9c8
    prev=[0x58d], succ=[]
    =================================
    0xd9cf: RETURNPRIVATE v58darg0, v5b2, v58darg0

}

function fallback()() public {
    Begin block 0xc5
    prev=[], succ=[]
    =================================
    0xc6: vc6(0x0) = CONST 
    0xc9: REVERT vc6(0x0), vc6(0x0)

}

function name()() public {
    Begin block 0xca
    prev=[], succ=[0xd2, 0xd6]
    =================================
    0xcb: vcb = CALLVALUE 
    0xcd: vcd = ISZERO vcb
    0xce: vce(0xd6) = CONST 
    0xd1: JUMPI vce(0xd6), vcd

    Begin block 0xd2
    prev=[0xca], succ=[]
    =================================
    0xd2: vd2(0x0) = CONST 
    0xd5: REVERT vd2(0x0), vd2(0x0)

    Begin block 0xd6
    prev=[0xca], succ=[0xdf]
    =================================
    0xd8: vd8(0xdf) = CONST 
    0xdb: vdb(0x58d) = CONST 
    0xde: vde_0, vde_1 = CALLPRIVATE vdb(0x58d), vd8(0xdf)

    Begin block 0xdf
    prev=[0xd6], succ=[0x104]
    =================================
    0xe0: ve0(0x40) = CONST 
    0xe2: ve2 = MLOAD ve0(0x40)
    0xe5: ve5(0x20) = CONST 
    0xe7: ve7 = ADD ve5(0x20), ve2
    0xea: vea = SUB ve7, ve2
    0xec: MSTORE ve2, vea
    0xf0: vf0 = MLOAD vde_0
    0xf2: MSTORE ve7, vf0
    0xf3: vf3(0x20) = CONST 
    0xf5: vf5 = ADD vf3(0x20), ve7
    0xf9: vf9 = MLOAD vde_0
    0xfb: vfb(0x20) = CONST 
    0xfd: vfd = ADD vfb(0x20), vde_0
    0x102: v102(0x0) = CONST 
    0x26b4: v26b4(0x104) = CONST 
    0x26d4: JUMP v26b4(0x104)

    Begin block 0x104
    prev=[0xdf, 0x10d], succ=[0x10d, 0x11f]
    =================================
    0x104_0x0: v104_0 = PHI v102(0x0), v118
    0x107: v107 = LT v104_0, vf9
    0x108: v108 = ISZERO v107
    0x109: v109(0x11f) = CONST 
    0x10c: JUMPI v109(0x11f), v108

    Begin block 0x10d
    prev=[0x104], succ=[0x104]
    =================================
    0x10d_0x0: v10d_0 = PHI v102(0x0), v118
    0x10f: v10f = ADD vfd, v10d_0
    0x110: v110 = MLOAD v10f
    0x113: v113 = ADD vf5, v10d_0
    0x114: MSTORE v113, v110
    0x115: v115(0x20) = CONST 
    0x118: v118 = ADD v10d_0, v115(0x20)
    0x11b: v11b(0x104) = CONST 
    0x11e: JUMP v11b(0x104)

    Begin block 0x11f
    prev=[0x104], succ=[0x133, 0x14c]
    =================================
    0x128: v128 = ADD vf9, vf5
    0x12a: v12a(0x1f) = CONST 
    0x12c: v12c = AND v12a(0x1f), vf9
    0x12e: v12e = ISZERO v12c
    0x12f: v12f(0x14c) = CONST 
    0x132: JUMPI v12f(0x14c), v12e

    Begin block 0x133
    prev=[0x11f], succ=[0x14c]
    =================================
    0x135: v135 = SUB v128, v12c
    0x137: v137 = MLOAD v135
    0x138: v138(0x1) = CONST 
    0x13b: v13b(0x20) = CONST 
    0x13d: v13d = SUB v13b(0x20), v12c
    0x13e: v13e(0x100) = CONST 
    0x141: v141 = EXP v13e(0x100), v13d
    0x142: v142 = SUB v141, v138(0x1)
    0x143: v143 = NOT v142
    0x144: v144 = AND v143, v137
    0x146: MSTORE v135, v144
    0x147: v147(0x20) = CONST 
    0x149: v149 = ADD v147(0x20), v135
    0x30b4: v30b4(0x14c) = CONST 
    0x30d4: JUMP v30b4(0x14c)

    Begin block 0x14c
    prev=[0x11f, 0x133], succ=[]
    =================================
    0x14c_0x1: v14c_1 = PHI v128, v149
    0x152: v152(0x40) = CONST 
    0x154: v154 = MLOAD v152(0x40)
    0x157: v157 = SUB v14c_1, v154
    0x159: RETURN v154, v157

}

function 0xe3d(ve3darg0) private {
    Begin block 0xe3d
    prev=[], succ=[0xe8d, 0xda16]
    =================================
    0xe3e: ve3e(0x1) = CONST 
    0xe41: ve41 = SLOAD ve3e(0x1)
    0xe42: ve42(0x1) = CONST 
    0xe45: ve45(0x1) = CONST 
    0xe47: ve47 = AND ve45(0x1), ve41
    0xe48: ve48 = ISZERO ve47
    0xe49: ve49(0x100) = CONST 
    0xe4c: ve4c = MUL ve49(0x100), ve48
    0xe4d: ve4d = SUB ve4c, ve42(0x1)
    0xe4e: ve4e = AND ve4d, ve41
    0xe4f: ve4f(0x2) = CONST 
    0xe52: ve52 = DIV ve4e, ve4f(0x2)
    0xe54: ve54(0x1f) = CONST 
    0xe56: ve56 = ADD ve54(0x1f), ve52
    0xe57: ve57(0x20) = CONST 
    0xe5b: ve5b = DIV ve56, ve57(0x20)
    0xe5c: ve5c = MUL ve5b, ve57(0x20)
    0xe5d: ve5d(0x20) = CONST 
    0xe5f: ve5f = ADD ve5d(0x20), ve5c
    0xe60: ve60(0x40) = CONST 
    0xe62: ve62 = MLOAD ve60(0x40)
    0xe65: ve65 = ADD ve62, ve5f
    0xe66: ve66(0x40) = CONST 
    0xe68: MSTORE ve66(0x40), ve65
    0xe6f: MSTORE ve62, ve52
    0xe70: ve70(0x20) = CONST 
    0xe72: ve72 = ADD ve70(0x20), ve62
    0xe75: ve75 = SLOAD ve3e(0x1)
    0xe76: ve76(0x1) = CONST 
    0xe79: ve79(0x1) = CONST 
    0xe7b: ve7b = AND ve79(0x1), ve75
    0xe7c: ve7c = ISZERO ve7b
    0xe7d: ve7d(0x100) = CONST 
    0xe80: ve80 = MUL ve7d(0x100), ve7c
    0xe81: ve81 = SUB ve80, ve76(0x1)
    0xe82: ve82 = AND ve81, ve75
    0xe83: ve83(0x2) = CONST 
    0xe86: ve86 = DIV ve82, ve83(0x2)
    0xe88: ve88 = ISZERO ve86
    0xe89: ve89(0xda16) = CONST 
    0xe8c: JUMPI ve89(0xda16), ve88

    Begin block 0xe8d
    prev=[0xe3d], succ=[0xe95, 0xea8]
    =================================
    0xe8e: ve8e(0x1f) = CONST 
    0xe90: ve90 = LT ve8e(0x1f), ve86
    0xe91: ve91(0xea8) = CONST 
    0xe94: JUMPI ve91(0xea8), ve90

    Begin block 0xe95
    prev=[0xe8d], succ=[0xda3d]
    =================================
    0xe95: ve95(0x100) = CONST 
    0xe9a: ve9a = SLOAD ve3e(0x1)
    0xe9b: ve9b = DIV ve9a, ve95(0x100)
    0xe9c: ve9c = MUL ve9b, ve95(0x100)
    0xe9e: MSTORE ve72, ve9c
    0xea0: vea0(0x20) = CONST 
    0xea2: vea2 = ADD vea0(0x20), ve72
    0xea4: vea4(0xda3d) = CONST 
    0xea7: JUMP vea4(0xda3d)

    Begin block 0xda3d
    prev=[0xe95], succ=[]
    =================================
    0xda44: RETURNPRIVATE ve3darg0, ve62, ve3darg0

    Begin block 0xea8
    prev=[0xe8d], succ=[0xeb6]
    =================================
    0xeaa: veaa = ADD ve72, ve86
    0xead: vead(0x0) = CONST 
    0xeaf: MSTORE vead(0x0), ve3e(0x1)
    0xeb0: veb0(0x20) = CONST 
    0xeb2: veb2(0x0) = CONST 
    0xeb4: veb4 = SHA3 veb2(0x0), veb0(0x20)
    0x62b4: v62b4(0xeb6) = CONST 
    0x62d4: JUMP v62b4(0xeb6)

    Begin block 0xeb6
    prev=[0xea8, 0xeb6], succ=[0xeb6, 0xeca]
    =================================
    0xeb6_0x0: veb6_0 = PHI ve72, vec2
    0xeb6_0x1: veb6_1 = PHI veb4, vebe
    0xeb8: veb8 = SLOAD veb6_1
    0xeba: MSTORE veb6_0, veb8
    0xebc: vebc(0x1) = CONST 
    0xebe: vebe = ADD vebc(0x1), veb6_1
    0xec0: vec0(0x20) = CONST 
    0xec2: vec2 = ADD vec0(0x20), veb6_0
    0xec5: vec5 = GT veaa, vec2
    0xec6: vec6(0xeb6) = CONST 
    0xec9: JUMPI vec6(0xeb6), vec5

    Begin block 0xeca
    prev=[0xeb6], succ=[0xda8b]
    =================================
    0xecc: vecc = SUB vec2, veaa
    0xecd: vecd(0x1f) = CONST 
    0xecf: vecf = AND vecd(0x1f), vecc
    0xed1: ved1 = ADD veaa, vecf
    0x6cb4: v6cb4(0xda8b) = CONST 
    0x6cd4: JUMP v6cb4(0xda8b)

    Begin block 0xda8b
    prev=[0xeca], succ=[]
    =================================
    0xda92: RETURNPRIVATE ve3darg0, ve62, ve3darg0

    Begin block 0xda16
    prev=[0xe3d], succ=[]
    =================================
    0xda1d: RETURNPRIVATE ve3darg0, ve62, ve3darg0

}

