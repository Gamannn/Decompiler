// ---- Gigahorse recovered facts ----
// Contract: b05_contract_087
// Public functions (14):
//   airSwap()  [0x370099d4]
//   approveToken(address,uint256)  [0x22fc88b]
//   fallback()  [0x00000000]
//   getAvailableAmount(address[8],uint256[6],uint256,uint8,bytes32,bytes32)  [0x4102bf5c]
//   owner()  [0x8da5cb5b]
//   performBuy(address[8],uint256[6],uint256,uint256,uint8,bytes32,bytes32)  [0xbdd5be2f]
//   performSell(address[8],uint256[6],uint256,uint256,uint8,bytes32,bytes32)  [0x4981b3ca]
//   setTotle(address)  [0x2183e390]
//   totle()  [0xaeb89f14]
//   transferOwnership(address)  [0xf2fde38b]
//   validateOrder(address,uint256,address,address,uint256,address,uint256,uint256)  [0xc6dd5db5]
//   weth()  [0x3fc8cef3]
//   withdrawETH(uint256)  [0xf14210a6]
//   withdrawToken(address,uint256)  [0x9e281a98]
// Storage (4 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
// Access-guarded functions (3):
//   setTotle(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   withdrawToken(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xf5dc]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x69dc: v69dc(0xf5dc) = CONST 
    0x69fc: JUMPI v69dc(0xf5dc), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0xffdc]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x22fc88b) = CONST 
    0x3c: v3c = EQ v37(0x22fc88b), v35
    0x73dc: v73dc(0xffdc) = CONST 
    0x73fc: JUMPI v73dc(0xffdc), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x109dc]
    =================================
    0x42: v42(0x2183e390) = CONST 
    0x47: v47 = EQ v42(0x2183e390), v35
    0x7ddc: v7ddc(0x109dc) = CONST 
    0x7dfc: JUMPI v7ddc(0x109dc), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x113dc]
    =================================
    0x4d: v4d(0x370099d4) = CONST 
    0x52: v52 = EQ v4d(0x370099d4), v35
    0x87dc: v87dc(0x113dc) = CONST 
    0x87fc: JUMPI v87dc(0x113dc), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x11ddc]
    =================================
    0x58: v58(0x3fc8cef3) = CONST 
    0x5d: v5d = EQ v58(0x3fc8cef3), v35
    0x91dc: v91dc(0x11ddc) = CONST 
    0x91fc: JUMPI v91dc(0x11ddc), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x127dc]
    =================================
    0x63: v63(0x4102bf5c) = CONST 
    0x68: v68 = EQ v63(0x4102bf5c), v35
    0x9bdc: v9bdc(0x127dc) = CONST 
    0x9bfc: JUMPI v9bdc(0x127dc), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x131dc]
    =================================
    0x6e: v6e(0x4981b3ca) = CONST 
    0x73: v73 = EQ v6e(0x4981b3ca), v35
    0xa5dc: va5dc(0x131dc) = CONST 
    0xa5fc: JUMPI va5dc(0x131dc), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x13bdc]
    =================================
    0x79: v79(0x8da5cb5b) = CONST 
    0x7e: v7e = EQ v79(0x8da5cb5b), v35
    0xafdc: vafdc(0x13bdc) = CONST 
    0xaffc: JUMPI vafdc(0x13bdc), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x145dc]
    =================================
    0x84: v84(0x9e281a98) = CONST 
    0x89: v89 = EQ v84(0x9e281a98), v35
    0xb9dc: vb9dc(0x145dc) = CONST 
    0xb9fc: JUMPI vb9dc(0x145dc), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x14fdc]
    =================================
    0x8f: v8f(0xaeb89f14) = CONST 
    0x94: v94 = EQ v8f(0xaeb89f14), v35
    0xc3dc: vc3dc(0x14fdc) = CONST 
    0xc3fc: JUMPI vc3dc(0x14fdc), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x159dc]
    =================================
    0x9a: v9a(0xbdd5be2f) = CONST 
    0x9f: v9f = EQ v9a(0xbdd5be2f), v35
    0xcddc: vcddc(0x159dc) = CONST 
    0xcdfc: JUMPI vcddc(0x159dc), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x163dc]
    =================================
    0xa5: va5(0xc6dd5db5) = CONST 
    0xaa: vaa = EQ va5(0xc6dd5db5), v35
    0xd7dc: vd7dc(0x163dc) = CONST 
    0xd7fc: JUMPI vd7dc(0x163dc), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x16ddc]
    =================================
    0xb0: vb0(0xf14210a6) = CONST 
    0xb5: vb5 = EQ vb0(0xf14210a6), v35
    0xe1dc: ve1dc(0x16ddc) = CONST 
    0xe1fc: JUMPI ve1dc(0x16ddc), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xf5dc, 0x177dc]
    =================================
    0xbb: vbb(0xf2fde38b) = CONST 
    0xc0: vc0 = EQ vbb(0xf2fde38b), v35
    0xebdc: vebdc(0x177dc) = CONST 
    0xebfc: JUMPI vebdc(0x177dc), vc0

    Begin block 0xf5dc
    prev=[0x0, 0xba], succ=[]
    =================================
    0xf5fc: vf5fc(0xc5) = CONST 
    0xf61c: CALLPRIVATE vf5fc(0xc5)

    Begin block 0x177dc
    prev=[0xba], succ=[]
    =================================
    0x177fc: v177fc(0x548) = CONST 
    0x1781c: CALLPRIVATE v177fc(0x548)

    Begin block 0x16ddc
    prev=[0xaf], succ=[]
    =================================
    0x16dfc: v16dfc(0x50d) = CONST 
    0x16e1c: CALLPRIVATE v16dfc(0x50d)

    Begin block 0x163dc
    prev=[0xa4], succ=[]
    =================================
    0x163fc: v163fc(0x43b) = CONST 
    0x1641c: CALLPRIVATE v163fc(0x43b)

    Begin block 0x159dc
    prev=[0x99], succ=[]
    =================================
    0x159fc: v159fc(0x3d1) = CONST 
    0x15a1c: CALLPRIVATE v159fc(0x3d1)

    Begin block 0x14fdc
    prev=[0x8e], succ=[]
    =================================
    0x14ffc: v14ffc(0x37c) = CONST 
    0x1501c: CALLPRIVATE v14ffc(0x37c)

    Begin block 0x145dc
    prev=[0x83], succ=[]
    =================================
    0x145fc: v145fc(0x322) = CONST 
    0x1461c: CALLPRIVATE v145fc(0x322)

    Begin block 0x13bdc
    prev=[0x78], succ=[]
    =================================
    0x13bfc: v13bfc(0x2cd) = CONST 
    0x13c1c: CALLPRIVATE v13bfc(0x2cd)

    Begin block 0x131dc
    prev=[0x6d], succ=[]
    =================================
    0x131fc: v131fc(0x258) = CONST 
    0x1321c: CALLPRIVATE v131fc(0x258)

    Begin block 0x127dc
    prev=[0x62], succ=[]
    =================================
    0x127fc: v127fc(0x1ec) = CONST 
    0x1281c: CALLPRIVATE v127fc(0x1ec)

    Begin block 0x11ddc
    prev=[0x57], succ=[]
    =================================
    0x11dfc: v11dfc(0x197) = CONST 
    0x11e1c: CALLPRIVATE v11dfc(0x197)

    Begin block 0x113dc
    prev=[0x4c], succ=[]
    =================================
    0x113fc: v113fc(0x142) = CONST 
    0x1141c: CALLPRIVATE v113fc(0x142)

    Begin block 0x109dc
    prev=[0x41], succ=[]
    =================================
    0x109fc: v109fc(0x109) = CONST 
    0x10a1c: CALLPRIVATE v109fc(0x109)

    Begin block 0xffdc
    prev=[0xd], succ=[]
    =================================
    0xfffc: vfffc(0xc7) = CONST 
    0x1001c: CALLPRIVATE vfffc(0xc7)

}

function setTotle(address)() public {
    Begin block 0x109
    prev=[], succ=[0x110, 0x114]
    =================================
    0x10a: v10a = CALLVALUE 
    0x10b: v10b = ISZERO v10a
    0x10c: v10c(0x114) = CONST 
    0x10f: JUMPI v10c(0x114), v10b

    Begin block 0x110
    prev=[0x109], succ=[]
    =================================
    0x110: v110(0x0) = CONST 
    0x113: REVERT v110(0x0), v110(0x0)

    Begin block 0x114
    prev=[0x109], succ=[0x6c6]
    =================================
    0x115: v115(0x140) = CONST 
    0x118: v118(0x4) = CONST 
    0x11c: v11c = CALLDATALOAD v118(0x4)
    0x11d: v11d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x132: v132 = AND v11d(0xffffffffffffffffffffffffffffffffffffffff), v11c
    0x134: v134(0x20) = CONST 
    0x136: v136(0x24) = ADD v134(0x20), v118(0x4)
    0x13c: v13c(0x6c6) = CONST 
    0x13f: JUMP v13c(0x6c6)

    Begin block 0x6c6
    prev=[0x114], succ=[0x71d, 0x721]
    =================================
    0x6c7: v6c7(0x0) = CONST 
    0x6cb: v6cb = SLOAD v6c7(0x0)
    0x6cd: v6cd(0x100) = CONST 
    0x6d0: v6d0(0x1) = EXP v6cd(0x100), v6c7(0x0)
    0x6d2: v6d2 = DIV v6cb, v6d0(0x1)
    0x6d3: v6d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6e8: v6e8 = AND v6d3(0xffffffffffffffffffffffffffffffffffffffff), v6d2
    0x6e9: v6e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6fe: v6fe = AND v6e9(0xffffffffffffffffffffffffffffffffffffffff), v6e8
    0x6ff: v6ff = CALLER 
    0x700: v700(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x715: v715 = AND v700(0xffffffffffffffffffffffffffffffffffffffff), v6ff
    0x716: v716 = EQ v715, v6fe
    0x717: v717 = ISZERO v716
    0x718: v718 = ISZERO v717
    0x719: v719(0x721) = CONST 
    0x71c: JUMPI v719(0x721), v718

    Begin block 0x71d
    prev=[0x6c6], succ=[]
    =================================
    0x71d: v71d(0x0) = CONST 
    0x720: REVERT v71d(0x0), v71d(0x0)

    Begin block 0x721
    prev=[0x6c6], succ=[0x759, 0x75d]
    =================================
    0x722: v722(0x0) = CONST 
    0x724: v724(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x739: v739(0x0) = AND v724(0xffffffffffffffffffffffffffffffffffffffff), v722(0x0)
    0x73b: v73b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x750: v750 = AND v73b(0xffffffffffffffffffffffffffffffffffffffff), v132
    0x751: v751 = EQ v750, v739(0x0)
    0x752: v752 = ISZERO v751
    0x753: v753 = ISZERO v752
    0x754: v754 = ISZERO v753
    0x755: v755(0x75d) = CONST 
    0x758: JUMPI v755(0x75d), v754

    Begin block 0x759
    prev=[0x721], succ=[]
    =================================
    0x759: v759(0x0) = CONST 
    0x75c: REVERT v759(0x0), v759(0x0)

    Begin block 0x75d
    prev=[0x721], succ=[0x140]
    =================================
    0x75f: v75f(0x3) = CONST 
    0x761: v761(0x0) = CONST 
    0x763: v763(0x100) = CONST 
    0x766: v766(0x1) = EXP v763(0x100), v761(0x0)
    0x768: v768 = SLOAD v75f(0x3)
    0x76a: v76a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x77f: v77f(0xffffffffffffffffffffffffffffffffffffffff) = MUL v76a(0xffffffffffffffffffffffffffffffffffffffff), v766(0x1)
    0x780: v780(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v77f(0xffffffffffffffffffffffffffffffffffffffff)
    0x781: v781 = AND v780(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v768
    0x784: v784(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x799: v799 = AND v784(0xffffffffffffffffffffffffffffffffffffffff), v132
    0x79a: v79a = MUL v799, v766(0x1)
    0x79b: v79b = OR v79a, v781
    0x79d: SSTORE v75f(0x3), v79b
    0x7a0: JUMP v115(0x140)

    Begin block 0x140
    prev=[0x75d], succ=[]
    =================================
    0x141: STOP 

}

function airSwap()() public {
    Begin block 0x142
    prev=[], succ=[0x149, 0x14d]
    =================================
    0x143: v143 = CALLVALUE 
    0x144: v144 = ISZERO v143
    0x145: v145(0x14d) = CONST 
    0x148: JUMPI v145(0x14d), v144

    Begin block 0x149
    prev=[0x142], succ=[]
    =================================
    0x149: v149(0x0) = CONST 
    0x14c: REVERT v149(0x0), v149(0x0)

    Begin block 0x14d
    prev=[0x142], succ=[0x7a1]
    =================================
    0x14e: v14e(0x155) = CONST 
    0x151: v151(0x7a1) = CONST 
    0x154: JUMP v151(0x7a1)

    Begin block 0x7a1
    prev=[0x14d], succ=[0x155]
    =================================
    0x7a2: v7a2(0x1) = CONST 
    0x7a4: v7a4(0x0) = CONST 
    0x7a7: v7a7 = SLOAD v7a2(0x1)
    0x7a9: v7a9(0x100) = CONST 
    0x7ac: v7ac(0x1) = EXP v7a9(0x100), v7a4(0x0)
    0x7ae: v7ae = DIV v7a7, v7ac(0x1)
    0x7af: v7af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7c4: v7c4 = AND v7af(0xffffffffffffffffffffffffffffffffffffffff), v7ae
    0x7c6: JUMP v14e(0x155)

    Begin block 0x155
    prev=[0x7a1], succ=[]
    =================================
    0x156: v156(0x40) = CONST 
    0x158: v158 = MLOAD v156(0x40)
    0x15b: v15b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x170: v170 = AND v15b(0xffffffffffffffffffffffffffffffffffffffff), v7c4
    0x171: v171(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x186: v186 = AND v171(0xffffffffffffffffffffffffffffffffffffffff), v170
    0x188: MSTORE v158, v186
    0x189: v189(0x20) = CONST 
    0x18b: v18b = ADD v189(0x20), v158
    0x18f: v18f(0x40) = CONST 
    0x191: v191 = MLOAD v18f(0x40)
    0x194: v194 = SUB v18b, v191
    0x196: RETURN v191, v194

}

function weth()() public {
    Begin block 0x197
    prev=[], succ=[0x19e, 0x1a2]
    =================================
    0x198: v198 = CALLVALUE 
    0x199: v199 = ISZERO v198
    0x19a: v19a(0x1a2) = CONST 
    0x19d: JUMPI v19a(0x1a2), v199

    Begin block 0x19e
    prev=[0x197], succ=[]
    =================================
    0x19e: v19e(0x0) = CONST 
    0x1a1: REVERT v19e(0x0), v19e(0x0)

    Begin block 0x1a2
    prev=[0x197], succ=[0x7c7]
    =================================
    0x1a3: v1a3(0x1aa) = CONST 
    0x1a6: v1a6(0x7c7) = CONST 
    0x1a9: JUMP v1a6(0x7c7)

    Begin block 0x7c7
    prev=[0x1a2], succ=[0x1aa]
    =================================
    0x7c8: v7c8(0x2) = CONST 
    0x7ca: v7ca(0x0) = CONST 
    0x7cd: v7cd = SLOAD v7c8(0x2)
    0x7cf: v7cf(0x100) = CONST 
    0x7d2: v7d2(0x1) = EXP v7cf(0x100), v7ca(0x0)
    0x7d4: v7d4 = DIV v7cd, v7d2(0x1)
    0x7d5: v7d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ea: v7ea = AND v7d5(0xffffffffffffffffffffffffffffffffffffffff), v7d4
    0x7ec: JUMP v1a3(0x1aa)

    Begin block 0x1aa
    prev=[0x7c7], succ=[]
    =================================
    0x1ab: v1ab(0x40) = CONST 
    0x1ad: v1ad = MLOAD v1ab(0x40)
    0x1b0: v1b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c5: v1c5 = AND v1b0(0xffffffffffffffffffffffffffffffffffffffff), v7ea
    0x1c6: v1c6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1db: v1db = AND v1c6(0xffffffffffffffffffffffffffffffffffffffff), v1c5
    0x1dd: MSTORE v1ad, v1db
    0x1de: v1de(0x20) = CONST 
    0x1e0: v1e0 = ADD v1de(0x20), v1ad
    0x1e4: v1e4(0x40) = CONST 
    0x1e6: v1e6 = MLOAD v1e4(0x40)
    0x1e9: v1e9 = SUB v1e0, v1e6
    0x1eb: RETURN v1e6, v1e9

}

function getAvailableAmount(address[8],uint256[6],uint256,uint8,bytes32,bytes32)() public {
    Begin block 0x1ec
    prev=[], succ=[0x1f3, 0x1f7]
    =================================
    0x1ed: v1ed = CALLVALUE 
    0x1ee: v1ee = ISZERO v1ed
    0x1ef: v1ef(0x1f7) = CONST 
    0x1f2: JUMPI v1ef(0x1f7), v1ee

    Begin block 0x1f3
    prev=[0x1ec], succ=[]
    =================================
    0x1f3: v1f3(0x0) = CONST 
    0x1f6: REVERT v1f3(0x0), v1f3(0x0)

    Begin block 0x1f7
    prev=[0x1ec], succ=[0x7ed]
    =================================
    0x1f8: v1f8(0x242) = CONST 
    0x1fb: v1fb(0x4) = CONST 
    0x1ff: v1ff(0x100) = CONST 
    0x202: v202(0x104) = ADD v1ff(0x100), v1fb(0x4)
    0x207: v207(0xc0) = CONST 
    0x209: v209(0x1c4) = ADD v207(0xc0), v202(0x104)
    0x20e: v20e = CALLDATALOAD v209(0x1c4)
    0x210: v210(0x20) = CONST 
    0x212: v212(0x1e4) = ADD v210(0x20), v209(0x1c4)
    0x217: v217 = CALLDATALOAD v212(0x1e4)
    0x218: v218(0xff) = CONST 
    0x21a: v21a = AND v218(0xff), v217
    0x21c: v21c(0x20) = CONST 
    0x21e: v21e(0x204) = ADD v21c(0x20), v212(0x1e4)
    0x223: v223 = CALLDATALOAD v21e(0x204)
    0x224: v224(0x0) = CONST 
    0x226: v226(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v224(0x0)
    0x227: v227 = AND v226(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v223
    0x229: v229(0x20) = CONST 
    0x22b: v22b(0x224) = ADD v229(0x20), v21e(0x204)
    0x230: v230 = CALLDATALOAD v22b(0x224)
    0x231: v231(0x0) = CONST 
    0x233: v233(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v231(0x0)
    0x234: v234 = AND v233(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v230
    0x236: v236(0x20) = CONST 
    0x238: v238(0x244) = ADD v236(0x20), v22b(0x224)
    0x23e: v23e(0x7ed) = CONST 
    0x241: JUMP v23e(0x7ed)

    Begin block 0x7ed
    prev=[0x1f7], succ=[0x7fd, 0x7fe]
    =================================
    0x7ee: v7ee(0x0) = CONST 
    0x7f1: v7f1(0x1) = CONST 
    0x7f3: v7f3(0x6) = CONST 
    0x7f6: v7f6(0x1) = LT v7f1(0x1), v7f3(0x6)
    0x7f7: v7f7(0x0) = ISZERO v7f6(0x1)
    0x7f8: v7f8(0x1) = ISZERO v7f7(0x0)
    0x7f9: v7f9(0x7fe) = CONST 
    0x7fc: JUMPI v7f9(0x7fe), v7f8(0x1)

    Begin block 0x7fd
    prev=[0x7ed], succ=[]
    =================================
    0x7fd: THROW 

    Begin block 0x7fe
    prev=[0x7ed], succ=[0x242]
    =================================
    0x7ff: v7ff(0x20) = CONST 
    0x801: v801 = MUL v7ff(0x20), v7f1(0x1)
    0x802: v802 = ADD v801, v202(0x104)
    0x803: v803 = CALLDATALOAD v802
    0x80e: JUMP v1f8(0x242)

    Begin block 0x242
    prev=[0x7fe], succ=[]
    =================================
    0x243: v243(0x40) = CONST 
    0x245: v245 = MLOAD v243(0x40)
    0x249: MSTORE v245, v803
    0x24a: v24a(0x20) = CONST 
    0x24c: v24c = ADD v24a(0x20), v245
    0x250: v250(0x40) = CONST 
    0x252: v252 = MLOAD v250(0x40)
    0x255: v255 = SUB v24c, v252
    0x257: RETURN v252, v255

}

function performSell(address[8],uint256[6],uint256,uint256,uint8,bytes32,bytes32)() public {
    Begin block 0x258
    prev=[], succ=[0x25f, 0x263]
    =================================
    0x259: v259 = CALLVALUE 
    0x25a: v25a = ISZERO v259
    0x25b: v25b(0x263) = CONST 
    0x25e: JUMPI v25b(0x263), v25a

    Begin block 0x25f
    prev=[0x258], succ=[]
    =================================
    0x25f: v25f(0x0) = CONST 
    0x262: REVERT v25f(0x0), v25f(0x0)

    Begin block 0x263
    prev=[0x258], succ=[0x2b7]
    =================================
    0x264: v264(0x2b7) = CONST 
    0x267: v267(0x4) = CONST 
    0x26b: v26b(0x100) = CONST 
    0x26e: v26e(0x104) = ADD v26b(0x100), v267(0x4)
    0x273: v273(0xc0) = CONST 
    0x275: v275(0x1c4) = ADD v273(0xc0), v26e(0x104)
    0x27a: v27a = CALLDATALOAD v275(0x1c4)
    0x27c: v27c(0x20) = CONST 
    0x27e: v27e(0x1e4) = ADD v27c(0x20), v275(0x1c4)
    0x283: v283 = CALLDATALOAD v27e(0x1e4)
    0x285: v285(0x20) = CONST 
    0x287: v287(0x204) = ADD v285(0x20), v27e(0x1e4)
    0x28c: v28c = CALLDATALOAD v287(0x204)
    0x28d: v28d(0xff) = CONST 
    0x28f: v28f = AND v28d(0xff), v28c
    0x291: v291(0x20) = CONST 
    0x293: v293(0x224) = ADD v291(0x20), v287(0x204)
    0x298: v298 = CALLDATALOAD v293(0x224)
    0x299: v299(0x0) = CONST 
    0x29b: v29b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v299(0x0)
    0x29c: v29c = AND v29b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v298
    0x29e: v29e(0x20) = CONST 
    0x2a0: v2a0(0x244) = ADD v29e(0x20), v293(0x224)
    0x2a5: v2a5 = CALLDATALOAD v2a0(0x244)
    0x2a6: v2a6(0x0) = CONST 
    0x2a8: v2a8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v2a6(0x0)
    0x2a9: v2a9 = AND v2a8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v2a5
    0x2ab: v2ab(0x20) = CONST 
    0x2ad: v2ad(0x264) = ADD v2ab(0x20), v2a0(0x244)
    0x2b3: v2b3(0x80f) = CONST 
    0x2b6: v2b6_0 = CALLPRIVATE v2b3(0x80f), v2a9, v29c, v28f, v283, v27a, v26e(0x104), v267(0x4), v264(0x2b7)

    Begin block 0x2b7
    prev=[0x263], succ=[]
    =================================
    0x2b8: v2b8(0x40) = CONST 
    0x2ba: v2ba = MLOAD v2b8(0x40)
    0x2be: MSTORE v2ba, v2b6_0
    0x2bf: v2bf(0x20) = CONST 
    0x2c1: v2c1 = ADD v2bf(0x20), v2ba
    0x2c5: v2c5(0x40) = CONST 
    0x2c7: v2c7 = MLOAD v2c5(0x40)
    0x2ca: v2ca = SUB v2c1, v2c7
    0x2cc: RETURN v2c7, v2ca

}

function owner()() public {
    Begin block 0x2cd
    prev=[], succ=[0x2d4, 0x2d8]
    =================================
    0x2ce: v2ce = CALLVALUE 
    0x2cf: v2cf = ISZERO v2ce
    0x2d0: v2d0(0x2d8) = CONST 
    0x2d3: JUMPI v2d0(0x2d8), v2cf

    Begin block 0x2d4
    prev=[0x2cd], succ=[]
    =================================
    0x2d4: v2d4(0x0) = CONST 
    0x2d7: REVERT v2d4(0x0), v2d4(0x0)

    Begin block 0x2d8
    prev=[0x2cd], succ=[0x8d1]
    =================================
    0x2d9: v2d9(0x2e0) = CONST 
    0x2dc: v2dc(0x8d1) = CONST 
    0x2df: JUMP v2dc(0x8d1)

    Begin block 0x8d1
    prev=[0x2d8], succ=[0x2e0]
    =================================
    0x8d2: v8d2(0x0) = CONST 
    0x8d6: v8d6 = SLOAD v8d2(0x0)
    0x8d8: v8d8(0x100) = CONST 
    0x8db: v8db(0x1) = EXP v8d8(0x100), v8d2(0x0)
    0x8dd: v8dd = DIV v8d6, v8db(0x1)
    0x8de: v8de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f3: v8f3 = AND v8de(0xffffffffffffffffffffffffffffffffffffffff), v8dd
    0x8f5: JUMP v2d9(0x2e0)

    Begin block 0x2e0
    prev=[0x8d1], succ=[]
    =================================
    0x2e1: v2e1(0x40) = CONST 
    0x2e3: v2e3 = MLOAD v2e1(0x40)
    0x2e6: v2e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2fb: v2fb = AND v2e6(0xffffffffffffffffffffffffffffffffffffffff), v8f3
    0x2fc: v2fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x311: v311 = AND v2fc(0xffffffffffffffffffffffffffffffffffffffff), v2fb
    0x313: MSTORE v2e3, v311
    0x314: v314(0x20) = CONST 
    0x316: v316 = ADD v314(0x20), v2e3
    0x31a: v31a(0x40) = CONST 
    0x31c: v31c = MLOAD v31a(0x40)
    0x31f: v31f = SUB v316, v31c
    0x321: RETURN v31c, v31f

}

function withdrawToken(address,uint256)() public {
    Begin block 0x322
    prev=[], succ=[0x329, 0x32d]
    =================================
    0x323: v323 = CALLVALUE 
    0x324: v324 = ISZERO v323
    0x325: v325(0x32d) = CONST 
    0x328: JUMPI v325(0x32d), v324

    Begin block 0x329
    prev=[0x322], succ=[]
    =================================
    0x329: v329(0x0) = CONST 
    0x32c: REVERT v329(0x0), v329(0x0)

    Begin block 0x32d
    prev=[0x322], succ=[0x8f6]
    =================================
    0x32e: v32e(0x362) = CONST 
    0x331: v331(0x4) = CONST 
    0x335: v335 = CALLDATALOAD v331(0x4)
    0x336: v336(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x34b: v34b = AND v336(0xffffffffffffffffffffffffffffffffffffffff), v335
    0x34d: v34d(0x20) = CONST 
    0x34f: v34f(0x24) = ADD v34d(0x20), v331(0x4)
    0x354: v354 = CALLDATALOAD v34f(0x24)
    0x356: v356(0x20) = CONST 
    0x358: v358(0x44) = ADD v356(0x20), v34f(0x24)
    0x35e: v35e(0x8f6) = CONST 
    0x361: JUMP v35e(0x8f6)

    Begin block 0x8f6
    prev=[0x32d], succ=[0x94f, 0x953]
    =================================
    0x8f7: v8f7(0x0) = CONST 
    0x8fa: v8fa(0x0) = CONST 
    0x8fd: v8fd = SLOAD v8f7(0x0)
    0x8ff: v8ff(0x100) = CONST 
    0x902: v902(0x1) = EXP v8ff(0x100), v8fa(0x0)
    0x904: v904 = DIV v8fd, v902(0x1)
    0x905: v905(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x91a: v91a = AND v905(0xffffffffffffffffffffffffffffffffffffffff), v904
    0x91b: v91b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x930: v930 = AND v91b(0xffffffffffffffffffffffffffffffffffffffff), v91a
    0x931: v931 = CALLER 
    0x932: v932(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x947: v947 = AND v932(0xffffffffffffffffffffffffffffffffffffffff), v931
    0x948: v948 = EQ v947, v930
    0x949: v949 = ISZERO v948
    0x94a: v94a = ISZERO v949
    0x94b: v94b(0x953) = CONST 
    0x94e: JUMPI v94b(0x953), v94a

    Begin block 0x94f
    prev=[0x8f6], succ=[]
    =================================
    0x94f: v94f(0x0) = CONST 
    0x952: REVERT v94f(0x0), v94f(0x0)

    Begin block 0x953
    prev=[0x8f6], succ=[0xa12, 0xa16]
    =================================
    0x955: v955(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x96a: v96a = AND v955(0xffffffffffffffffffffffffffffffffffffffff), v34b
    0x96b: v96b(0xa9059cbb) = CONST 
    0x970: v970(0x0) = CONST 
    0x974: v974 = SLOAD v970(0x0)
    0x976: v976(0x100) = CONST 
    0x979: v979(0x1) = EXP v976(0x100), v970(0x0)
    0x97b: v97b = DIV v974, v979(0x1)
    0x97c: v97c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x991: v991 = AND v97c(0xffffffffffffffffffffffffffffffffffffffff), v97b
    0x993: v993(0x40) = CONST 
    0x995: v995 = MLOAD v993(0x40)
    0x997: v997(0xffffffff) = CONST 
    0x99c: v99c(0xa9059cbb) = AND v997(0xffffffff), v96b(0xa9059cbb)
    0x99d: v99d(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x9bb: v9bb(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v99d(0x100000000000000000000000000000000000000000000000000000000), v99c(0xa9059cbb)
    0x9bd: MSTORE v995, v9bb(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x9be: v9be(0x4) = CONST 
    0x9c0: v9c0 = ADD v9be(0x4), v995
    0x9c3: v9c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9d8: v9d8 = AND v9c3(0xffffffffffffffffffffffffffffffffffffffff), v991
    0x9d9: v9d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ee: v9ee = AND v9d9(0xffffffffffffffffffffffffffffffffffffffff), v9d8
    0x9f0: MSTORE v9c0, v9ee
    0x9f1: v9f1(0x20) = CONST 
    0x9f3: v9f3 = ADD v9f1(0x20), v9c0
    0x9f6: MSTORE v9f3, v354
    0x9f7: v9f7(0x20) = CONST 
    0x9f9: v9f9 = ADD v9f7(0x20), v9f3
    0x9fe: v9fe(0x20) = CONST 
    0xa00: va00(0x40) = CONST 
    0xa02: va02 = MLOAD va00(0x40)
    0xa05: va05 = SUB v9f9, va02
    0xa07: va07(0x0) = CONST 
    0xa0b: va0b = EXTCODESIZE v96a
    0xa0c: va0c = ISZERO va0b
    0xa0d: va0d = ISZERO va0c
    0xa0e: va0e(0xa16) = CONST 
    0xa11: JUMPI va0e(0xa16), va0d

    Begin block 0xa12
    prev=[0x953], succ=[]
    =================================
    0xa12: va12(0x0) = CONST 
    0xa15: REVERT va12(0x0), va12(0x0)

    Begin block 0xa16
    prev=[0x953], succ=[0xa1f, 0xa23]
    =================================
    0xa17: va17 = GAS 
    0xa18: va18 = CALL va17, v96a, va07(0x0), va02, va05, va02, v9fe(0x20)
    0xa19: va19 = ISZERO va18
    0xa1a: va1a = ISZERO va19
    0xa1b: va1b(0xa23) = CONST 
    0xa1e: JUMPI va1b(0xa23), va1a

    Begin block 0xa1f
    prev=[0xa16], succ=[]
    =================================
    0xa1f: va1f(0x0) = CONST 
    0xa22: REVERT va1f(0x0), va1f(0x0)

    Begin block 0xa23
    prev=[0xa16], succ=[0x362]
    =================================
    0xa27: va27(0x40) = CONST 
    0xa29: va29 = MLOAD va27(0x40)
    0xa2b: va2b = MLOAD va29
    0xa34: JUMP v32e(0x362)

    Begin block 0x362
    prev=[0xa23], succ=[]
    =================================
    0x363: v363(0x40) = CONST 
    0x365: v365 = MLOAD v363(0x40)
    0x368: v368 = ISZERO va2b
    0x369: v369 = ISZERO v368
    0x36a: v36a = ISZERO v369
    0x36b: v36b = ISZERO v36a
    0x36d: MSTORE v365, v36b
    0x36e: v36e(0x20) = CONST 
    0x370: v370 = ADD v36e(0x20), v365
    0x374: v374(0x40) = CONST 
    0x376: v376 = MLOAD v374(0x40)
    0x379: v379 = SUB v370, v376
    0x37b: RETURN v376, v379

}

function totle()() public {
    Begin block 0x37c
    prev=[], succ=[0x383, 0x387]
    =================================
    0x37d: v37d = CALLVALUE 
    0x37e: v37e = ISZERO v37d
    0x37f: v37f(0x387) = CONST 
    0x382: JUMPI v37f(0x387), v37e

    Begin block 0x383
    prev=[0x37c], succ=[]
    =================================
    0x383: v383(0x0) = CONST 
    0x386: REVERT v383(0x0), v383(0x0)

    Begin block 0x387
    prev=[0x37c], succ=[0xa35]
    =================================
    0x388: v388(0x38f) = CONST 
    0x38b: v38b(0xa35) = CONST 
    0x38e: JUMP v38b(0xa35)

    Begin block 0xa35
    prev=[0x387], succ=[0x38f]
    =================================
    0xa36: va36(0x3) = CONST 
    0xa38: va38(0x0) = CONST 
    0xa3b: va3b = SLOAD va36(0x3)
    0xa3d: va3d(0x100) = CONST 
    0xa40: va40(0x1) = EXP va3d(0x100), va38(0x0)
    0xa42: va42 = DIV va3b, va40(0x1)
    0xa43: va43(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa58: va58 = AND va43(0xffffffffffffffffffffffffffffffffffffffff), va42
    0xa5a: JUMP v388(0x38f)

    Begin block 0x38f
    prev=[0xa35], succ=[]
    =================================
    0x390: v390(0x40) = CONST 
    0x392: v392 = MLOAD v390(0x40)
    0x395: v395(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3aa: v3aa = AND v395(0xffffffffffffffffffffffffffffffffffffffff), va58
    0x3ab: v3ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c0: v3c0 = AND v3ab(0xffffffffffffffffffffffffffffffffffffffff), v3aa
    0x3c2: MSTORE v392, v3c0
    0x3c3: v3c3(0x20) = CONST 
    0x3c5: v3c5 = ADD v3c3(0x20), v392
    0x3c9: v3c9(0x40) = CONST 
    0x3cb: v3cb = MLOAD v3c9(0x40)
    0x3ce: v3ce = SUB v3c5, v3cb
    0x3d0: RETURN v3cb, v3ce

}

function performBuy(address[8],uint256[6],uint256,uint256,uint8,bytes32,bytes32)() public {
    Begin block 0x3d1
    prev=[], succ=[0x425]
    =================================
    0x3d2: v3d2(0x425) = CONST 
    0x3d5: v3d5(0x4) = CONST 
    0x3d9: v3d9(0x100) = CONST 
    0x3dc: v3dc(0x104) = ADD v3d9(0x100), v3d5(0x4)
    0x3e1: v3e1(0xc0) = CONST 
    0x3e3: v3e3(0x1c4) = ADD v3e1(0xc0), v3dc(0x104)
    0x3e8: v3e8 = CALLDATALOAD v3e3(0x1c4)
    0x3ea: v3ea(0x20) = CONST 
    0x3ec: v3ec(0x1e4) = ADD v3ea(0x20), v3e3(0x1c4)
    0x3f1: v3f1 = CALLDATALOAD v3ec(0x1e4)
    0x3f3: v3f3(0x20) = CONST 
    0x3f5: v3f5(0x204) = ADD v3f3(0x20), v3ec(0x1e4)
    0x3fa: v3fa = CALLDATALOAD v3f5(0x204)
    0x3fb: v3fb(0xff) = CONST 
    0x3fd: v3fd = AND v3fb(0xff), v3fa
    0x3ff: v3ff(0x20) = CONST 
    0x401: v401(0x224) = ADD v3ff(0x20), v3f5(0x204)
    0x406: v406 = CALLDATALOAD v401(0x224)
    0x407: v407(0x0) = CONST 
    0x409: v409(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v407(0x0)
    0x40a: v40a = AND v409(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v406
    0x40c: v40c(0x20) = CONST 
    0x40e: v40e(0x244) = ADD v40c(0x20), v401(0x224)
    0x413: v413 = CALLDATALOAD v40e(0x244)
    0x414: v414(0x0) = CONST 
    0x416: v416(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v414(0x0)
    0x417: v417 = AND v416(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v413
    0x419: v419(0x20) = CONST 
    0x41b: v41b(0x264) = ADD v419(0x20), v40e(0x244)
    0x421: v421(0xa5b) = CONST 
    0x424: v424_0 = CALLPRIVATE v421(0xa5b), v417, v40a, v3fd, v3f1, v3e8, v3dc(0x104), v3d5(0x4), v3d2(0x425)

    Begin block 0x425
    prev=[0x3d1], succ=[]
    =================================
    0x426: v426(0x40) = CONST 
    0x428: v428 = MLOAD v426(0x40)
    0x42c: MSTORE v428, v424_0
    0x42d: v42d(0x20) = CONST 
    0x42f: v42f = ADD v42d(0x20), v428
    0x433: v433(0x40) = CONST 
    0x435: v435 = MLOAD v433(0x40)
    0x438: v438 = SUB v42f, v435
    0x43a: RETURN v435, v438

}

function validateOrder(address,uint256,address,address,uint256,address,uint256,uint256)() public {
    Begin block 0x43b
    prev=[], succ=[0x442, 0x446]
    =================================
    0x43c: v43c = CALLVALUE 
    0x43d: v43d = ISZERO v43c
    0x43e: v43e(0x446) = CONST 
    0x441: JUMPI v43e(0x446), v43d

    Begin block 0x442
    prev=[0x43b], succ=[]
    =================================
    0x442: v442(0x0) = CONST 
    0x445: REVERT v442(0x0), v442(0x0)

    Begin block 0x446
    prev=[0x43b], succ=[0xb1d0x43b]
    =================================
    0x447: v447(0x4f3) = CONST 
    0x44a: v44a(0x4) = CONST 
    0x44e: v44e = CALLDATALOAD v44a(0x4)
    0x44f: v44f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x464: v464 = AND v44f(0xffffffffffffffffffffffffffffffffffffffff), v44e
    0x466: v466(0x20) = CONST 
    0x468: v468(0x24) = ADD v466(0x20), v44a(0x4)
    0x46d: v46d = CALLDATALOAD v468(0x24)
    0x46f: v46f(0x20) = CONST 
    0x471: v471(0x44) = ADD v46f(0x20), v468(0x24)
    0x476: v476 = CALLDATALOAD v471(0x44)
    0x477: v477(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x48c: v48c = AND v477(0xffffffffffffffffffffffffffffffffffffffff), v476
    0x48e: v48e(0x20) = CONST 
    0x490: v490(0x64) = ADD v48e(0x20), v471(0x44)
    0x495: v495 = CALLDATALOAD v490(0x64)
    0x496: v496(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ab: v4ab = AND v496(0xffffffffffffffffffffffffffffffffffffffff), v495
    0x4ad: v4ad(0x20) = CONST 
    0x4af: v4af(0x84) = ADD v4ad(0x20), v490(0x64)
    0x4b4: v4b4 = CALLDATALOAD v4af(0x84)
    0x4b6: v4b6(0x20) = CONST 
    0x4b8: v4b8(0xa4) = ADD v4b6(0x20), v4af(0x84)
    0x4bd: v4bd = CALLDATALOAD v4b8(0xa4)
    0x4be: v4be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d3: v4d3 = AND v4be(0xffffffffffffffffffffffffffffffffffffffff), v4bd
    0x4d5: v4d5(0x20) = CONST 
    0x4d7: v4d7(0xc4) = ADD v4d5(0x20), v4b8(0xa4)
    0x4dc: v4dc = CALLDATALOAD v4d7(0xc4)
    0x4de: v4de(0x20) = CONST 
    0x4e0: v4e0(0xe4) = ADD v4de(0x20), v4d7(0xc4)
    0x4e5: v4e5 = CALLDATALOAD v4e0(0xe4)
    0x4e7: v4e7(0x20) = CONST 
    0x4e9: v4e9(0x104) = ADD v4e7(0x20), v4e0(0xe4)
    0x4ef: v4ef(0xb1d) = CONST 
    0x4f2: JUMP v4ef(0xb1d)

    Begin block 0xb1d0x43b
    prev=[0x446], succ=[0xcf00x43b, 0xcf40x43b]
    =================================
    0xb1e0x43b: v43bb1e(0x0) = CONST 
    0xb290x43b: v43bb29(0x40) = CONST 
    0xb2b0x43b: v43bb2b = MLOAD v43bb29(0x40)
    0xb2e0x43b: v43bb2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb430x43b: v43bb43 = AND v43bb2e(0xffffffffffffffffffffffffffffffffffffffff), v464
    0xb440x43b: v43bb44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb590x43b: v43bb59 = AND v43bb44(0xffffffffffffffffffffffffffffffffffffffff), v43bb43
    0xb5a0x43b: v43bb5a(0x1000000000000000000000000) = CONST 
    0xb680x43b: v43bb68 = MUL v43bb5a(0x1000000000000000000000000), v43bb59
    0xb6a0x43b: MSTORE v43bb2b, v43bb68
    0xb6b0x43b: v43bb6b(0x14) = CONST 
    0xb6d0x43b: v43bb6d = ADD v43bb6b(0x14), v43bb2b
    0xb700x43b: MSTORE v43bb6d, v46d
    0xb710x43b: v43bb71(0x20) = CONST 
    0xb730x43b: v43bb73 = ADD v43bb71(0x20), v43bb6d
    0xb750x43b: v43bb75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8a0x43b: v43bb8a = AND v43bb75(0xffffffffffffffffffffffffffffffffffffffff), v48c
    0xb8b0x43b: v43bb8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba00x43b: v43bba0 = AND v43bb8b(0xffffffffffffffffffffffffffffffffffffffff), v43bb8a
    0xba10x43b: v43bba1(0x1000000000000000000000000) = CONST 
    0xbaf0x43b: v43bbaf = MUL v43bba1(0x1000000000000000000000000), v43bba0
    0xbb10x43b: MSTORE v43bb73, v43bbaf
    0xbb20x43b: v43bbb2(0x14) = CONST 
    0xbb40x43b: v43bbb4 = ADD v43bbb2(0x14), v43bb73
    0xbb60x43b: v43bbb6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbcb0x43b: v43bbcb = AND v43bbb6(0xffffffffffffffffffffffffffffffffffffffff), v4ab
    0xbcc0x43b: v43bbcc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe10x43b: v43bbe1 = AND v43bbcc(0xffffffffffffffffffffffffffffffffffffffff), v43bbcb
    0xbe20x43b: v43bbe2(0x1000000000000000000000000) = CONST 
    0xbf00x43b: v43bbf0 = MUL v43bbe2(0x1000000000000000000000000), v43bbe1
    0xbf20x43b: MSTORE v43bbb4, v43bbf0
    0xbf30x43b: v43bbf3(0x14) = CONST 
    0xbf50x43b: v43bbf5 = ADD v43bbf3(0x14), v43bbb4
    0xbf80x43b: MSTORE v43bbf5, v4b4
    0xbf90x43b: v43bbf9(0x20) = CONST 
    0xbfb0x43b: v43bbfb = ADD v43bbf9(0x20), v43bbf5
    0xbfd0x43b: v43bbfd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc120x43b: v43bc12 = AND v43bbfd(0xffffffffffffffffffffffffffffffffffffffff), v4d3
    0xc130x43b: v43bc13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc280x43b: v43bc28 = AND v43bc13(0xffffffffffffffffffffffffffffffffffffffff), v43bc12
    0xc290x43b: v43bc29(0x1000000000000000000000000) = CONST 
    0xc370x43b: v43bc37 = MUL v43bc29(0x1000000000000000000000000), v43bc28
    0xc390x43b: MSTORE v43bbfb, v43bc37
    0xc3a0x43b: v43bc3a(0x14) = CONST 
    0xc3c0x43b: v43bc3c = ADD v43bc3a(0x14), v43bbfb
    0xc3f0x43b: MSTORE v43bc3c, v4dc
    0xc400x43b: v43bc40(0x20) = CONST 
    0xc420x43b: v43bc42 = ADD v43bc40(0x20), v43bc3c
    0xc450x43b: MSTORE v43bc42, v4e5
    0xc460x43b: v43bc46(0x20) = CONST 
    0xc480x43b: v43bc48 = ADD v43bc46(0x20), v43bc42
    0xc530x43b: v43bc53(0x40) = CONST 
    0xc550x43b: v43bc55 = MLOAD v43bc53(0x40)
    0xc580x43b: v43bc58 = SUB v43bc48, v43bc55
    0xc5a0x43b: v43bc5a = SHA3 v43bc55, v43bc58
    0xc5d0x43b: v43bc5d(0x1) = CONST 
    0xc5f0x43b: v43bc5f(0x0) = CONST 
    0xc620x43b: v43bc62 = SLOAD v43bc5d(0x1)
    0xc640x43b: v43bc64(0x100) = CONST 
    0xc670x43b: v43bc67(0x1) = EXP v43bc64(0x100), v43bc5f(0x0)
    0xc690x43b: v43bc69 = DIV v43bc62, v43bc67(0x1)
    0xc6a0x43b: v43bc6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc7f0x43b: v43bc7f = AND v43bc6a(0xffffffffffffffffffffffffffffffffffffffff), v43bc69
    0xc800x43b: v43bc80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc950x43b: v43bc95 = AND v43bc80(0xffffffffffffffffffffffffffffffffffffffff), v43bc7f
    0xc960x43b: v43bc96(0x20158c44) = CONST 
    0xc9c0x43b: v43bc9c(0x40) = CONST 
    0xc9e0x43b: v43bc9e = MLOAD v43bc9c(0x40)
    0xca00x43b: v43bca0(0xffffffff) = CONST 
    0xca50x43b: v43bca5(0x20158c44) = AND v43bca0(0xffffffff), v43bc96(0x20158c44)
    0xca60x43b: v43bca6(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xcc40x43b: v43bcc4(0x20158c4400000000000000000000000000000000000000000000000000000000) = MUL v43bca6(0x100000000000000000000000000000000000000000000000000000000), v43bca5(0x20158c44)
    0xcc60x43b: MSTORE v43bc9e, v43bcc4(0x20158c4400000000000000000000000000000000000000000000000000000000)
    0xcc70x43b: v43bcc7(0x4) = CONST 
    0xcc90x43b: v43bcc9 = ADD v43bcc7(0x4), v43bc9e
    0xccc0x43b: v43bccc(0x0) = CONST 
    0xcce0x43b: v43bcce(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v43bccc(0x0)
    0xccf0x43b: v43bccf = AND v43bcce(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v43bc5a
    0xcd00x43b: v43bcd0(0x0) = CONST 
    0xcd20x43b: v43bcd2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v43bcd0(0x0)
    0xcd30x43b: v43bcd3 = AND v43bcd2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v43bccf
    0xcd50x43b: MSTORE v43bcc9, v43bcd3
    0xcd60x43b: v43bcd6(0x20) = CONST 
    0xcd80x43b: v43bcd8 = ADD v43bcd6(0x20), v43bcc9
    0xcdc0x43b: v43bcdc(0x20) = CONST 
    0xcde0x43b: v43bcde(0x40) = CONST 
    0xce00x43b: v43bce0 = MLOAD v43bcde(0x40)
    0xce30x43b: v43bce3 = SUB v43bcd8, v43bce0
    0xce50x43b: v43bce5(0x0) = CONST 
    0xce90x43b: v43bce9 = EXTCODESIZE v43bc95
    0xcea0x43b: v43bcea = ISZERO v43bce9
    0xceb0x43b: v43bceb = ISZERO v43bcea
    0xcec0x43b: v43bcec(0xcf4) = CONST 
    0xcef0x43b: JUMPI v43bcec(0xcf4), v43bceb

    Begin block 0xcf00x43b
    prev=[0xb1d0x43b], succ=[]
    =================================
    0xcf00x43b: v43bcf0(0x0) = CONST 
    0xcf30x43b: REVERT v43bcf0(0x0), v43bcf0(0x0)

    Begin block 0xcf40x43b
    prev=[0xb1d0x43b], succ=[0xd010x43b, 0xcfd0x43b]
    =================================
    0xcf50x43b: v43bcf5 = GAS 
    0xcf60x43b: v43bcf6 = CALL v43bcf5, v43bc95, v43bce5(0x0), v43bce0, v43bce3, v43bce0, v43bcdc(0x20)
    0xcf70x43b: v43bcf7 = ISZERO v43bcf6
    0xcf80x43b: v43bcf8 = ISZERO v43bcf7
    0xcf90x43b: v43bcf9(0xd01) = CONST 
    0xcfc0x43b: JUMPI v43bcf9(0xd01), v43bcf8

    Begin block 0xd010x43b
    prev=[0xcf40x43b], succ=[0x4f3]
    =================================
    0xd050x43b: v43bd05(0x40) = CONST 
    0xd070x43b: v43bd07 = MLOAD v43bd05(0x40)
    0xd090x43b: v43bd09 = MLOAD v43bd07
    0xd190x43b: JUMP v447(0x4f3)

    Begin block 0x4f3
    prev=[0xd010x43b], succ=[]
    =================================
    0x4f4: v4f4(0x40) = CONST 
    0x4f6: v4f6 = MLOAD v4f4(0x40)
    0x4f9: v4f9 = ISZERO v43bd09
    0x4fa: v4fa = ISZERO v4f9
    0x4fb: v4fb = ISZERO v4fa
    0x4fc: v4fc = ISZERO v4fb
    0x4fe: MSTORE v4f6, v4fc
    0x4ff: v4ff(0x20) = CONST 
    0x501: v501 = ADD v4ff(0x20), v4f6
    0x505: v505(0x40) = CONST 
    0x507: v507 = MLOAD v505(0x40)
    0x50a: v50a = SUB v501, v507
    0x50c: RETURN v507, v50a

    Begin block 0xcfd0x43b
    prev=[0xcf40x43b], succ=[]
    =================================
    0xcfd0x43b: v43bcfd(0x0) = CONST 
    0xd000x43b: REVERT v43bcfd(0x0), v43bcfd(0x0)

}

function withdrawETH(uint256)() public {
    Begin block 0x50d
    prev=[], succ=[0x514, 0x518]
    =================================
    0x50e: v50e = CALLVALUE 
    0x50f: v50f = ISZERO v50e
    0x510: v510(0x518) = CONST 
    0x513: JUMPI v510(0x518), v50f

    Begin block 0x514
    prev=[0x50d], succ=[]
    =================================
    0x514: v514(0x0) = CONST 
    0x517: REVERT v514(0x0), v514(0x0)

    Begin block 0x518
    prev=[0x50d], succ=[0x52e]
    =================================
    0x519: v519(0x52e) = CONST 
    0x51c: v51c(0x4) = CONST 
    0x520: v520 = CALLDATALOAD v51c(0x4)
    0x522: v522(0x20) = CONST 
    0x524: v524(0x24) = ADD v522(0x20), v51c(0x4)
    0x52a: v52a(0xd1a) = CONST 
    0x52d: v52d_0 = CALLPRIVATE v52a(0xd1a), v520, v519(0x52e)

    Begin block 0x52e
    prev=[0x518], succ=[]
    =================================
    0x52f: v52f(0x40) = CONST 
    0x531: v531 = MLOAD v52f(0x40)
    0x534: v534 = ISZERO v52d_0
    0x535: v535 = ISZERO v534
    0x536: v536 = ISZERO v535
    0x537: v537 = ISZERO v536
    0x539: MSTORE v531, v537
    0x53a: v53a(0x20) = CONST 
    0x53c: v53c = ADD v53a(0x20), v531
    0x540: v540(0x40) = CONST 
    0x542: v542 = MLOAD v540(0x40)
    0x545: v545 = SUB v53c, v542
    0x547: RETURN v542, v545

}

function transferOwnership(address)() public {
    Begin block 0x548
    prev=[], succ=[0x54f, 0x553]
    =================================
    0x549: v549 = CALLVALUE 
    0x54a: v54a = ISZERO v549
    0x54b: v54b(0x553) = CONST 
    0x54e: JUMPI v54b(0x553), v54a

    Begin block 0x54f
    prev=[0x548], succ=[]
    =================================
    0x54f: v54f(0x0) = CONST 
    0x552: REVERT v54f(0x0), v54f(0x0)

    Begin block 0x553
    prev=[0x548], succ=[0xddd]
    =================================
    0x554: v554(0x57f) = CONST 
    0x557: v557(0x4) = CONST 
    0x55b: v55b = CALLDATALOAD v557(0x4)
    0x55c: v55c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x571: v571 = AND v55c(0xffffffffffffffffffffffffffffffffffffffff), v55b
    0x573: v573(0x20) = CONST 
    0x575: v575(0x24) = ADD v573(0x20), v557(0x4)
    0x57b: v57b(0xddd) = CONST 
    0x57e: JUMP v57b(0xddd)

    Begin block 0xddd
    prev=[0x553], succ=[0xe34, 0xe38]
    =================================
    0xdde: vdde(0x0) = CONST 
    0xde2: vde2 = SLOAD vdde(0x0)
    0xde4: vde4(0x100) = CONST 
    0xde7: vde7(0x1) = EXP vde4(0x100), vdde(0x0)
    0xde9: vde9 = DIV vde2, vde7(0x1)
    0xdea: vdea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdff: vdff = AND vdea(0xffffffffffffffffffffffffffffffffffffffff), vde9
    0xe00: ve00(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe15: ve15 = AND ve00(0xffffffffffffffffffffffffffffffffffffffff), vdff
    0xe16: ve16 = CALLER 
    0xe17: ve17(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe2c: ve2c = AND ve17(0xffffffffffffffffffffffffffffffffffffffff), ve16
    0xe2d: ve2d = EQ ve2c, ve15
    0xe2e: ve2e = ISZERO ve2d
    0xe2f: ve2f = ISZERO ve2e
    0xe30: ve30(0xe38) = CONST 
    0xe33: JUMPI ve30(0xe38), ve2f

    Begin block 0xe34
    prev=[0xddd], succ=[]
    =================================
    0xe34: ve34(0x0) = CONST 
    0xe37: REVERT ve34(0x0), ve34(0x0)

    Begin block 0xe38
    prev=[0xddd], succ=[0xe70, 0xe74]
    =================================
    0xe39: ve39(0x0) = CONST 
    0xe3b: ve3b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe50: ve50(0x0) = AND ve3b(0xffffffffffffffffffffffffffffffffffffffff), ve39(0x0)
    0xe52: ve52(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe67: ve67 = AND ve52(0xffffffffffffffffffffffffffffffffffffffff), v571
    0xe68: ve68 = EQ ve67, ve50(0x0)
    0xe69: ve69 = ISZERO ve68
    0xe6a: ve6a = ISZERO ve69
    0xe6b: ve6b = ISZERO ve6a
    0xe6c: ve6c(0xe74) = CONST 
    0xe6f: JUMPI ve6c(0xe74), ve6b

    Begin block 0xe70
    prev=[0xe38], succ=[]
    =================================
    0xe70: ve70(0x0) = CONST 
    0xe73: REVERT ve70(0x0), ve70(0x0)

    Begin block 0xe74
    prev=[0xe38], succ=[0x57f]
    =================================
    0xe76: ve76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe8b: ve8b = AND ve76(0xffffffffffffffffffffffffffffffffffffffff), v571
    0xe8c: ve8c(0x0) = CONST 
    0xe90: ve90 = SLOAD ve8c(0x0)
    0xe92: ve92(0x100) = CONST 
    0xe95: ve95(0x1) = EXP ve92(0x100), ve8c(0x0)
    0xe97: ve97 = DIV ve90, ve95(0x1)
    0xe98: ve98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xead: vead = AND ve98(0xffffffffffffffffffffffffffffffffffffffff), ve97
    0xeae: veae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec3: vec3 = AND veae(0xffffffffffffffffffffffffffffffffffffffff), vead
    0xec4: vec4(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xee5: vee5(0x40) = CONST 
    0xee7: vee7 = MLOAD vee5(0x40)
    0xee8: vee8(0x40) = CONST 
    0xeea: veea = MLOAD vee8(0x40)
    0xeed: veed = SUB vee7, veea
    0xeef: LOG3 veea, veed, vec4(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), vec3, ve8b
    0xef1: vef1(0x0) = CONST 
    0xef4: vef4(0x100) = CONST 
    0xef7: vef7(0x1) = EXP vef4(0x100), vef1(0x0)
    0xef9: vef9 = SLOAD vef1(0x0)
    0xefb: vefb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf10: vf10(0xffffffffffffffffffffffffffffffffffffffff) = MUL vefb(0xffffffffffffffffffffffffffffffffffffffff), vef7(0x1)
    0xf11: vf11(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vf10(0xffffffffffffffffffffffffffffffffffffffff)
    0xf12: vf12 = AND vf11(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vef9
    0xf15: vf15(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf2a: vf2a = AND vf15(0xffffffffffffffffffffffffffffffffffffffff), v571
    0xf2b: vf2b = MUL vf2a, vef7(0x1)
    0xf2c: vf2c = OR vf2b, vf12
    0xf2e: SSTORE vef1(0x0), vf2c
    0xf31: JUMP v554(0x57f)

    Begin block 0x57f
    prev=[0xe74], succ=[]
    =================================
    0x580: STOP 

}

function 0x581(v581arg0, v581arg1, v581arg2) private {
    Begin block 0x581
    prev=[], succ=[0x5d8, 0x5dc]
    =================================
    0x582: v582(0x0) = CONST 
    0x586: v586 = SLOAD v582(0x0)
    0x588: v588(0x100) = CONST 
    0x58b: v58b(0x1) = EXP v588(0x100), v582(0x0)
    0x58d: v58d = DIV v586, v58b(0x1)
    0x58e: v58e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5a3: v5a3 = AND v58e(0xffffffffffffffffffffffffffffffffffffffff), v58d
    0x5a4: v5a4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b9: v5b9 = AND v5a4(0xffffffffffffffffffffffffffffffffffffffff), v5a3
    0x5ba: v5ba = CALLER 
    0x5bb: v5bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d0: v5d0 = AND v5bb(0xffffffffffffffffffffffffffffffffffffffff), v5ba
    0x5d1: v5d1 = EQ v5d0, v5b9
    0x5d2: v5d2 = ISZERO v5d1
    0x5d3: v5d3 = ISZERO v5d2
    0x5d4: v5d4(0x5dc) = CONST 
    0x5d7: JUMPI v5d4(0x5dc), v5d3

    Begin block 0x5d8
    prev=[0x581], succ=[]
    =================================
    0x5d8: v5d8(0x0) = CONST 
    0x5db: REVERT v5d8(0x0), v5d8(0x0)

    Begin block 0x5dc
    prev=[0x581], succ=[0x69c, 0x6a0]
    =================================
    0x5de: v5de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5f3: v5f3 = AND v5de(0xffffffffffffffffffffffffffffffffffffffff), v581arg1
    0x5f4: v5f4(0x95ea7b3) = CONST 
    0x5f9: v5f9(0x1) = CONST 
    0x5fb: v5fb(0x0) = CONST 
    0x5fe: v5fe = SLOAD v5f9(0x1)
    0x600: v600(0x100) = CONST 
    0x603: v603(0x1) = EXP v600(0x100), v5fb(0x0)
    0x605: v605 = DIV v5fe, v603(0x1)
    0x606: v606(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x61b: v61b = AND v606(0xffffffffffffffffffffffffffffffffffffffff), v605
    0x61d: v61d(0x40) = CONST 
    0x61f: v61f = MLOAD v61d(0x40)
    0x621: v621(0xffffffff) = CONST 
    0x626: v626(0x95ea7b3) = AND v621(0xffffffff), v5f4(0x95ea7b3)
    0x627: v627(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x645: v645(0x95ea7b300000000000000000000000000000000000000000000000000000000) = MUL v627(0x100000000000000000000000000000000000000000000000000000000), v626(0x95ea7b3)
    0x647: MSTORE v61f, v645(0x95ea7b300000000000000000000000000000000000000000000000000000000)
    0x648: v648(0x4) = CONST 
    0x64a: v64a = ADD v648(0x4), v61f
    0x64d: v64d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x662: v662 = AND v64d(0xffffffffffffffffffffffffffffffffffffffff), v61b
    0x663: v663(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x678: v678 = AND v663(0xffffffffffffffffffffffffffffffffffffffff), v662
    0x67a: MSTORE v64a, v678
    0x67b: v67b(0x20) = CONST 
    0x67d: v67d = ADD v67b(0x20), v64a
    0x680: MSTORE v67d, v581arg0
    0x681: v681(0x20) = CONST 
    0x683: v683 = ADD v681(0x20), v67d
    0x688: v688(0x20) = CONST 
    0x68a: v68a(0x40) = CONST 
    0x68c: v68c = MLOAD v68a(0x40)
    0x68f: v68f = SUB v683, v68c
    0x691: v691(0x0) = CONST 
    0x695: v695 = EXTCODESIZE v5f3
    0x696: v696 = ISZERO v695
    0x697: v697 = ISZERO v696
    0x698: v698(0x6a0) = CONST 
    0x69b: JUMPI v698(0x6a0), v697

    Begin block 0x69c
    prev=[0x5dc], succ=[]
    =================================
    0x69c: v69c(0x0) = CONST 
    0x69f: REVERT v69c(0x0), v69c(0x0)

    Begin block 0x6a0
    prev=[0x5dc], succ=[0x6a9, 0x6ad]
    =================================
    0x6a1: v6a1 = GAS 
    0x6a2: v6a2 = CALL v6a1, v5f3, v691(0x0), v68c, v68f, v68c, v688(0x20)
    0x6a3: v6a3 = ISZERO v6a2
    0x6a4: v6a4 = ISZERO v6a3
    0x6a5: v6a5(0x6ad) = CONST 
    0x6a8: JUMPI v6a5(0x6ad), v6a4

    Begin block 0x6a9
    prev=[0x6a0], succ=[]
    =================================
    0x6a9: v6a9(0x0) = CONST 
    0x6ac: REVERT v6a9(0x0), v6a9(0x0)

    Begin block 0x6ad
    prev=[0x6a0], succ=[0x6be, 0x6c2]
    =================================
    0x6b1: v6b1(0x40) = CONST 
    0x6b3: v6b3 = MLOAD v6b1(0x40)
    0x6b5: v6b5 = MLOAD v6b3
    0x6b8: v6b8 = ISZERO v6b5
    0x6b9: v6b9 = ISZERO v6b8
    0x6ba: v6ba(0x6c2) = CONST 
    0x6bd: JUMPI v6ba(0x6c2), v6b9

    Begin block 0x6be
    prev=[0x6ad], succ=[]
    =================================
    0x6be: v6be(0x0) = CONST 
    0x6c1: REVERT v6be(0x0), v6be(0x0)

    Begin block 0x6c2
    prev=[0x6ad], succ=[]
    =================================
    0x6c5: RETURNPRIVATE v581arg2

}

function 0x80f(v80farg0, v80farg1, v80farg2, v80farg3, v80farg4, v80farg5, v80farg6, v80farg7) private {
    Begin block 0x80f
    prev=[], succ=[0x869, 0x86d]
    =================================
    0x810: v810(0x0) = CONST 
    0x812: v812(0x3) = CONST 
    0x814: v814(0x0) = CONST 
    0x817: v817 = SLOAD v812(0x3)
    0x819: v819(0x100) = CONST 
    0x81c: v81c(0x1) = EXP v819(0x100), v814(0x0)
    0x81e: v81e = DIV v817, v81c(0x1)
    0x81f: v81f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x834: v834 = AND v81f(0xffffffffffffffffffffffffffffffffffffffff), v81e
    0x835: v835(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x84a: v84a = AND v835(0xffffffffffffffffffffffffffffffffffffffff), v834
    0x84b: v84b = CALLER 
    0x84c: v84c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x861: v861 = AND v84c(0xffffffffffffffffffffffffffffffffffffffff), v84b
    0x862: v862 = EQ v861, v84a
    0x863: v863 = ISZERO v862
    0x864: v864 = ISZERO v863
    0x865: v865(0x86d) = CONST 
    0x868: JUMPI v865(0x86d), v864

    Begin block 0x869
    prev=[0x80f], succ=[]
    =================================
    0x869: v869(0x0) = CONST 
    0x86c: REVERT v869(0x0), v869(0x0)

    Begin block 0x86d
    prev=[0x80f], succ=[0xf32]
    =================================
    0x86e: v86e(0x8c4) = CONST 
    0x872: v872(0x8) = CONST 
    0x875: v875(0x20) = CONST 
    0x877: v877(0x100) = MUL v875(0x20), v872(0x8)
    0x878: v878(0x40) = CONST 
    0x87a: v87a = MLOAD v878(0x40)
    0x87d: v87d = ADD v87a, v877(0x100)
    0x87e: v87e(0x40) = CONST 
    0x880: MSTORE v87e(0x40), v87d
    0x886: v886(0x8) = CONST 
    0x888: v888(0x20) = CONST 
    0x88a: v88a(0x100) = MUL v888(0x20), v886(0x8)
    0x88e: CALLDATACOPY v87a, v80farg6, v88a(0x100)
    0x890: v890 = ADD v87a, v88a(0x100)
    0x898: v898(0x6) = CONST 
    0x89b: v89b(0x20) = CONST 
    0x89d: v89d(0xc0) = MUL v89b(0x20), v898(0x6)
    0x89e: v89e(0x40) = CONST 
    0x8a0: v8a0 = MLOAD v89e(0x40)
    0x8a3: v8a3 = ADD v8a0, v89d(0xc0)
    0x8a4: v8a4(0x40) = CONST 
    0x8a6: MSTORE v8a4(0x40), v8a3
    0x8ac: v8ac(0x6) = CONST 
    0x8ae: v8ae(0x20) = CONST 
    0x8b0: v8b0(0xc0) = MUL v8ae(0x20), v8ac(0x6)
    0x8b4: CALLDATACOPY v8a0, v80farg5, v8b0(0xc0)
    0x8b6: v8b6 = ADD v8a0, v8b0(0xc0)
    0x8c0: v8c0(0xf32) = CONST 
    0x8c3: JUMP v8c0(0xf32)

    Begin block 0xf32
    prev=[0x86d], succ=[0xf8d, 0xf8e]
    =================================
    0xf33: vf33(0x0) = CONST 
    0xf36: vf36(0x3) = CONST 
    0xf38: vf38(0x0) = CONST 
    0xf3b: vf3b = SLOAD vf36(0x3)
    0xf3d: vf3d(0x100) = CONST 
    0xf40: vf40(0x1) = EXP vf3d(0x100), vf38(0x0)
    0xf42: vf42 = DIV vf3b, vf40(0x1)
    0xf43: vf43(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf58: vf58 = AND vf43(0xffffffffffffffffffffffffffffffffffffffff), vf42
    0xf59: vf59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf6e: vf6e = AND vf59(0xffffffffffffffffffffffffffffffffffffffff), vf58
    0xf6f: vf6f = CALLER 
    0xf70: vf70(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf85: vf85 = AND vf70(0xffffffffffffffffffffffffffffffffffffffff), vf6f
    0xf86: vf86 = EQ vf85, vf6e
    0xf87: vf87 = ISZERO vf86
    0xf88: vf88 = ISZERO vf87
    0xf89: vf89(0xf8e) = CONST 
    0xf8c: JUMPI vf89(0xf8e), vf88

    Begin block 0xf8d
    prev=[0xf32], succ=[]
    =================================
    0xf8d: THROW 

    Begin block 0xf8e
    prev=[0xf32], succ=[0xfd5, 0xfd6]
    =================================
    0xf8f: vf8f(0x2) = CONST 
    0xf91: vf91(0x0) = CONST 
    0xf94: vf94 = SLOAD vf8f(0x2)
    0xf96: vf96(0x100) = CONST 
    0xf99: vf99(0x1) = EXP vf96(0x100), vf91(0x0)
    0xf9b: vf9b = DIV vf94, vf99(0x1)
    0xf9c: vf9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfb1: vfb1 = AND vf9c(0xffffffffffffffffffffffffffffffffffffffff), vf9b
    0xfb2: vfb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc7: vfc7 = AND vfb2(0xffffffffffffffffffffffffffffffffffffffff), vfb1
    0xfc9: vfc9(0x1) = CONST 
    0xfcb: vfcb(0x8) = CONST 
    0xfce: vfce(0x1) = LT vfc9(0x1), vfcb(0x8)
    0xfcf: vfcf(0x0) = ISZERO vfce(0x1)
    0xfd0: vfd0(0x1) = ISZERO vfcf(0x0)
    0xfd1: vfd1(0xfd6) = CONST 
    0xfd4: JUMPI vfd1(0xfd6), vfd0(0x1)

    Begin block 0xfd5
    prev=[0xf8e], succ=[]
    =================================
    0xfd5: THROW 

    Begin block 0xfd6
    prev=[0xf8e], succ=[0xff9, 0xffd]
    =================================
    0xfd7: vfd7(0x20) = CONST 
    0xfd9: vfd9 = MUL vfd7(0x20), vfc9(0x1)
    0xfda: vfda = ADD vfd9, v87a
    0xfdb: vfdb = MLOAD vfda
    0xfdc: vfdc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff1: vff1 = AND vfdc(0xffffffffffffffffffffffffffffffffffffffff), vfdb
    0xff2: vff2 = EQ vff1, vfc7
    0xff3: vff3 = ISZERO vff2
    0xff4: vff4 = ISZERO vff3
    0xff5: vff5(0xffd) = CONST 
    0xff8: JUMPI vff5(0xffd), vff4

    Begin block 0xff9
    prev=[0xfd6], succ=[]
    =================================
    0xff9: vff9(0x0) = CONST 
    0xffc: REVERT vff9(0x0), vff9(0x0)

    Begin block 0xffd
    prev=[0xfd6], succ=[0x100b, 0x100c]
    =================================
    0xfff: vfff(0x1) = CONST 
    0x1001: v1001(0x6) = CONST 
    0x1004: v1004(0x1) = LT vfff(0x1), v1001(0x6)
    0x1005: v1005(0x0) = ISZERO v1004(0x1)
    0x1006: v1006(0x1) = ISZERO v1005(0x0)
    0x1007: v1007(0x100c) = CONST 
    0x100a: JUMPI v1007(0x100c), v1006(0x1)

    Begin block 0x100b
    prev=[0xffd], succ=[]
    =================================
    0x100b: THROW 

    Begin block 0x100c
    prev=[0xffd], succ=[0x1023, 0x1024]
    =================================
    0x100d: v100d(0x20) = CONST 
    0x100f: v100f = MUL v100d(0x20), vfff(0x1)
    0x1010: v1010 = ADD v100f, v8a0
    0x1011: v1011 = MLOAD v1010
    0x1014: v1014(0x0) = CONST 
    0x1017: v1017(0x3) = CONST 
    0x1019: v1019(0x8) = CONST 
    0x101c: v101c(0x1) = LT v1017(0x3), v1019(0x8)
    0x101d: v101d(0x0) = ISZERO v101c(0x1)
    0x101e: v101e(0x1) = ISZERO v101d(0x0)
    0x101f: v101f(0x1024) = CONST 
    0x1022: JUMPI v101f(0x1024), v101e(0x1)

    Begin block 0x1023
    prev=[0x100c], succ=[]
    =================================
    0x1023: THROW 

    Begin block 0x1024
    prev=[0x100c], succ=[0x1114, 0x1118]
    =================================
    0x1025: v1025(0x20) = CONST 
    0x1027: v1027 = MUL v1025(0x20), v1017(0x3)
    0x1028: v1028 = ADD v1027, v87a
    0x1029: v1029 = MLOAD v1028
    0x102a: v102a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x103f: v103f = AND v102a(0xffffffffffffffffffffffffffffffffffffffff), v1029
    0x1040: v1040(0xdd62ed3e) = CONST 
    0x1045: v1045 = ADDRESS 
    0x1046: v1046(0x1) = CONST 
    0x1048: v1048(0x0) = CONST 
    0x104b: v104b = SLOAD v1046(0x1)
    0x104d: v104d(0x100) = CONST 
    0x1050: v1050(0x1) = EXP v104d(0x100), v1048(0x0)
    0x1052: v1052 = DIV v104b, v1050(0x1)
    0x1053: v1053(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1068: v1068 = AND v1053(0xffffffffffffffffffffffffffffffffffffffff), v1052
    0x1069: v1069(0x40) = CONST 
    0x106b: v106b = MLOAD v1069(0x40)
    0x106d: v106d(0xffffffff) = CONST 
    0x1072: v1072(0xdd62ed3e) = AND v106d(0xffffffff), v1040(0xdd62ed3e)
    0x1073: v1073(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1091: v1091(0xdd62ed3e00000000000000000000000000000000000000000000000000000000) = MUL v1073(0x100000000000000000000000000000000000000000000000000000000), v1072(0xdd62ed3e)
    0x1093: MSTORE v106b, v1091(0xdd62ed3e00000000000000000000000000000000000000000000000000000000)
    0x1094: v1094(0x4) = CONST 
    0x1096: v1096 = ADD v1094(0x4), v106b
    0x1099: v1099(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10ae: v10ae = AND v1099(0xffffffffffffffffffffffffffffffffffffffff), v1045
    0x10af: v10af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10c4: v10c4 = AND v10af(0xffffffffffffffffffffffffffffffffffffffff), v10ae
    0x10c6: MSTORE v1096, v10c4
    0x10c7: v10c7(0x20) = CONST 
    0x10c9: v10c9 = ADD v10c7(0x20), v1096
    0x10cb: v10cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10e0: v10e0 = AND v10cb(0xffffffffffffffffffffffffffffffffffffffff), v1068
    0x10e1: v10e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f6: v10f6 = AND v10e1(0xffffffffffffffffffffffffffffffffffffffff), v10e0
    0x10f8: MSTORE v10c9, v10f6
    0x10f9: v10f9(0x20) = CONST 
    0x10fb: v10fb = ADD v10f9(0x20), v10c9
    0x1100: v1100(0x20) = CONST 
    0x1102: v1102(0x40) = CONST 
    0x1104: v1104 = MLOAD v1102(0x40)
    0x1107: v1107 = SUB v10fb, v1104
    0x1109: v1109(0x0) = CONST 
    0x110d: v110d = EXTCODESIZE v103f
    0x110e: v110e = ISZERO v110d
    0x110f: v110f = ISZERO v110e
    0x1110: v1110(0x1118) = CONST 
    0x1113: JUMPI v1110(0x1118), v110f

    Begin block 0x1114
    prev=[0x1024], succ=[]
    =================================
    0x1114: v1114(0x0) = CONST 
    0x1117: REVERT v1114(0x0), v1114(0x0)

    Begin block 0x1118
    prev=[0x1024], succ=[0x1121, 0x1125]
    =================================
    0x1119: v1119 = GAS 
    0x111a: v111a = CALL v1119, v103f, v1109(0x0), v1104, v1107, v1104, v1100(0x20)
    0x111b: v111b = ISZERO v111a
    0x111c: v111c = ISZERO v111b
    0x111d: v111d(0x1125) = CONST 
    0x1120: JUMPI v111d(0x1125), v111c

    Begin block 0x1121
    prev=[0x1118], succ=[]
    =================================
    0x1121: v1121(0x0) = CONST 
    0x1124: REVERT v1121(0x0), v1121(0x0)

    Begin block 0x1125
    prev=[0x1118], succ=[0x1136, 0x124f]
    =================================
    0x1129: v1129(0x40) = CONST 
    0x112b: v112b = MLOAD v1129(0x40)
    0x112d: v112d = MLOAD v112b
    0x1130: v1130 = EQ v112d, v1014(0x0)
    0x1131: v1131 = ISZERO v1130
    0x1132: v1132(0x124f) = CONST 
    0x1135: JUMPI v1132(0x124f), v1131

    Begin block 0x1136
    prev=[0x1125], succ=[0x1143, 0x1144]
    =================================
    0x1137: v1137(0x3) = CONST 
    0x1139: v1139(0x8) = CONST 
    0x113c: v113c(0x1) = LT v1137(0x3), v1139(0x8)
    0x113d: v113d(0x0) = ISZERO v113c(0x1)
    0x113e: v113e(0x1) = ISZERO v113d(0x0)
    0x113f: v113f(0x1144) = CONST 
    0x1142: JUMPI v113f(0x1144), v113e(0x1)

    Begin block 0x1143
    prev=[0x1136], succ=[]
    =================================
    0x1143: THROW 

    Begin block 0x1144
    prev=[0x1136], succ=[0x1228, 0x122c]
    =================================
    0x1145: v1145(0x20) = CONST 
    0x1147: v1147 = MUL v1145(0x20), v1137(0x3)
    0x1148: v1148 = ADD v1147, v87a
    0x1149: v1149 = MLOAD v1148
    0x114a: v114a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x115f: v115f = AND v114a(0xffffffffffffffffffffffffffffffffffffffff), v1149
    0x1160: v1160(0x95ea7b3) = CONST 
    0x1165: v1165(0x1) = CONST 
    0x1167: v1167(0x0) = CONST 
    0x116a: v116a = SLOAD v1165(0x1)
    0x116c: v116c(0x100) = CONST 
    0x116f: v116f(0x1) = EXP v116c(0x100), v1167(0x0)
    0x1171: v1171 = DIV v116a, v116f(0x1)
    0x1172: v1172(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1187: v1187 = AND v1172(0xffffffffffffffffffffffffffffffffffffffff), v1171
    0x1188: v1188(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11a9: v11a9(0x40) = CONST 
    0x11ab: v11ab = MLOAD v11a9(0x40)
    0x11ad: v11ad(0xffffffff) = CONST 
    0x11b2: v11b2(0x95ea7b3) = AND v11ad(0xffffffff), v1160(0x95ea7b3)
    0x11b3: v11b3(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x11d1: v11d1(0x95ea7b300000000000000000000000000000000000000000000000000000000) = MUL v11b3(0x100000000000000000000000000000000000000000000000000000000), v11b2(0x95ea7b3)
    0x11d3: MSTORE v11ab, v11d1(0x95ea7b300000000000000000000000000000000000000000000000000000000)
    0x11d4: v11d4(0x4) = CONST 
    0x11d6: v11d6 = ADD v11d4(0x4), v11ab
    0x11d9: v11d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ee: v11ee = AND v11d9(0xffffffffffffffffffffffffffffffffffffffff), v1187
    0x11ef: v11ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1204: v1204 = AND v11ef(0xffffffffffffffffffffffffffffffffffffffff), v11ee
    0x1206: MSTORE v11d6, v1204
    0x1207: v1207(0x20) = CONST 
    0x1209: v1209 = ADD v1207(0x20), v11d6
    0x120c: MSTORE v1209, v1188(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x120d: v120d(0x20) = CONST 
    0x120f: v120f = ADD v120d(0x20), v1209
    0x1214: v1214(0x20) = CONST 
    0x1216: v1216(0x40) = CONST 
    0x1218: v1218 = MLOAD v1216(0x40)
    0x121b: v121b = SUB v120f, v1218
    0x121d: v121d(0x0) = CONST 
    0x1221: v1221 = EXTCODESIZE v115f
    0x1222: v1222 = ISZERO v1221
    0x1223: v1223 = ISZERO v1222
    0x1224: v1224(0x122c) = CONST 
    0x1227: JUMPI v1224(0x122c), v1223

    Begin block 0x1228
    prev=[0x1144], succ=[]
    =================================
    0x1228: v1228(0x0) = CONST 
    0x122b: REVERT v1228(0x0), v1228(0x0)

    Begin block 0x122c
    prev=[0x1144], succ=[0x1235, 0x1239]
    =================================
    0x122d: v122d = GAS 
    0x122e: v122e = CALL v122d, v115f, v121d(0x0), v1218, v121b, v1218, v1214(0x20)
    0x122f: v122f = ISZERO v122e
    0x1230: v1230 = ISZERO v122f
    0x1231: v1231(0x1239) = CONST 
    0x1234: JUMPI v1231(0x1239), v1230

    Begin block 0x1235
    prev=[0x122c], succ=[]
    =================================
    0x1235: v1235(0x0) = CONST 
    0x1238: REVERT v1235(0x0), v1235(0x0)

    Begin block 0x1239
    prev=[0x122c], succ=[0x124a, 0x124e]
    =================================
    0x123d: v123d(0x40) = CONST 
    0x123f: v123f = MLOAD v123d(0x40)
    0x1241: v1241 = MLOAD v123f
    0x1244: v1244 = ISZERO v1241
    0x1245: v1245 = ISZERO v1244
    0x1246: v1246(0x124e) = CONST 
    0x1249: JUMPI v1246(0x124e), v1245

    Begin block 0x124a
    prev=[0x1239], succ=[]
    =================================
    0x124a: v124a(0x0) = CONST 
    0x124d: REVERT v124a(0x0), v124a(0x0)

    Begin block 0x124e
    prev=[0x1239], succ=[0x124f]
    =================================
    0x34be: v34be(0x124f) = CONST 
    0x34de: JUMP v34be(0x124f)

    Begin block 0x124f
    prev=[0x1125, 0x124e], succ=[0x129b, 0x129c]
    =================================
    0x1250: v1250(0x1) = CONST 
    0x1252: v1252(0x0) = CONST 
    0x1255: v1255 = SLOAD v1250(0x1)
    0x1257: v1257(0x100) = CONST 
    0x125a: v125a(0x1) = EXP v1257(0x100), v1252(0x0)
    0x125c: v125c = DIV v1255, v125a(0x1)
    0x125d: v125d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1272: v1272 = AND v125d(0xffffffffffffffffffffffffffffffffffffffff), v125c
    0x1273: v1273(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1288: v1288 = AND v1273(0xffffffffffffffffffffffffffffffffffffffff), v1272
    0x1289: v1289(0x1d4d691d) = CONST 
    0x128f: v128f(0x0) = CONST 
    0x1291: v1291(0x8) = CONST 
    0x1294: v1294(0x1) = LT v128f(0x0), v1291(0x8)
    0x1295: v1295(0x0) = ISZERO v1294(0x1)
    0x1296: v1296(0x1) = ISZERO v1295(0x0)
    0x1297: v1297(0x129c) = CONST 
    0x129a: JUMPI v1297(0x129c), v1296(0x1)

    Begin block 0x129b
    prev=[0x124f], succ=[]
    =================================
    0x129b: THROW 

    Begin block 0x129c
    prev=[0x124f], succ=[0x12af, 0x12b0]
    =================================
    0x129d: v129d(0x20) = CONST 
    0x129f: v129f = MUL v129d(0x20), v128f(0x0)
    0x12a0: v12a0 = ADD v129f, v87a
    0x12a1: v12a1 = MLOAD v12a0
    0x12a3: v12a3(0x0) = CONST 
    0x12a5: v12a5(0x6) = CONST 
    0x12a8: v12a8(0x1) = LT v12a3(0x0), v12a5(0x6)
    0x12a9: v12a9(0x0) = ISZERO v12a8(0x1)
    0x12aa: v12aa(0x1) = ISZERO v12a9(0x0)
    0x12ab: v12ab(0x12b0) = CONST 
    0x12ae: JUMPI v12ab(0x12b0), v12aa(0x1)

    Begin block 0x12af
    prev=[0x129c], succ=[]
    =================================
    0x12af: THROW 

    Begin block 0x12b0
    prev=[0x129c], succ=[0x12c3, 0x12c4]
    =================================
    0x12b1: v12b1(0x20) = CONST 
    0x12b3: v12b3 = MUL v12b1(0x20), v12a3(0x0)
    0x12b4: v12b4 = ADD v12b3, v8a0
    0x12b5: v12b5 = MLOAD v12b4
    0x12b7: v12b7(0x1) = CONST 
    0x12b9: v12b9(0x8) = CONST 
    0x12bc: v12bc(0x1) = LT v12b7(0x1), v12b9(0x8)
    0x12bd: v12bd(0x0) = ISZERO v12bc(0x1)
    0x12be: v12be(0x1) = ISZERO v12bd(0x0)
    0x12bf: v12bf(0x12c4) = CONST 
    0x12c2: JUMPI v12bf(0x12c4), v12be(0x1)

    Begin block 0x12c3
    prev=[0x12b0], succ=[]
    =================================
    0x12c3: THROW 

    Begin block 0x12c4
    prev=[0x12b0], succ=[0x12d9, 0x12da]
    =================================
    0x12c5: v12c5(0x20) = CONST 
    0x12c7: v12c7 = MUL v12c5(0x20), v12b7(0x1)
    0x12c8: v12c8 = ADD v12c7, v87a
    0x12c9: v12c9 = MLOAD v12c8
    0x12ca: v12ca = ADDRESS 
    0x12cd: v12cd(0x3) = CONST 
    0x12cf: v12cf(0x8) = CONST 
    0x12d2: v12d2(0x1) = LT v12cd(0x3), v12cf(0x8)
    0x12d3: v12d3(0x0) = ISZERO v12d2(0x1)
    0x12d4: v12d4(0x1) = ISZERO v12d3(0x0)
    0x12d5: v12d5(0x12da) = CONST 
    0x12d8: JUMPI v12d5(0x12da), v12d4(0x1)

    Begin block 0x12d9
    prev=[0x12c4], succ=[]
    =================================
    0x12d9: THROW 

    Begin block 0x12da
    prev=[0x12c4], succ=[0x12ed, 0x12ee]
    =================================
    0x12db: v12db(0x20) = CONST 
    0x12dd: v12dd = MUL v12db(0x20), v12cd(0x3)
    0x12de: v12de = ADD v12dd, v87a
    0x12df: v12df = MLOAD v12de
    0x12e1: v12e1(0x2) = CONST 
    0x12e3: v12e3(0x6) = CONST 
    0x12e6: v12e6(0x1) = LT v12e1(0x2), v12e3(0x6)
    0x12e7: v12e7(0x0) = ISZERO v12e6(0x1)
    0x12e8: v12e8(0x1) = ISZERO v12e7(0x0)
    0x12e9: v12e9(0x12ee) = CONST 
    0x12ec: JUMPI v12e9(0x12ee), v12e8(0x1)

    Begin block 0x12ed
    prev=[0x12da], succ=[]
    =================================
    0x12ed: THROW 

    Begin block 0x12ee
    prev=[0x12da], succ=[0x1301, 0x1302]
    =================================
    0x12ef: v12ef(0x20) = CONST 
    0x12f1: v12f1 = MUL v12ef(0x20), v12e1(0x2)
    0x12f2: v12f2 = ADD v12f1, v8a0
    0x12f3: v12f3 = MLOAD v12f2
    0x12f5: v12f5(0x3) = CONST 
    0x12f7: v12f7(0x6) = CONST 
    0x12fa: v12fa(0x1) = LT v12f5(0x3), v12f7(0x6)
    0x12fb: v12fb(0x0) = ISZERO v12fa(0x1)
    0x12fc: v12fc(0x1) = ISZERO v12fb(0x0)
    0x12fd: v12fd(0x1302) = CONST 
    0x1300: JUMPI v12fd(0x1302), v12fc(0x1)

    Begin block 0x1301
    prev=[0x12ee], succ=[]
    =================================
    0x1301: THROW 

    Begin block 0x1302
    prev=[0x12ee], succ=[0x1463, 0x1467]
    =================================
    0x1303: v1303(0x20) = CONST 
    0x1305: v1305 = MUL v1303(0x20), v12f5(0x3)
    0x1306: v1306 = ADD v1305, v8a0
    0x1307: v1307 = MLOAD v1306
    0x130b: v130b(0x40) = CONST 
    0x130d: v130d = MLOAD v130b(0x40)
    0x130f: v130f(0xffffffff) = CONST 
    0x1314: v1314 = AND v130f(0xffffffff), v1289(0x1d4d691d)
    0x1315: v1315(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1333: v1333 = MUL v1315(0x100000000000000000000000000000000000000000000000000000000), v1314
    0x1335: MSTORE v130d, v1333
    0x1336: v1336(0x4) = CONST 
    0x1338: v1338 = ADD v1336(0x4), v130d
    0x133b: v133b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1350: v1350 = AND v133b(0xffffffffffffffffffffffffffffffffffffffff), v12a1
    0x1351: v1351(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1366: v1366 = AND v1351(0xffffffffffffffffffffffffffffffffffffffff), v1350
    0x1368: MSTORE v1338, v1366
    0x1369: v1369(0x20) = CONST 
    0x136b: v136b = ADD v1369(0x20), v1338
    0x136e: MSTORE v136b, v12b5
    0x136f: v136f(0x20) = CONST 
    0x1371: v1371 = ADD v136f(0x20), v136b
    0x1373: v1373(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1388: v1388 = AND v1373(0xffffffffffffffffffffffffffffffffffffffff), v12c9
    0x1389: v1389(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x139e: v139e = AND v1389(0xffffffffffffffffffffffffffffffffffffffff), v1388
    0x13a0: MSTORE v1371, v139e
    0x13a1: v13a1(0x20) = CONST 
    0x13a3: v13a3 = ADD v13a1(0x20), v1371
    0x13a5: v13a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ba: v13ba = AND v13a5(0xffffffffffffffffffffffffffffffffffffffff), v12ca
    0x13bb: v13bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13d0: v13d0 = AND v13bb(0xffffffffffffffffffffffffffffffffffffffff), v13ba
    0x13d2: MSTORE v13a3, v13d0
    0x13d3: v13d3(0x20) = CONST 
    0x13d5: v13d5 = ADD v13d3(0x20), v13a3
    0x13d8: MSTORE v13d5, v1011
    0x13d9: v13d9(0x20) = CONST 
    0x13db: v13db = ADD v13d9(0x20), v13d5
    0x13dd: v13dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13f2: v13f2 = AND v13dd(0xffffffffffffffffffffffffffffffffffffffff), v12df
    0x13f3: v13f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1408: v1408 = AND v13f3(0xffffffffffffffffffffffffffffffffffffffff), v13f2
    0x140a: MSTORE v13db, v1408
    0x140b: v140b(0x20) = CONST 
    0x140d: v140d = ADD v140b(0x20), v13db
    0x1410: MSTORE v140d, v12f3
    0x1411: v1411(0x20) = CONST 
    0x1413: v1413 = ADD v1411(0x20), v140d
    0x1416: MSTORE v1413, v1307
    0x1417: v1417(0x20) = CONST 
    0x1419: v1419 = ADD v1417(0x20), v1413
    0x141b: v141b(0xff) = CONST 
    0x141d: v141d = AND v141b(0xff), v80farg2
    0x141e: v141e(0xff) = CONST 
    0x1420: v1420 = AND v141e(0xff), v141d
    0x1422: MSTORE v1419, v1420
    0x1423: v1423(0x20) = CONST 
    0x1425: v1425 = ADD v1423(0x20), v1419
    0x1427: v1427(0x0) = CONST 
    0x1429: v1429(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v1427(0x0)
    0x142a: v142a = AND v1429(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v80farg1
    0x142b: v142b(0x0) = CONST 
    0x142d: v142d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v142b(0x0)
    0x142e: v142e = AND v142d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v142a
    0x1430: MSTORE v1425, v142e
    0x1431: v1431(0x20) = CONST 
    0x1433: v1433 = ADD v1431(0x20), v1425
    0x1435: v1435(0x0) = CONST 
    0x1437: v1437(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v1435(0x0)
    0x1438: v1438 = AND v1437(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v80farg0
    0x1439: v1439(0x0) = CONST 
    0x143b: v143b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v1439(0x0)
    0x143c: v143c = AND v143b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v1438
    0x143e: MSTORE v1433, v143c
    0x143f: v143f(0x20) = CONST 
    0x1441: v1441 = ADD v143f(0x20), v1433
    0x144f: v144f(0x0) = CONST 
    0x1451: v1451(0x40) = CONST 
    0x1453: v1453 = MLOAD v1451(0x40)
    0x1456: v1456 = SUB v1441, v1453
    0x1458: v1458(0x0) = CONST 
    0x145c: v145c = EXTCODESIZE v1288
    0x145d: v145d = ISZERO v145c
    0x145e: v145e = ISZERO v145d
    0x145f: v145f(0x1467) = CONST 
    0x1462: JUMPI v145f(0x1467), v145e

    Begin block 0x1463
    prev=[0x1302], succ=[]
    =================================
    0x1463: v1463(0x0) = CONST 
    0x1466: REVERT v1463(0x0), v1463(0x0)

    Begin block 0x1467
    prev=[0x1302], succ=[0x1470, 0x1474]
    =================================
    0x1468: v1468 = GAS 
    0x1469: v1469 = CALL v1468, v1288, v1458(0x0), v1453, v1456, v1453, v144f(0x0)
    0x146a: v146a = ISZERO v1469
    0x146b: v146b = ISZERO v146a
    0x146c: v146c(0x1474) = CONST 
    0x146f: JUMPI v146c(0x1474), v146b

    Begin block 0x1470
    prev=[0x1467], succ=[]
    =================================
    0x1470: v1470(0x0) = CONST 
    0x1473: REVERT v1470(0x0), v1470(0x0)

    Begin block 0x1474
    prev=[0x1467], succ=[0x1488, 0x1489]
    =================================
    0x1478: v1478(0x14f9) = CONST 
    0x147c: v147c(0x0) = CONST 
    0x147e: v147e(0x8) = CONST 
    0x1481: v1481(0x1) = LT v147c(0x0), v147e(0x8)
    0x1482: v1482(0x0) = ISZERO v1481(0x1)
    0x1483: v1483(0x1) = ISZERO v1482(0x0)
    0x1484: v1484(0x1489) = CONST 
    0x1487: JUMPI v1484(0x1489), v1483(0x1)

    Begin block 0x1488
    prev=[0x1474], succ=[]
    =================================
    0x1488: THROW 

    Begin block 0x1489
    prev=[0x1474], succ=[0x149c, 0x149d]
    =================================
    0x148a: v148a(0x20) = CONST 
    0x148c: v148c = MUL v148a(0x20), v147c(0x0)
    0x148d: v148d = ADD v148c, v87a
    0x148e: v148e = MLOAD v148d
    0x1490: v1490(0x0) = CONST 
    0x1492: v1492(0x6) = CONST 
    0x1495: v1495(0x1) = LT v1490(0x0), v1492(0x6)
    0x1496: v1496(0x0) = ISZERO v1495(0x1)
    0x1497: v1497(0x1) = ISZERO v1496(0x0)
    0x1498: v1498(0x149d) = CONST 
    0x149b: JUMPI v1498(0x149d), v1497(0x1)

    Begin block 0x149c
    prev=[0x1489], succ=[]
    =================================
    0x149c: THROW 

    Begin block 0x149d
    prev=[0x1489], succ=[0x14b0, 0x14b1]
    =================================
    0x149e: v149e(0x20) = CONST 
    0x14a0: v14a0 = MUL v149e(0x20), v1490(0x0)
    0x14a1: v14a1 = ADD v14a0, v8a0
    0x14a2: v14a2 = MLOAD v14a1
    0x14a4: v14a4(0x1) = CONST 
    0x14a6: v14a6(0x8) = CONST 
    0x14a9: v14a9(0x1) = LT v14a4(0x1), v14a6(0x8)
    0x14aa: v14aa(0x0) = ISZERO v14a9(0x1)
    0x14ab: v14ab(0x1) = ISZERO v14aa(0x0)
    0x14ac: v14ac(0x14b1) = CONST 
    0x14af: JUMPI v14ac(0x14b1), v14ab(0x1)

    Begin block 0x14b0
    prev=[0x149d], succ=[]
    =================================
    0x14b0: THROW 

    Begin block 0x14b1
    prev=[0x149d], succ=[0x14c6, 0x14c7]
    =================================
    0x14b2: v14b2(0x20) = CONST 
    0x14b4: v14b4 = MUL v14b2(0x20), v14a4(0x1)
    0x14b5: v14b5 = ADD v14b4, v87a
    0x14b6: v14b6 = MLOAD v14b5
    0x14b7: v14b7 = ADDRESS 
    0x14ba: v14ba(0x3) = CONST 
    0x14bc: v14bc(0x8) = CONST 
    0x14bf: v14bf(0x1) = LT v14ba(0x3), v14bc(0x8)
    0x14c0: v14c0(0x0) = ISZERO v14bf(0x1)
    0x14c1: v14c1(0x1) = ISZERO v14c0(0x0)
    0x14c2: v14c2(0x14c7) = CONST 
    0x14c5: JUMPI v14c2(0x14c7), v14c1(0x1)

    Begin block 0x14c6
    prev=[0x14b1], succ=[]
    =================================
    0x14c6: THROW 

    Begin block 0x14c7
    prev=[0x14b1], succ=[0x14da, 0x14db]
    =================================
    0x14c8: v14c8(0x20) = CONST 
    0x14ca: v14ca = MUL v14c8(0x20), v14ba(0x3)
    0x14cb: v14cb = ADD v14ca, v87a
    0x14cc: v14cc = MLOAD v14cb
    0x14ce: v14ce(0x2) = CONST 
    0x14d0: v14d0(0x6) = CONST 
    0x14d3: v14d3(0x1) = LT v14ce(0x2), v14d0(0x6)
    0x14d4: v14d4(0x0) = ISZERO v14d3(0x1)
    0x14d5: v14d5(0x1) = ISZERO v14d4(0x0)
    0x14d6: v14d6(0x14db) = CONST 
    0x14d9: JUMPI v14d6(0x14db), v14d5(0x1)

    Begin block 0x14da
    prev=[0x14c7], succ=[]
    =================================
    0x14da: THROW 

    Begin block 0x14db
    prev=[0x14c7], succ=[0x14ee, 0x14ef]
    =================================
    0x14dc: v14dc(0x20) = CONST 
    0x14de: v14de = MUL v14dc(0x20), v14ce(0x2)
    0x14df: v14df = ADD v14de, v8a0
    0x14e0: v14e0 = MLOAD v14df
    0x14e2: v14e2(0x3) = CONST 
    0x14e4: v14e4(0x6) = CONST 
    0x14e7: v14e7(0x1) = LT v14e2(0x3), v14e4(0x6)
    0x14e8: v14e8(0x0) = ISZERO v14e7(0x1)
    0x14e9: v14e9(0x1) = ISZERO v14e8(0x0)
    0x14ea: v14ea(0x14ef) = CONST 
    0x14ed: JUMPI v14ea(0x14ef), v14e9(0x1)

    Begin block 0x14ee
    prev=[0x14db], succ=[]
    =================================
    0x14ee: THROW 

    Begin block 0x14ef
    prev=[0x14db], succ=[0xb1d0x80f]
    =================================
    0x14f0: v14f0(0x20) = CONST 
    0x14f2: v14f2 = MUL v14f0(0x20), v14e2(0x3)
    0x14f3: v14f3 = ADD v14f2, v8a0
    0x14f4: v14f4 = MLOAD v14f3
    0x14f5: v14f5(0xb1d) = CONST 
    0x14f8: JUMP v14f5(0xb1d)

    Begin block 0xb1d0x80f
    prev=[0x14ef], succ=[0xcf00x80f, 0xcf40x80f]
    =================================
    0xb1e0x80f: v80fb1e(0x0) = CONST 
    0xb290x80f: v80fb29(0x40) = CONST 
    0xb2b0x80f: v80fb2b = MLOAD v80fb29(0x40)
    0xb2e0x80f: v80fb2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb430x80f: v80fb43 = AND v80fb2e(0xffffffffffffffffffffffffffffffffffffffff), v148e
    0xb440x80f: v80fb44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb590x80f: v80fb59 = AND v80fb44(0xffffffffffffffffffffffffffffffffffffffff), v80fb43
    0xb5a0x80f: v80fb5a(0x1000000000000000000000000) = CONST 
    0xb680x80f: v80fb68 = MUL v80fb5a(0x1000000000000000000000000), v80fb59
    0xb6a0x80f: MSTORE v80fb2b, v80fb68
    0xb6b0x80f: v80fb6b(0x14) = CONST 
    0xb6d0x80f: v80fb6d = ADD v80fb6b(0x14), v80fb2b
    0xb700x80f: MSTORE v80fb6d, v14a2
    0xb710x80f: v80fb71(0x20) = CONST 
    0xb730x80f: v80fb73 = ADD v80fb71(0x20), v80fb6d
    0xb750x80f: v80fb75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8a0x80f: v80fb8a = AND v80fb75(0xffffffffffffffffffffffffffffffffffffffff), v14b6
    0xb8b0x80f: v80fb8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba00x80f: v80fba0 = AND v80fb8b(0xffffffffffffffffffffffffffffffffffffffff), v80fb8a
    0xba10x80f: v80fba1(0x1000000000000000000000000) = CONST 
    0xbaf0x80f: v80fbaf = MUL v80fba1(0x1000000000000000000000000), v80fba0
    0xbb10x80f: MSTORE v80fb73, v80fbaf
    0xbb20x80f: v80fbb2(0x14) = CONST 
    0xbb40x80f: v80fbb4 = ADD v80fbb2(0x14), v80fb73
    0xbb60x80f: v80fbb6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbcb0x80f: v80fbcb = AND v80fbb6(0xffffffffffffffffffffffffffffffffffffffff), v14b7
    0xbcc0x80f: v80fbcc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe10x80f: v80fbe1 = AND v80fbcc(0xffffffffffffffffffffffffffffffffffffffff), v80fbcb
    0xbe20x80f: v80fbe2(0x1000000000000000000000000) = CONST 
    0xbf00x80f: v80fbf0 = MUL v80fbe2(0x1000000000000000000000000), v80fbe1
    0xbf20x80f: MSTORE v80fbb4, v80fbf0
    0xbf30x80f: v80fbf3(0x14) = CONST 
    0xbf50x80f: v80fbf5 = ADD v80fbf3(0x14), v80fbb4
    0xbf80x80f: MSTORE v80fbf5, v1011
    0xbf90x80f: v80fbf9(0x20) = CONST 
    0xbfb0x80f: v80fbfb = ADD v80fbf9(0x20), v80fbf5
    0xbfd0x80f: v80fbfd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc120x80f: v80fc12 = AND v80fbfd(0xffffffffffffffffffffffffffffffffffffffff), v14cc
    0xc130x80f: v80fc13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc280x80f: v80fc28 = AND v80fc13(0xffffffffffffffffffffffffffffffffffffffff), v80fc12
    0xc290x80f: v80fc29(0x1000000000000000000000000) = CONST 
    0xc370x80f: v80fc37 = MUL v80fc29(0x1000000000000000000000000), v80fc28
    0xc390x80f: MSTORE v80fbfb, v80fc37
    0xc3a0x80f: v80fc3a(0x14) = CONST 
    0xc3c0x80f: v80fc3c = ADD v80fc3a(0x14), v80fbfb
    0xc3f0x80f: MSTORE v80fc3c, v14e0
    0xc400x80f: v80fc40(0x20) = CONST 
    0xc420x80f: v80fc42 = ADD v80fc40(0x20), v80fc3c
    0xc450x80f: MSTORE v80fc42, v14f4
    0xc460x80f: v80fc46(0x20) = CONST 
    0xc480x80f: v80fc48 = ADD v80fc46(0x20), v80fc42
    0xc530x80f: v80fc53(0x40) = CONST 
    0xc550x80f: v80fc55 = MLOAD v80fc53(0x40)
    0xc580x80f: v80fc58 = SUB v80fc48, v80fc55
    0xc5a0x80f: v80fc5a = SHA3 v80fc55, v80fc58
    0xc5d0x80f: v80fc5d(0x1) = CONST 
    0xc5f0x80f: v80fc5f(0x0) = CONST 
    0xc620x80f: v80fc62 = SLOAD v80fc5d(0x1)
    0xc640x80f: v80fc64(0x100) = CONST 
    0xc670x80f: v80fc67(0x1) = EXP v80fc64(0x100), v80fc5f(0x0)
    0xc690x80f: v80fc69 = DIV v80fc62, v80fc67(0x1)
    0xc6a0x80f: v80fc6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc7f0x80f: v80fc7f = AND v80fc6a(0xffffffffffffffffffffffffffffffffffffffff), v80fc69
    0xc800x80f: v80fc80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc950x80f: v80fc95 = AND v80fc80(0xffffffffffffffffffffffffffffffffffffffff), v80fc7f
    0xc960x80f: v80fc96(0x20158c44) = CONST 
    0xc9c0x80f: v80fc9c(0x40) = CONST 
    0xc9e0x80f: v80fc9e = MLOAD v80fc9c(0x40)
    0xca00x80f: v80fca0(0xffffffff) = CONST 
    0xca50x80f: v80fca5(0x20158c44) = AND v80fca0(0xffffffff), v80fc96(0x20158c44)
    0xca60x80f: v80fca6(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xcc40x80f: v80fcc4(0x20158c4400000000000000000000000000000000000000000000000000000000) = MUL v80fca6(0x100000000000000000000000000000000000000000000000000000000), v80fca5(0x20158c44)
    0xcc60x80f: MSTORE v80fc9e, v80fcc4(0x20158c4400000000000000000000000000000000000000000000000000000000)
    0xcc70x80f: v80fcc7(0x4) = CONST 
    0xcc90x80f: v80fcc9 = ADD v80fcc7(0x4), v80fc9e
    0xccc0x80f: v80fccc(0x0) = CONST 
    0xcce0x80f: v80fcce(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v80fccc(0x0)
    0xccf0x80f: v80fccf = AND v80fcce(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v80fc5a
    0xcd00x80f: v80fcd0(0x0) = CONST 
    0xcd20x80f: v80fcd2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v80fcd0(0x0)
    0xcd30x80f: v80fcd3 = AND v80fcd2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v80fccf
    0xcd50x80f: MSTORE v80fcc9, v80fcd3
    0xcd60x80f: v80fcd6(0x20) = CONST 
    0xcd80x80f: v80fcd8 = ADD v80fcd6(0x20), v80fcc9
    0xcdc0x80f: v80fcdc(0x20) = CONST 
    0xcde0x80f: v80fcde(0x40) = CONST 
    0xce00x80f: v80fce0 = MLOAD v80fcde(0x40)
    0xce30x80f: v80fce3 = SUB v80fcd8, v80fce0
    0xce50x80f: v80fce5(0x0) = CONST 
    0xce90x80f: v80fce9 = EXTCODESIZE v80fc95
    0xcea0x80f: v80fcea = ISZERO v80fce9
    0xceb0x80f: v80fceb = ISZERO v80fcea
    0xcec0x80f: v80fcec(0xcf4) = CONST 
    0xcef0x80f: JUMPI v80fcec(0xcf4), v80fceb

    Begin block 0xcf00x80f
    prev=[0xb1d0x80f], succ=[]
    =================================
    0xcf00x80f: v80fcf0(0x0) = CONST 
    0xcf30x80f: REVERT v80fcf0(0x0), v80fcf0(0x0)

    Begin block 0xcf40x80f
    prev=[0xb1d0x80f], succ=[0xcfd0x80f, 0xd010x80f]
    =================================
    0xcf50x80f: v80fcf5 = GAS 
    0xcf60x80f: v80fcf6 = CALL v80fcf5, v80fc95, v80fce5(0x0), v80fce0, v80fce3, v80fce0, v80fcdc(0x20)
    0xcf70x80f: v80fcf7 = ISZERO v80fcf6
    0xcf80x80f: v80fcf8 = ISZERO v80fcf7
    0xcf90x80f: v80fcf9(0xd01) = CONST 
    0xcfc0x80f: JUMPI v80fcf9(0xd01), v80fcf8

    Begin block 0xcfd0x80f
    prev=[0xcf40x80f], succ=[]
    =================================
    0xcfd0x80f: v80fcfd(0x0) = CONST 
    0xd000x80f: REVERT v80fcfd(0x0), v80fcfd(0x0)

    Begin block 0xd010x80f
    prev=[0xcf40x80f], succ=[0x14f9]
    =================================
    0xd050x80f: v80fd05(0x40) = CONST 
    0xd070x80f: v80fd07 = MLOAD v80fd05(0x40)
    0xd090x80f: v80fd09 = MLOAD v80fd07
    0xd190x80f: JUMP v1478(0x14f9)

    Begin block 0x14f9
    prev=[0xd010x80f], succ=[0x1500, 0x1504]
    =================================
    0x14fa: v14fa = ISZERO v80fd09
    0x14fb: v14fb = ISZERO v14fa
    0x14fc: v14fc(0x1504) = CONST 
    0x14ff: JUMPI v14fc(0x1504), v14fb

    Begin block 0x1500
    prev=[0x14f9], succ=[]
    =================================
    0x1500: v1500(0x0) = CONST 
    0x1503: REVERT v1500(0x0), v1500(0x0)

    Begin block 0x1504
    prev=[0x14f9], succ=[0x1550, 0x1551]
    =================================
    0x1505: v1505(0x2) = CONST 
    0x1507: v1507(0x0) = CONST 
    0x150a: v150a = SLOAD v1505(0x2)
    0x150c: v150c(0x100) = CONST 
    0x150f: v150f(0x1) = EXP v150c(0x100), v1507(0x0)
    0x1511: v1511 = DIV v150a, v150f(0x1)
    0x1512: v1512(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1527: v1527 = AND v1512(0xffffffffffffffffffffffffffffffffffffffff), v1511
    0x1528: v1528(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x153d: v153d = AND v1528(0xffffffffffffffffffffffffffffffffffffffff), v1527
    0x153e: v153e(0x2e1a7d4d) = CONST 
    0x1544: v1544(0x0) = CONST 
    0x1546: v1546(0x6) = CONST 
    0x1549: v1549(0x1) = LT v1544(0x0), v1546(0x6)
    0x154a: v154a(0x0) = ISZERO v1549(0x1)
    0x154b: v154b(0x1) = ISZERO v154a(0x0)
    0x154c: v154c(0x1551) = CONST 
    0x154f: JUMPI v154c(0x1551), v154b(0x1)

    Begin block 0x1550
    prev=[0x1504], succ=[]
    =================================
    0x1550: THROW 

    Begin block 0x1551
    prev=[0x1504], succ=[0x15a3, 0x15a7]
    =================================
    0x1552: v1552(0x20) = CONST 
    0x1554: v1554 = MUL v1552(0x20), v1544(0x0)
    0x1555: v1555 = ADD v1554, v8a0
    0x1556: v1556 = MLOAD v1555
    0x1557: v1557(0x40) = CONST 
    0x1559: v1559 = MLOAD v1557(0x40)
    0x155b: v155b(0xffffffff) = CONST 
    0x1560: v1560 = AND v155b(0xffffffff), v153e(0x2e1a7d4d)
    0x1561: v1561(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x157f: v157f = MUL v1561(0x100000000000000000000000000000000000000000000000000000000), v1560
    0x1581: MSTORE v1559, v157f
    0x1582: v1582(0x4) = CONST 
    0x1584: v1584 = ADD v1582(0x4), v1559
    0x1588: MSTORE v1584, v1556
    0x1589: v1589(0x20) = CONST 
    0x158b: v158b = ADD v1589(0x20), v1584
    0x158f: v158f(0x0) = CONST 
    0x1591: v1591(0x40) = CONST 
    0x1593: v1593 = MLOAD v1591(0x40)
    0x1596: v1596 = SUB v158b, v1593
    0x1598: v1598(0x0) = CONST 
    0x159c: v159c = EXTCODESIZE v153d
    0x159d: v159d = ISZERO v159c
    0x159e: v159e = ISZERO v159d
    0x159f: v159f(0x15a7) = CONST 
    0x15a2: JUMPI v159f(0x15a7), v159e

    Begin block 0x15a3
    prev=[0x1551], succ=[]
    =================================
    0x15a3: v15a3(0x0) = CONST 
    0x15a6: REVERT v15a3(0x0), v15a3(0x0)

    Begin block 0x15a7
    prev=[0x1551], succ=[0x15b0, 0x15b4]
    =================================
    0x15a8: v15a8 = GAS 
    0x15a9: v15a9 = CALL v15a8, v153d, v1598(0x0), v1593, v1596, v1593, v158f(0x0)
    0x15aa: v15aa = ISZERO v15a9
    0x15ab: v15ab = ISZERO v15aa
    0x15ac: v15ac(0x15b4) = CONST 
    0x15af: JUMPI v15ac(0x15b4), v15ab

    Begin block 0x15b0
    prev=[0x15a7], succ=[]
    =================================
    0x15b0: v15b0(0x0) = CONST 
    0x15b3: REVERT v15b0(0x0), v15b0(0x0)

    Begin block 0x15b4
    prev=[0x15a7], succ=[0x15df, 0x15e0]
    =================================
    0x15b8: v15b8 = CALLER 
    0x15b9: v15b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15ce: v15ce = AND v15b9(0xffffffffffffffffffffffffffffffffffffffff), v15b8
    0x15cf: v15cf(0x8fc) = CONST 
    0x15d3: v15d3(0x0) = CONST 
    0x15d5: v15d5(0x6) = CONST 
    0x15d8: v15d8(0x1) = LT v15d3(0x0), v15d5(0x6)
    0x15d9: v15d9(0x0) = ISZERO v15d8(0x1)
    0x15da: v15da(0x1) = ISZERO v15d9(0x0)
    0x15db: v15db(0x15e0) = CONST 
    0x15de: JUMPI v15db(0x15e0), v15da(0x1)

    Begin block 0x15df
    prev=[0x15b4], succ=[]
    =================================
    0x15df: THROW 

    Begin block 0x15e0
    prev=[0x15b4], succ=[0x1606, 0x160a]
    =================================
    0x15e1: v15e1(0x20) = CONST 
    0x15e3: v15e3 = MUL v15e1(0x20), v15d3(0x0)
    0x15e4: v15e4 = ADD v15e3, v8a0
    0x15e5: v15e5 = MLOAD v15e4
    0x15e8: v15e8 = ISZERO v15e5
    0x15e9: v15e9 = MUL v15e8, v15cf(0x8fc)
    0x15eb: v15eb(0x40) = CONST 
    0x15ed: v15ed = MLOAD v15eb(0x40)
    0x15ee: v15ee(0x0) = CONST 
    0x15f0: v15f0(0x40) = CONST 
    0x15f2: v15f2 = MLOAD v15f0(0x40)
    0x15f5: v15f5 = SUB v15ed, v15f2
    0x15fa: v15fa = CALL v15e9, v15ce, v15e5, v15f2, v15f5, v15f2, v15ee(0x0)
    0x1600: v1600 = ISZERO v15fa
    0x1601: v1601 = ISZERO v1600
    0x1602: v1602(0x160a) = CONST 
    0x1605: JUMPI v1602(0x160a), v1601

    Begin block 0x1606
    prev=[0x15e0], succ=[]
    =================================
    0x1606: v1606(0x0) = CONST 
    0x1609: REVERT v1606(0x0), v1606(0x0)

    Begin block 0x160a
    prev=[0x15e0], succ=[0x1618, 0x1619]
    =================================
    0x160c: v160c(0x0) = CONST 
    0x160e: v160e(0x6) = CONST 
    0x1611: v1611(0x1) = LT v160c(0x0), v160e(0x6)
    0x1612: v1612(0x0) = ISZERO v1611(0x1)
    0x1613: v1613(0x1) = ISZERO v1612(0x0)
    0x1614: v1614(0x1619) = CONST 
    0x1617: JUMPI v1614(0x1619), v1613(0x1)

    Begin block 0x1618
    prev=[0x160a], succ=[]
    =================================
    0x1618: THROW 

    Begin block 0x1619
    prev=[0x160a], succ=[0x8c4]
    =================================
    0x161a: v161a(0x20) = CONST 
    0x161c: v161c = MUL v161a(0x20), v160c(0x0)
    0x161d: v161d = ADD v161c, v8a0
    0x161e: v161e = MLOAD v161d
    0x1629: JUMP v86e(0x8c4)

    Begin block 0x8c4
    prev=[0x1619], succ=[]
    =================================
    0x8d0: RETURNPRIVATE v80farg7, v161e

}

function 0xa5b(va5barg0, va5barg1, va5barg2, va5barg3, va5barg4, va5barg5, va5barg6, va5barg7) private {
    Begin block 0xa5b
    prev=[], succ=[0xab5, 0xab9]
    =================================
    0xa5c: va5c(0x0) = CONST 
    0xa5e: va5e(0x3) = CONST 
    0xa60: va60(0x0) = CONST 
    0xa63: va63 = SLOAD va5e(0x3)
    0xa65: va65(0x100) = CONST 
    0xa68: va68(0x1) = EXP va65(0x100), va60(0x0)
    0xa6a: va6a = DIV va63, va68(0x1)
    0xa6b: va6b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa80: va80 = AND va6b(0xffffffffffffffffffffffffffffffffffffffff), va6a
    0xa81: va81(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa96: va96 = AND va81(0xffffffffffffffffffffffffffffffffffffffff), va80
    0xa97: va97 = CALLER 
    0xa98: va98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaad: vaad = AND va98(0xffffffffffffffffffffffffffffffffffffffff), va97
    0xaae: vaae = EQ vaad, va96
    0xaaf: vaaf = ISZERO vaae
    0xab0: vab0 = ISZERO vaaf
    0xab1: vab1(0xab9) = CONST 
    0xab4: JUMPI vab1(0xab9), vab0

    Begin block 0xab5
    prev=[0xa5b], succ=[]
    =================================
    0xab5: vab5(0x0) = CONST 
    0xab8: REVERT vab5(0x0), vab5(0x0)

    Begin block 0xab9
    prev=[0xa5b], succ=[0x162a]
    =================================
    0xaba: vaba(0xb10) = CONST 
    0xabe: vabe(0x8) = CONST 
    0xac1: vac1(0x20) = CONST 
    0xac3: vac3(0x100) = MUL vac1(0x20), vabe(0x8)
    0xac4: vac4(0x40) = CONST 
    0xac6: vac6 = MLOAD vac4(0x40)
    0xac9: vac9 = ADD vac6, vac3(0x100)
    0xaca: vaca(0x40) = CONST 
    0xacc: MSTORE vaca(0x40), vac9
    0xad2: vad2(0x8) = CONST 
    0xad4: vad4(0x20) = CONST 
    0xad6: vad6(0x100) = MUL vad4(0x20), vad2(0x8)
    0xada: CALLDATACOPY vac6, va5barg6, vad6(0x100)
    0xadc: vadc = ADD vac6, vad6(0x100)
    0xae4: vae4(0x6) = CONST 
    0xae7: vae7(0x20) = CONST 
    0xae9: vae9(0xc0) = MUL vae7(0x20), vae4(0x6)
    0xaea: vaea(0x40) = CONST 
    0xaec: vaec = MLOAD vaea(0x40)
    0xaef: vaef = ADD vaec, vae9(0xc0)
    0xaf0: vaf0(0x40) = CONST 
    0xaf2: MSTORE vaf0(0x40), vaef
    0xaf8: vaf8(0x6) = CONST 
    0xafa: vafa(0x20) = CONST 
    0xafc: vafc(0xc0) = MUL vafa(0x20), vaf8(0x6)
    0xb00: CALLDATACOPY vaec, va5barg5, vafc(0xc0)
    0xb02: vb02 = ADD vaec, vafc(0xc0)
    0xb0c: vb0c(0x162a) = CONST 
    0xb0f: JUMP vb0c(0x162a)

    Begin block 0x162a
    prev=[0xab9], succ=[0x1679, 0x167a]
    =================================
    0x162b: v162b(0x0) = CONST 
    0x162d: v162d(0x1) = CONST 
    0x162f: v162f(0x0) = CONST 
    0x1632: v1632 = SLOAD v162d(0x1)
    0x1634: v1634(0x100) = CONST 
    0x1637: v1637(0x1) = EXP v1634(0x100), v162f(0x0)
    0x1639: v1639 = DIV v1632, v1637(0x1)
    0x163a: v163a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x164f: v164f = AND v163a(0xffffffffffffffffffffffffffffffffffffffff), v1639
    0x1650: v1650(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1665: v1665 = AND v1650(0xffffffffffffffffffffffffffffffffffffffff), v164f
    0x1666: v1666(0x1d4d691d) = CONST 
    0x166b: v166b = CALLVALUE 
    0x166d: v166d(0x0) = CONST 
    0x166f: v166f(0x8) = CONST 
    0x1672: v1672(0x1) = LT v166d(0x0), v166f(0x8)
    0x1673: v1673(0x0) = ISZERO v1672(0x1)
    0x1674: v1674(0x1) = ISZERO v1673(0x0)
    0x1675: v1675(0x167a) = CONST 
    0x1678: JUMPI v1675(0x167a), v1674(0x1)

    Begin block 0x1679
    prev=[0x162a], succ=[]
    =================================
    0x1679: THROW 

    Begin block 0x167a
    prev=[0x162a], succ=[0x168d, 0x168e]
    =================================
    0x167b: v167b(0x20) = CONST 
    0x167d: v167d = MUL v167b(0x20), v166d(0x0)
    0x167e: v167e = ADD v167d, vac6
    0x167f: v167f = MLOAD v167e
    0x1681: v1681(0x0) = CONST 
    0x1683: v1683(0x6) = CONST 
    0x1686: v1686(0x1) = LT v1681(0x0), v1683(0x6)
    0x1687: v1687(0x0) = ISZERO v1686(0x1)
    0x1688: v1688(0x1) = ISZERO v1687(0x0)
    0x1689: v1689(0x168e) = CONST 
    0x168c: JUMPI v1689(0x168e), v1688(0x1)

    Begin block 0x168d
    prev=[0x167a], succ=[]
    =================================
    0x168d: THROW 

    Begin block 0x168e
    prev=[0x167a], succ=[0x16a1, 0x16a2]
    =================================
    0x168f: v168f(0x20) = CONST 
    0x1691: v1691 = MUL v168f(0x20), v1681(0x0)
    0x1692: v1692 = ADD v1691, vaec
    0x1693: v1693 = MLOAD v1692
    0x1695: v1695(0x1) = CONST 
    0x1697: v1697(0x8) = CONST 
    0x169a: v169a(0x1) = LT v1695(0x1), v1697(0x8)
    0x169b: v169b(0x0) = ISZERO v169a(0x1)
    0x169c: v169c(0x1) = ISZERO v169b(0x0)
    0x169d: v169d(0x16a2) = CONST 
    0x16a0: JUMPI v169d(0x16a2), v169c(0x1)

    Begin block 0x16a1
    prev=[0x168e], succ=[]
    =================================
    0x16a1: THROW 

    Begin block 0x16a2
    prev=[0x168e], succ=[0x16b6, 0x16b7]
    =================================
    0x16a3: v16a3(0x20) = CONST 
    0x16a5: v16a5 = MUL v16a3(0x20), v1695(0x1)
    0x16a6: v16a6 = ADD v16a5, vac6
    0x16a7: v16a7 = MLOAD v16a6
    0x16a8: v16a8 = ADDRESS 
    0x16aa: v16aa(0x1) = CONST 
    0x16ac: v16ac(0x6) = CONST 
    0x16af: v16af(0x1) = LT v16aa(0x1), v16ac(0x6)
    0x16b0: v16b0(0x0) = ISZERO v16af(0x1)
    0x16b1: v16b1(0x1) = ISZERO v16b0(0x0)
    0x16b2: v16b2(0x16b7) = CONST 
    0x16b5: JUMPI v16b2(0x16b7), v16b1(0x1)

    Begin block 0x16b6
    prev=[0x16a2], succ=[]
    =================================
    0x16b6: THROW 

    Begin block 0x16b7
    prev=[0x16a2], succ=[0x16ca, 0x16cb]
    =================================
    0x16b8: v16b8(0x20) = CONST 
    0x16ba: v16ba = MUL v16b8(0x20), v16aa(0x1)
    0x16bb: v16bb = ADD v16ba, vaec
    0x16bc: v16bc = MLOAD v16bb
    0x16be: v16be(0x3) = CONST 
    0x16c0: v16c0(0x8) = CONST 
    0x16c3: v16c3(0x1) = LT v16be(0x3), v16c0(0x8)
    0x16c4: v16c4(0x0) = ISZERO v16c3(0x1)
    0x16c5: v16c5(0x1) = ISZERO v16c4(0x0)
    0x16c6: v16c6(0x16cb) = CONST 
    0x16c9: JUMPI v16c6(0x16cb), v16c5(0x1)

    Begin block 0x16ca
    prev=[0x16b7], succ=[]
    =================================
    0x16ca: THROW 

    Begin block 0x16cb
    prev=[0x16b7], succ=[0x16de, 0x16df]
    =================================
    0x16cc: v16cc(0x20) = CONST 
    0x16ce: v16ce = MUL v16cc(0x20), v16be(0x3)
    0x16cf: v16cf = ADD v16ce, vac6
    0x16d0: v16d0 = MLOAD v16cf
    0x16d2: v16d2(0x2) = CONST 
    0x16d4: v16d4(0x6) = CONST 
    0x16d7: v16d7(0x1) = LT v16d2(0x2), v16d4(0x6)
    0x16d8: v16d8(0x0) = ISZERO v16d7(0x1)
    0x16d9: v16d9(0x1) = ISZERO v16d8(0x0)
    0x16da: v16da(0x16df) = CONST 
    0x16dd: JUMPI v16da(0x16df), v16d9(0x1)

    Begin block 0x16de
    prev=[0x16cb], succ=[]
    =================================
    0x16de: THROW 

    Begin block 0x16df
    prev=[0x16cb], succ=[0x16f2, 0x16f3]
    =================================
    0x16e0: v16e0(0x20) = CONST 
    0x16e2: v16e2 = MUL v16e0(0x20), v16d2(0x2)
    0x16e3: v16e3 = ADD v16e2, vaec
    0x16e4: v16e4 = MLOAD v16e3
    0x16e6: v16e6(0x3) = CONST 
    0x16e8: v16e8(0x6) = CONST 
    0x16eb: v16eb(0x1) = LT v16e6(0x3), v16e8(0x6)
    0x16ec: v16ec(0x0) = ISZERO v16eb(0x1)
    0x16ed: v16ed(0x1) = ISZERO v16ec(0x0)
    0x16ee: v16ee(0x16f3) = CONST 
    0x16f1: JUMPI v16ee(0x16f3), v16ed(0x1)

    Begin block 0x16f2
    prev=[0x16df], succ=[]
    =================================
    0x16f2: THROW 

    Begin block 0x16f3
    prev=[0x16df], succ=[0x1853, 0x1857]
    =================================
    0x16f4: v16f4(0x20) = CONST 
    0x16f6: v16f6 = MUL v16f4(0x20), v16e6(0x3)
    0x16f7: v16f7 = ADD v16f6, vaec
    0x16f8: v16f8 = MLOAD v16f7
    0x16fc: v16fc(0x40) = CONST 
    0x16fe: v16fe = MLOAD v16fc(0x40)
    0x1700: v1700(0xffffffff) = CONST 
    0x1705: v1705 = AND v1700(0xffffffff), v1666(0x1d4d691d)
    0x1706: v1706(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1724: v1724 = MUL v1706(0x100000000000000000000000000000000000000000000000000000000), v1705
    0x1726: MSTORE v16fe, v1724
    0x1727: v1727(0x4) = CONST 
    0x1729: v1729 = ADD v1727(0x4), v16fe
    0x172c: v172c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1741: v1741 = AND v172c(0xffffffffffffffffffffffffffffffffffffffff), v167f
    0x1742: v1742(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1757: v1757 = AND v1742(0xffffffffffffffffffffffffffffffffffffffff), v1741
    0x1759: MSTORE v1729, v1757
    0x175a: v175a(0x20) = CONST 
    0x175c: v175c = ADD v175a(0x20), v1729
    0x175f: MSTORE v175c, v1693
    0x1760: v1760(0x20) = CONST 
    0x1762: v1762 = ADD v1760(0x20), v175c
    0x1764: v1764(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1779: v1779 = AND v1764(0xffffffffffffffffffffffffffffffffffffffff), v16a7
    0x177a: v177a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x178f: v178f = AND v177a(0xffffffffffffffffffffffffffffffffffffffff), v1779
    0x1791: MSTORE v1762, v178f
    0x1792: v1792(0x20) = CONST 
    0x1794: v1794 = ADD v1792(0x20), v1762
    0x1796: v1796(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17ab: v17ab = AND v1796(0xffffffffffffffffffffffffffffffffffffffff), v16a8
    0x17ac: v17ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17c1: v17c1 = AND v17ac(0xffffffffffffffffffffffffffffffffffffffff), v17ab
    0x17c3: MSTORE v1794, v17c1
    0x17c4: v17c4(0x20) = CONST 
    0x17c6: v17c6 = ADD v17c4(0x20), v1794
    0x17c9: MSTORE v17c6, v16bc
    0x17ca: v17ca(0x20) = CONST 
    0x17cc: v17cc = ADD v17ca(0x20), v17c6
    0x17ce: v17ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17e3: v17e3 = AND v17ce(0xffffffffffffffffffffffffffffffffffffffff), v16d0
    0x17e4: v17e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17f9: v17f9 = AND v17e4(0xffffffffffffffffffffffffffffffffffffffff), v17e3
    0x17fb: MSTORE v17cc, v17f9
    0x17fc: v17fc(0x20) = CONST 
    0x17fe: v17fe = ADD v17fc(0x20), v17cc
    0x1801: MSTORE v17fe, v16e4
    0x1802: v1802(0x20) = CONST 
    0x1804: v1804 = ADD v1802(0x20), v17fe
    0x1807: MSTORE v1804, v16f8
    0x1808: v1808(0x20) = CONST 
    0x180a: v180a = ADD v1808(0x20), v1804
    0x180c: v180c(0xff) = CONST 
    0x180e: v180e = AND v180c(0xff), va5barg2
    0x180f: v180f(0xff) = CONST 
    0x1811: v1811 = AND v180f(0xff), v180e
    0x1813: MSTORE v180a, v1811
    0x1814: v1814(0x20) = CONST 
    0x1816: v1816 = ADD v1814(0x20), v180a
    0x1818: v1818(0x0) = CONST 
    0x181a: v181a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v1818(0x0)
    0x181b: v181b = AND v181a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), va5barg1
    0x181c: v181c(0x0) = CONST 
    0x181e: v181e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v181c(0x0)
    0x181f: v181f = AND v181e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v181b
    0x1821: MSTORE v1816, v181f
    0x1822: v1822(0x20) = CONST 
    0x1824: v1824 = ADD v1822(0x20), v1816
    0x1826: v1826(0x0) = CONST 
    0x1828: v1828(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v1826(0x0)
    0x1829: v1829 = AND v1828(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), va5barg0
    0x182a: v182a(0x0) = CONST 
    0x182c: v182c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v182a(0x0)
    0x182d: v182d = AND v182c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v1829
    0x182f: MSTORE v1824, v182d
    0x1830: v1830(0x20) = CONST 
    0x1832: v1832 = ADD v1830(0x20), v1824
    0x1840: v1840(0x0) = CONST 
    0x1842: v1842(0x40) = CONST 
    0x1844: v1844 = MLOAD v1842(0x40)
    0x1847: v1847 = SUB v1832, v1844
    0x184c: v184c = EXTCODESIZE v1665
    0x184d: v184d = ISZERO v184c
    0x184e: v184e = ISZERO v184d
    0x184f: v184f(0x1857) = CONST 
    0x1852: JUMPI v184f(0x1857), v184e

    Begin block 0x1853
    prev=[0x16f3], succ=[]
    =================================
    0x1853: v1853(0x0) = CONST 
    0x1856: REVERT v1853(0x0), v1853(0x0)

    Begin block 0x1857
    prev=[0x16f3], succ=[0x1860, 0x1864]
    =================================
    0x1858: v1858 = GAS 
    0x1859: v1859 = CALL v1858, v1665, v166b, v1844, v1847, v1844, v1840(0x0)
    0x185a: v185a = ISZERO v1859
    0x185b: v185b = ISZERO v185a
    0x185c: v185c(0x1864) = CONST 
    0x185f: JUMPI v185c(0x1864), v185b

    Begin block 0x1860
    prev=[0x1857], succ=[]
    =================================
    0x1860: v1860(0x0) = CONST 
    0x1863: REVERT v1860(0x0), v1860(0x0)

    Begin block 0x1864
    prev=[0x1857], succ=[0x1879, 0x187a]
    =================================
    0x1869: v1869(0x18fd) = CONST 
    0x186d: v186d(0x0) = CONST 
    0x186f: v186f(0x8) = CONST 
    0x1872: v1872(0x1) = LT v186d(0x0), v186f(0x8)
    0x1873: v1873(0x0) = ISZERO v1872(0x1)
    0x1874: v1874(0x1) = ISZERO v1873(0x0)
    0x1875: v1875(0x187a) = CONST 
    0x1878: JUMPI v1875(0x187a), v1874(0x1)

    Begin block 0x1879
    prev=[0x1864], succ=[]
    =================================
    0x1879: THROW 

    Begin block 0x187a
    prev=[0x1864], succ=[0x188d, 0x188e]
    =================================
    0x187b: v187b(0x20) = CONST 
    0x187d: v187d = MUL v187b(0x20), v186d(0x0)
    0x187e: v187e = ADD v187d, vac6
    0x187f: v187f = MLOAD v187e
    0x1881: v1881(0x0) = CONST 
    0x1883: v1883(0x6) = CONST 
    0x1886: v1886(0x1) = LT v1881(0x0), v1883(0x6)
    0x1887: v1887(0x0) = ISZERO v1886(0x1)
    0x1888: v1888(0x1) = ISZERO v1887(0x0)
    0x1889: v1889(0x188e) = CONST 
    0x188c: JUMPI v1889(0x188e), v1888(0x1)

    Begin block 0x188d
    prev=[0x187a], succ=[]
    =================================
    0x188d: THROW 

    Begin block 0x188e
    prev=[0x187a], succ=[0x18a1, 0x18a2]
    =================================
    0x188f: v188f(0x20) = CONST 
    0x1891: v1891 = MUL v188f(0x20), v1881(0x0)
    0x1892: v1892 = ADD v1891, vaec
    0x1893: v1893 = MLOAD v1892
    0x1895: v1895(0x1) = CONST 
    0x1897: v1897(0x8) = CONST 
    0x189a: v189a(0x1) = LT v1895(0x1), v1897(0x8)
    0x189b: v189b(0x0) = ISZERO v189a(0x1)
    0x189c: v189c(0x1) = ISZERO v189b(0x0)
    0x189d: v189d(0x18a2) = CONST 
    0x18a0: JUMPI v189d(0x18a2), v189c(0x1)

    Begin block 0x18a1
    prev=[0x188e], succ=[]
    =================================
    0x18a1: THROW 

    Begin block 0x18a2
    prev=[0x188e], succ=[0x18b6, 0x18b7]
    =================================
    0x18a3: v18a3(0x20) = CONST 
    0x18a5: v18a5 = MUL v18a3(0x20), v1895(0x1)
    0x18a6: v18a6 = ADD v18a5, vac6
    0x18a7: v18a7 = MLOAD v18a6
    0x18a8: v18a8 = ADDRESS 
    0x18aa: v18aa(0x1) = CONST 
    0x18ac: v18ac(0x6) = CONST 
    0x18af: v18af(0x1) = LT v18aa(0x1), v18ac(0x6)
    0x18b0: v18b0(0x0) = ISZERO v18af(0x1)
    0x18b1: v18b1(0x1) = ISZERO v18b0(0x0)
    0x18b2: v18b2(0x18b7) = CONST 
    0x18b5: JUMPI v18b2(0x18b7), v18b1(0x1)

    Begin block 0x18b6
    prev=[0x18a2], succ=[]
    =================================
    0x18b6: THROW 

    Begin block 0x18b7
    prev=[0x18a2], succ=[0x18ca, 0x18cb]
    =================================
    0x18b8: v18b8(0x20) = CONST 
    0x18ba: v18ba = MUL v18b8(0x20), v18aa(0x1)
    0x18bb: v18bb = ADD v18ba, vaec
    0x18bc: v18bc = MLOAD v18bb
    0x18be: v18be(0x3) = CONST 
    0x18c0: v18c0(0x8) = CONST 
    0x18c3: v18c3(0x1) = LT v18be(0x3), v18c0(0x8)
    0x18c4: v18c4(0x0) = ISZERO v18c3(0x1)
    0x18c5: v18c5(0x1) = ISZERO v18c4(0x0)
    0x18c6: v18c6(0x18cb) = CONST 
    0x18c9: JUMPI v18c6(0x18cb), v18c5(0x1)

    Begin block 0x18ca
    prev=[0x18b7], succ=[]
    =================================
    0x18ca: THROW 

    Begin block 0x18cb
    prev=[0x18b7], succ=[0x18de, 0x18df]
    =================================
    0x18cc: v18cc(0x20) = CONST 
    0x18ce: v18ce = MUL v18cc(0x20), v18be(0x3)
    0x18cf: v18cf = ADD v18ce, vac6
    0x18d0: v18d0 = MLOAD v18cf
    0x18d2: v18d2(0x2) = CONST 
    0x18d4: v18d4(0x6) = CONST 
    0x18d7: v18d7(0x1) = LT v18d2(0x2), v18d4(0x6)
    0x18d8: v18d8(0x0) = ISZERO v18d7(0x1)
    0x18d9: v18d9(0x1) = ISZERO v18d8(0x0)
    0x18da: v18da(0x18df) = CONST 
    0x18dd: JUMPI v18da(0x18df), v18d9(0x1)

    Begin block 0x18de
    prev=[0x18cb], succ=[]
    =================================
    0x18de: THROW 

    Begin block 0x18df
    prev=[0x18cb], succ=[0x18f2, 0x18f3]
    =================================
    0x18e0: v18e0(0x20) = CONST 
    0x18e2: v18e2 = MUL v18e0(0x20), v18d2(0x2)
    0x18e3: v18e3 = ADD v18e2, vaec
    0x18e4: v18e4 = MLOAD v18e3
    0x18e6: v18e6(0x3) = CONST 
    0x18e8: v18e8(0x6) = CONST 
    0x18eb: v18eb(0x1) = LT v18e6(0x3), v18e8(0x6)
    0x18ec: v18ec(0x0) = ISZERO v18eb(0x1)
    0x18ed: v18ed(0x1) = ISZERO v18ec(0x0)
    0x18ee: v18ee(0x18f3) = CONST 
    0x18f1: JUMPI v18ee(0x18f3), v18ed(0x1)

    Begin block 0x18f2
    prev=[0x18df], succ=[]
    =================================
    0x18f2: THROW 

    Begin block 0x18f3
    prev=[0x18df], succ=[0xb1d0xa5b]
    =================================
    0x18f4: v18f4(0x20) = CONST 
    0x18f6: v18f6 = MUL v18f4(0x20), v18e6(0x3)
    0x18f7: v18f7 = ADD v18f6, vaec
    0x18f8: v18f8 = MLOAD v18f7
    0x18f9: v18f9(0xb1d) = CONST 
    0x18fc: JUMP v18f9(0xb1d)

    Begin block 0xb1d0xa5b
    prev=[0x18f3], succ=[0xcf40xa5b, 0xcf00xa5b]
    =================================
    0xb1e0xa5b: va5bb1e(0x0) = CONST 
    0xb290xa5b: va5bb29(0x40) = CONST 
    0xb2b0xa5b: va5bb2b = MLOAD va5bb29(0x40)
    0xb2e0xa5b: va5bb2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb430xa5b: va5bb43 = AND va5bb2e(0xffffffffffffffffffffffffffffffffffffffff), v187f
    0xb440xa5b: va5bb44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb590xa5b: va5bb59 = AND va5bb44(0xffffffffffffffffffffffffffffffffffffffff), va5bb43
    0xb5a0xa5b: va5bb5a(0x1000000000000000000000000) = CONST 
    0xb680xa5b: va5bb68 = MUL va5bb5a(0x1000000000000000000000000), va5bb59
    0xb6a0xa5b: MSTORE va5bb2b, va5bb68
    0xb6b0xa5b: va5bb6b(0x14) = CONST 
    0xb6d0xa5b: va5bb6d = ADD va5bb6b(0x14), va5bb2b
    0xb700xa5b: MSTORE va5bb6d, v1893
    0xb710xa5b: va5bb71(0x20) = CONST 
    0xb730xa5b: va5bb73 = ADD va5bb71(0x20), va5bb6d
    0xb750xa5b: va5bb75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8a0xa5b: va5bb8a = AND va5bb75(0xffffffffffffffffffffffffffffffffffffffff), v18a7
    0xb8b0xa5b: va5bb8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba00xa5b: va5bba0 = AND va5bb8b(0xffffffffffffffffffffffffffffffffffffffff), va5bb8a
    0xba10xa5b: va5bba1(0x1000000000000000000000000) = CONST 
    0xbaf0xa5b: va5bbaf = MUL va5bba1(0x1000000000000000000000000), va5bba0
    0xbb10xa5b: MSTORE va5bb73, va5bbaf
    0xbb20xa5b: va5bbb2(0x14) = CONST 
    0xbb40xa5b: va5bbb4 = ADD va5bbb2(0x14), va5bb73
    0xbb60xa5b: va5bbb6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbcb0xa5b: va5bbcb = AND va5bbb6(0xffffffffffffffffffffffffffffffffffffffff), v18a8
    0xbcc0xa5b: va5bbcc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe10xa5b: va5bbe1 = AND va5bbcc(0xffffffffffffffffffffffffffffffffffffffff), va5bbcb
    0xbe20xa5b: va5bbe2(0x1000000000000000000000000) = CONST 
    0xbf00xa5b: va5bbf0 = MUL va5bbe2(0x1000000000000000000000000), va5bbe1
    0xbf20xa5b: MSTORE va5bbb4, va5bbf0
    0xbf30xa5b: va5bbf3(0x14) = CONST 
    0xbf50xa5b: va5bbf5 = ADD va5bbf3(0x14), va5bbb4
    0xbf80xa5b: MSTORE va5bbf5, v18bc
    0xbf90xa5b: va5bbf9(0x20) = CONST 
    0xbfb0xa5b: va5bbfb = ADD va5bbf9(0x20), va5bbf5
    0xbfd0xa5b: va5bbfd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc120xa5b: va5bc12 = AND va5bbfd(0xffffffffffffffffffffffffffffffffffffffff), v18d0
    0xc130xa5b: va5bc13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc280xa5b: va5bc28 = AND va5bc13(0xffffffffffffffffffffffffffffffffffffffff), va5bc12
    0xc290xa5b: va5bc29(0x1000000000000000000000000) = CONST 
    0xc370xa5b: va5bc37 = MUL va5bc29(0x1000000000000000000000000), va5bc28
    0xc390xa5b: MSTORE va5bbfb, va5bc37
    0xc3a0xa5b: va5bc3a(0x14) = CONST 
    0xc3c0xa5b: va5bc3c = ADD va5bc3a(0x14), va5bbfb
    0xc3f0xa5b: MSTORE va5bc3c, v18e4
    0xc400xa5b: va5bc40(0x20) = CONST 
    0xc420xa5b: va5bc42 = ADD va5bc40(0x20), va5bc3c
    0xc450xa5b: MSTORE va5bc42, v18f8
    0xc460xa5b: va5bc46(0x20) = CONST 
    0xc480xa5b: va5bc48 = ADD va5bc46(0x20), va5bc42
    0xc530xa5b: va5bc53(0x40) = CONST 
    0xc550xa5b: va5bc55 = MLOAD va5bc53(0x40)
    0xc580xa5b: va5bc58 = SUB va5bc48, va5bc55
    0xc5a0xa5b: va5bc5a = SHA3 va5bc55, va5bc58
    0xc5d0xa5b: va5bc5d(0x1) = CONST 
    0xc5f0xa5b: va5bc5f(0x0) = CONST 
    0xc620xa5b: va5bc62 = SLOAD va5bc5d(0x1)
    0xc640xa5b: va5bc64(0x100) = CONST 
    0xc670xa5b: va5bc67(0x1) = EXP va5bc64(0x100), va5bc5f(0x0)
    0xc690xa5b: va5bc69 = DIV va5bc62, va5bc67(0x1)
    0xc6a0xa5b: va5bc6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc7f0xa5b: va5bc7f = AND va5bc6a(0xffffffffffffffffffffffffffffffffffffffff), va5bc69
    0xc800xa5b: va5bc80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc950xa5b: va5bc95 = AND va5bc80(0xffffffffffffffffffffffffffffffffffffffff), va5bc7f
    0xc960xa5b: va5bc96(0x20158c44) = CONST 
    0xc9c0xa5b: va5bc9c(0x40) = CONST 
    0xc9e0xa5b: va5bc9e = MLOAD va5bc9c(0x40)
    0xca00xa5b: va5bca0(0xffffffff) = CONST 
    0xca50xa5b: va5bca5(0x20158c44) = AND va5bca0(0xffffffff), va5bc96(0x20158c44)
    0xca60xa5b: va5bca6(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xcc40xa5b: va5bcc4(0x20158c4400000000000000000000000000000000000000000000000000000000) = MUL va5bca6(0x100000000000000000000000000000000000000000000000000000000), va5bca5(0x20158c44)
    0xcc60xa5b: MSTORE va5bc9e, va5bcc4(0x20158c4400000000000000000000000000000000000000000000000000000000)
    0xcc70xa5b: va5bcc7(0x4) = CONST 
    0xcc90xa5b: va5bcc9 = ADD va5bcc7(0x4), va5bc9e
    0xccc0xa5b: va5bccc(0x0) = CONST 
    0xcce0xa5b: va5bcce(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT va5bccc(0x0)
    0xccf0xa5b: va5bccf = AND va5bcce(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), va5bc5a
    0xcd00xa5b: va5bcd0(0x0) = CONST 
    0xcd20xa5b: va5bcd2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT va5bcd0(0x0)
    0xcd30xa5b: va5bcd3 = AND va5bcd2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), va5bccf
    0xcd50xa5b: MSTORE va5bcc9, va5bcd3
    0xcd60xa5b: va5bcd6(0x20) = CONST 
    0xcd80xa5b: va5bcd8 = ADD va5bcd6(0x20), va5bcc9
    0xcdc0xa5b: va5bcdc(0x20) = CONST 
    0xcde0xa5b: va5bcde(0x40) = CONST 
    0xce00xa5b: va5bce0 = MLOAD va5bcde(0x40)
    0xce30xa5b: va5bce3 = SUB va5bcd8, va5bce0
    0xce50xa5b: va5bce5(0x0) = CONST 
    0xce90xa5b: va5bce9 = EXTCODESIZE va5bc95
    0xcea0xa5b: va5bcea = ISZERO va5bce9
    0xceb0xa5b: va5bceb = ISZERO va5bcea
    0xcec0xa5b: va5bcec(0xcf4) = CONST 
    0xcef0xa5b: JUMPI va5bcec(0xcf4), va5bceb

    Begin block 0xcf40xa5b
    prev=[0xb1d0xa5b], succ=[0xcfd0xa5b, 0xd010xa5b]
    =================================
    0xcf50xa5b: va5bcf5 = GAS 
    0xcf60xa5b: va5bcf6 = CALL va5bcf5, va5bc95, va5bce5(0x0), va5bce0, va5bce3, va5bce0, va5bcdc(0x20)
    0xcf70xa5b: va5bcf7 = ISZERO va5bcf6
    0xcf80xa5b: va5bcf8 = ISZERO va5bcf7
    0xcf90xa5b: va5bcf9(0xd01) = CONST 
    0xcfc0xa5b: JUMPI va5bcf9(0xd01), va5bcf8

    Begin block 0xcfd0xa5b
    prev=[0xcf40xa5b], succ=[]
    =================================
    0xcfd0xa5b: va5bcfd(0x0) = CONST 
    0xd000xa5b: REVERT va5bcfd(0x0), va5bcfd(0x0)

    Begin block 0xd010xa5b
    prev=[0xcf40xa5b], succ=[0x18fd]
    =================================
    0xd050xa5b: va5bd05(0x40) = CONST 
    0xd070xa5b: va5bd07 = MLOAD va5bd05(0x40)
    0xd090xa5b: va5bd09 = MLOAD va5bd07
    0xd190xa5b: JUMP v1869(0x18fd)

    Begin block 0x18fd
    prev=[0xd010xa5b], succ=[0x1904, 0x1908]
    =================================
    0x18fe: v18fe = ISZERO va5bd09
    0x18ff: v18ff = ISZERO v18fe
    0x1900: v1900(0x1908) = CONST 
    0x1903: JUMPI v1900(0x1908), v18ff

    Begin block 0x1904
    prev=[0x18fd], succ=[]
    =================================
    0x1904: v1904(0x0) = CONST 
    0x1907: REVERT v1904(0x0), v1904(0x0)

    Begin block 0x1908
    prev=[0x18fd], succ=[0x1916, 0x1917]
    =================================
    0x190a: v190a(0x1) = CONST 
    0x190c: v190c(0x8) = CONST 
    0x190f: v190f(0x1) = LT v190a(0x1), v190c(0x8)
    0x1910: v1910(0x0) = ISZERO v190f(0x1)
    0x1911: v1911(0x1) = ISZERO v1910(0x0)
    0x1912: v1912(0x1917) = CONST 
    0x1915: JUMPI v1912(0x1917), v1911(0x1)

    Begin block 0x1916
    prev=[0x1908], succ=[]
    =================================
    0x1916: THROW 

    Begin block 0x1917
    prev=[0x1908], succ=[0x1945, 0x1946]
    =================================
    0x1918: v1918(0x20) = CONST 
    0x191a: v191a = MUL v1918(0x20), v190a(0x1)
    0x191b: v191b = ADD v191a, vac6
    0x191c: v191c = MLOAD v191b
    0x191d: v191d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1932: v1932 = AND v191d(0xffffffffffffffffffffffffffffffffffffffff), v191c
    0x1933: v1933(0xa9059cbb) = CONST 
    0x1939: v1939(0x2) = CONST 
    0x193b: v193b(0x8) = CONST 
    0x193e: v193e(0x1) = LT v1939(0x2), v193b(0x8)
    0x193f: v193f(0x0) = ISZERO v193e(0x1)
    0x1940: v1940(0x1) = ISZERO v193f(0x0)
    0x1941: v1941(0x1946) = CONST 
    0x1944: JUMPI v1941(0x1946), v1940(0x1)

    Begin block 0x1945
    prev=[0x1917], succ=[]
    =================================
    0x1945: THROW 

    Begin block 0x1946
    prev=[0x1917], succ=[0x1959, 0x195a]
    =================================
    0x1947: v1947(0x20) = CONST 
    0x1949: v1949 = MUL v1947(0x20), v1939(0x2)
    0x194a: v194a = ADD v1949, vac6
    0x194b: v194b = MLOAD v194a
    0x194d: v194d(0x0) = CONST 
    0x194f: v194f(0x6) = CONST 
    0x1952: v1952(0x1) = LT v194d(0x0), v194f(0x6)
    0x1953: v1953(0x0) = ISZERO v1952(0x1)
    0x1954: v1954(0x1) = ISZERO v1953(0x0)
    0x1955: v1955(0x195a) = CONST 
    0x1958: JUMPI v1955(0x195a), v1954(0x1)

    Begin block 0x1959
    prev=[0x1946], succ=[]
    =================================
    0x1959: THROW 

    Begin block 0x195a
    prev=[0x1946], succ=[0x19df, 0x19e3]
    =================================
    0x195b: v195b(0x20) = CONST 
    0x195d: v195d = MUL v195b(0x20), v194d(0x0)
    0x195e: v195e = ADD v195d, vaec
    0x195f: v195f = MLOAD v195e
    0x1960: v1960(0x40) = CONST 
    0x1962: v1962 = MLOAD v1960(0x40)
    0x1964: v1964(0xffffffff) = CONST 
    0x1969: v1969 = AND v1964(0xffffffff), v1933(0xa9059cbb)
    0x196a: v196a(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1988: v1988 = MUL v196a(0x100000000000000000000000000000000000000000000000000000000), v1969
    0x198a: MSTORE v1962, v1988
    0x198b: v198b(0x4) = CONST 
    0x198d: v198d = ADD v198b(0x4), v1962
    0x1990: v1990(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19a5: v19a5 = AND v1990(0xffffffffffffffffffffffffffffffffffffffff), v194b
    0x19a6: v19a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19bb: v19bb = AND v19a6(0xffffffffffffffffffffffffffffffffffffffff), v19a5
    0x19bd: MSTORE v198d, v19bb
    0x19be: v19be(0x20) = CONST 
    0x19c0: v19c0 = ADD v19be(0x20), v198d
    0x19c3: MSTORE v19c0, v195f
    0x19c4: v19c4(0x20) = CONST 
    0x19c6: v19c6 = ADD v19c4(0x20), v19c0
    0x19cb: v19cb(0x20) = CONST 
    0x19cd: v19cd(0x40) = CONST 
    0x19cf: v19cf = MLOAD v19cd(0x40)
    0x19d2: v19d2 = SUB v19c6, v19cf
    0x19d4: v19d4(0x0) = CONST 
    0x19d8: v19d8 = EXTCODESIZE v1932
    0x19d9: v19d9 = ISZERO v19d8
    0x19da: v19da = ISZERO v19d9
    0x19db: v19db(0x19e3) = CONST 
    0x19de: JUMPI v19db(0x19e3), v19da

    Begin block 0x19df
    prev=[0x195a], succ=[]
    =================================
    0x19df: v19df(0x0) = CONST 
    0x19e2: REVERT v19df(0x0), v19df(0x0)

    Begin block 0x19e3
    prev=[0x195a], succ=[0x19ec, 0x19f0]
    =================================
    0x19e4: v19e4 = GAS 
    0x19e5: v19e5 = CALL v19e4, v1932, v19d4(0x0), v19cf, v19d2, v19cf, v19cb(0x20)
    0x19e6: v19e6 = ISZERO v19e5
    0x19e7: v19e7 = ISZERO v19e6
    0x19e8: v19e8(0x19f0) = CONST 
    0x19eb: JUMPI v19e8(0x19f0), v19e7

    Begin block 0x19ec
    prev=[0x19e3], succ=[]
    =================================
    0x19ec: v19ec(0x0) = CONST 
    0x19ef: REVERT v19ec(0x0), v19ec(0x0)

    Begin block 0x19f0
    prev=[0x19e3], succ=[0x1a01, 0x1a05]
    =================================
    0x19f4: v19f4(0x40) = CONST 
    0x19f6: v19f6 = MLOAD v19f4(0x40)
    0x19f8: v19f8 = MLOAD v19f6
    0x19fb: v19fb = ISZERO v19f8
    0x19fc: v19fc = ISZERO v19fb
    0x19fd: v19fd(0x1a05) = CONST 
    0x1a00: JUMPI v19fd(0x1a05), v19fc

    Begin block 0x1a01
    prev=[0x19f0], succ=[]
    =================================
    0x1a01: v1a01(0x0) = CONST 
    0x1a04: REVERT v1a01(0x0), v1a01(0x0)

    Begin block 0x1a05
    prev=[0x19f0], succ=[0x1a13, 0x1a14]
    =================================
    0x1a07: v1a07(0x0) = CONST 
    0x1a09: v1a09(0x6) = CONST 
    0x1a0c: v1a0c(0x1) = LT v1a07(0x0), v1a09(0x6)
    0x1a0d: v1a0d(0x0) = ISZERO v1a0c(0x1)
    0x1a0e: v1a0e(0x1) = ISZERO v1a0d(0x0)
    0x1a0f: v1a0f(0x1a14) = CONST 
    0x1a12: JUMPI v1a0f(0x1a14), v1a0e(0x1)

    Begin block 0x1a13
    prev=[0x1a05], succ=[]
    =================================
    0x1a13: THROW 

    Begin block 0x1a14
    prev=[0x1a05], succ=[0xb10]
    =================================
    0x1a15: v1a15(0x20) = CONST 
    0x1a17: v1a17 = MUL v1a15(0x20), v1a07(0x0)
    0x1a18: v1a18 = ADD v1a17, vaec
    0x1a19: v1a19 = MLOAD v1a18
    0x1a23: JUMP vaba(0xb10)

    Begin block 0xb10
    prev=[0x1a14], succ=[]
    =================================
    0xb1c: RETURNPRIVATE va5barg7, v1a19

    Begin block 0xcf00xa5b
    prev=[0xb1d0xa5b], succ=[]
    =================================
    0xcf00xa5b: va5bcf0(0x0) = CONST 
    0xcf30xa5b: REVERT va5bcf0(0x0), va5bcf0(0x0)

}

function fallback()() public {
    Begin block 0xc5
    prev=[], succ=[]
    =================================
    0xc6: STOP 

}

function approveToken(address,uint256)() public {
    Begin block 0xc7
    prev=[], succ=[0xce, 0xd2]
    =================================
    0xc8: vc8 = CALLVALUE 
    0xc9: vc9 = ISZERO vc8
    0xca: vca(0xd2) = CONST 
    0xcd: JUMPI vca(0xd2), vc9

    Begin block 0xce
    prev=[0xc7], succ=[]
    =================================
    0xce: vce(0x0) = CONST 
    0xd1: REVERT vce(0x0), vce(0x0)

    Begin block 0xd2
    prev=[0xc7], succ=[0x107]
    =================================
    0xd3: vd3(0x107) = CONST 
    0xd6: vd6(0x4) = CONST 
    0xda: vda = CALLDATALOAD vd6(0x4)
    0xdb: vdb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf0: vf0 = AND vdb(0xffffffffffffffffffffffffffffffffffffffff), vda
    0xf2: vf2(0x20) = CONST 
    0xf4: vf4(0x24) = ADD vf2(0x20), vd6(0x4)
    0xf9: vf9 = CALLDATALOAD vf4(0x24)
    0xfb: vfb(0x20) = CONST 
    0xfd: vfd(0x44) = ADD vfb(0x20), vf4(0x24)
    0x103: v103(0x581) = CONST 
    0x106: CALLPRIVATE v103(0x581), vf9, vf0, vd3(0x107)

    Begin block 0x107
    prev=[0xd2], succ=[]
    =================================
    0x108: STOP 

}

function 0xd1a(vd1aarg0, vd1aarg1) private {
    Begin block 0xd1a
    prev=[], succ=[0xd73, 0xd77]
    =================================
    0xd1b: vd1b(0x0) = CONST 
    0xd1e: vd1e(0x0) = CONST 
    0xd21: vd21 = SLOAD vd1b(0x0)
    0xd23: vd23(0x100) = CONST 
    0xd26: vd26(0x1) = EXP vd23(0x100), vd1e(0x0)
    0xd28: vd28 = DIV vd21, vd26(0x1)
    0xd29: vd29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd3e: vd3e = AND vd29(0xffffffffffffffffffffffffffffffffffffffff), vd28
    0xd3f: vd3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd54: vd54 = AND vd3f(0xffffffffffffffffffffffffffffffffffffffff), vd3e
    0xd55: vd55 = CALLER 
    0xd56: vd56(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd6b: vd6b = AND vd56(0xffffffffffffffffffffffffffffffffffffffff), vd55
    0xd6c: vd6c = EQ vd6b, vd54
    0xd6d: vd6d = ISZERO vd6c
    0xd6e: vd6e = ISZERO vd6d
    0xd6f: vd6f(0xd77) = CONST 
    0xd72: JUMPI vd6f(0xd77), vd6e

    Begin block 0xd73
    prev=[0xd1a], succ=[]
    =================================
    0xd73: vd73(0x0) = CONST 
    0xd76: REVERT vd73(0x0), vd73(0x0)

    Begin block 0xd77
    prev=[0xd1a], succ=[0xdd4, 0xdd8]
    =================================
    0xd78: vd78(0x0) = CONST 
    0xd7c: vd7c = SLOAD vd78(0x0)
    0xd7e: vd7e(0x100) = CONST 
    0xd81: vd81(0x1) = EXP vd7e(0x100), vd78(0x0)
    0xd83: vd83 = DIV vd7c, vd81(0x1)
    0xd84: vd84(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd99: vd99 = AND vd84(0xffffffffffffffffffffffffffffffffffffffff), vd83
    0xd9a: vd9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdaf: vdaf = AND vd9a(0xffffffffffffffffffffffffffffffffffffffff), vd99
    0xdb0: vdb0(0x8fc) = CONST 
    0xdb6: vdb6 = ISZERO vd1aarg0
    0xdb7: vdb7 = MUL vdb6, vdb0(0x8fc)
    0xdb9: vdb9(0x40) = CONST 
    0xdbb: vdbb = MLOAD vdb9(0x40)
    0xdbc: vdbc(0x0) = CONST 
    0xdbe: vdbe(0x40) = CONST 
    0xdc0: vdc0 = MLOAD vdbe(0x40)
    0xdc3: vdc3 = SUB vdbb, vdc0
    0xdc8: vdc8 = CALL vdb7, vdaf, vd1aarg0, vdc0, vdc3, vdc0, vdbc(0x0)
    0xdce: vdce = ISZERO vdc8
    0xdcf: vdcf = ISZERO vdce
    0xdd0: vdd0(0xdd8) = CONST 
    0xdd3: JUMPI vdd0(0xdd8), vdcf

    Begin block 0xdd4
    prev=[0xd77], succ=[]
    =================================
    0xdd4: vdd4(0x0) = CONST 
    0xdd7: REVERT vdd4(0x0), vdd4(0x0)

    Begin block 0xdd8
    prev=[0xd77], succ=[]
    =================================
    0xddc: RETURNPRIVATE vd1aarg1, vd1b(0x0)

}

