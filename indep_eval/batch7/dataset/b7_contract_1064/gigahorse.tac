// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1064
// Public functions (18):
//   allowTransfers(address[])  [0x136ef18a]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   creator()  [0x2d05d3f]
//   decimals()  [0x313ce567]
//   disallowTransfers(address[])  [0xbbc8e3cb]
//   emergencyERC20Drain(address,uint256)  [0xdb0e16f1]
//   fallback()  [0x00000000]
//   issue(address[],uint256)  [0x42958b54]
//   name()  [0x6fdde03]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   whitelist(address)  [0x9b19251a]
// Storage (5 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (3):
//   burn(uint256) guarded by 0x0
//   issue(address[],uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x3_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3a2dc]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2eedc: v2eedc(0x3a2dc) = CONST 
    0x2eefc: JUMPI v2eedc(0x3a2dc), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x3acdc]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x2d05d3f) = CONST 
    0x3c: v3c = EQ v37(0x2d05d3f), v35
    0x2f8dc: v2f8dc(0x3acdc) = CONST 
    0x2f8fc: JUMPI v2f8dc(0x3acdc), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x3b6dc]
    =================================
    0x42: v42(0x6fdde03) = CONST 
    0x47: v47 = EQ v42(0x6fdde03), v35
    0x302dc: v302dc(0x3b6dc) = CONST 
    0x302fc: JUMPI v302dc(0x3b6dc), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x3c0dc]
    =================================
    0x4d: v4d(0x95ea7b3) = CONST 
    0x52: v52 = EQ v4d(0x95ea7b3), v35
    0x30cdc: v30cdc(0x3c0dc) = CONST 
    0x30cfc: JUMPI v30cdc(0x3c0dc), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x3cadc]
    =================================
    0x58: v58(0x136ef18a) = CONST 
    0x5d: v5d = EQ v58(0x136ef18a), v35
    0x316dc: v316dc(0x3cadc) = CONST 
    0x316fc: JUMPI v316dc(0x3cadc), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x3d4dc]
    =================================
    0x63: v63(0x18160ddd) = CONST 
    0x68: v68 = EQ v63(0x18160ddd), v35
    0x320dc: v320dc(0x3d4dc) = CONST 
    0x320fc: JUMPI v320dc(0x3d4dc), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x3dedc]
    =================================
    0x6e: v6e(0x23b872dd) = CONST 
    0x73: v73 = EQ v6e(0x23b872dd), v35
    0x32adc: v32adc(0x3dedc) = CONST 
    0x32afc: JUMPI v32adc(0x3dedc), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x3e8dc]
    =================================
    0x79: v79(0x313ce567) = CONST 
    0x7e: v7e = EQ v79(0x313ce567), v35
    0x334dc: v334dc(0x3e8dc) = CONST 
    0x334fc: JUMPI v334dc(0x3e8dc), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x3f2dc]
    =================================
    0x84: v84(0x42958b54) = CONST 
    0x89: v89 = EQ v84(0x42958b54), v35
    0x33edc: v33edc(0x3f2dc) = CONST 
    0x33efc: JUMPI v33edc(0x3f2dc), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x3fcdc]
    =================================
    0x8f: v8f(0x42966c68) = CONST 
    0x94: v94 = EQ v8f(0x42966c68), v35
    0x348dc: v348dc(0x3fcdc) = CONST 
    0x348fc: JUMPI v348dc(0x3fcdc), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x406dc]
    =================================
    0x9a: v9a(0x70a08231) = CONST 
    0x9f: v9f = EQ v9a(0x70a08231), v35
    0x352dc: v352dc(0x406dc) = CONST 
    0x352fc: JUMPI v352dc(0x406dc), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x410dc]
    =================================
    0xa5: va5(0x95d89b41) = CONST 
    0xaa: vaa = EQ va5(0x95d89b41), v35
    0x35cdc: v35cdc(0x410dc) = CONST 
    0x35cfc: JUMPI v35cdc(0x410dc), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x41adc]
    =================================
    0xb0: vb0(0x9b19251a) = CONST 
    0xb5: vb5 = EQ vb0(0x9b19251a), v35
    0x366dc: v366dc(0x41adc) = CONST 
    0x366fc: JUMPI v366dc(0x41adc), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x424dc]
    =================================
    0xbb: vbb(0xa9059cbb) = CONST 
    0xc0: vc0 = EQ vbb(0xa9059cbb), v35
    0x370dc: v370dc(0x424dc) = CONST 
    0x370fc: JUMPI v370dc(0x424dc), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x42edc]
    =================================
    0xc6: vc6(0xbbc8e3cb) = CONST 
    0xcb: vcb = EQ vc6(0xbbc8e3cb), v35
    0x37adc: v37adc(0x42edc) = CONST 
    0x37afc: JUMPI v37adc(0x42edc), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x438dc]
    =================================
    0xd1: vd1(0xdb0e16f1) = CONST 
    0xd6: vd6 = EQ vd1(0xdb0e16f1), v35
    0x384dc: v384dc(0x438dc) = CONST 
    0x384fc: JUMPI v384dc(0x438dc), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x442dc]
    =================================
    0xdc: vdc(0xdd62ed3e) = CONST 
    0xe1: ve1 = EQ vdc(0xdd62ed3e), v35
    0x38edc: v38edc(0x442dc) = CONST 
    0x38efc: JUMPI v38edc(0x442dc), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0x3a2dc, 0x44cdc]
    =================================
    0xe7: ve7(0xf2fde38b) = CONST 
    0xec: vec = EQ ve7(0xf2fde38b), v35
    0x398dc: v398dc(0x44cdc) = CONST 
    0x398fc: JUMPI v398dc(0x44cdc), vec

    Begin block 0x3a2dc
    prev=[0x0, 0xe6], succ=[]
    =================================
    0x3a2fc: v3a2fc(0xf1) = CONST 
    0x3a31c: CALLPRIVATE v3a2fc(0xf1)

    Begin block 0x44cdc
    prev=[0xe6], succ=[]
    =================================
    0x44cfc: v44cfc(0x672) = CONST 
    0x44d1c: CALLPRIVATE v44cfc(0x672)

    Begin block 0x442dc
    prev=[0xdb], succ=[]
    =================================
    0x442fc: v442fc(0x606) = CONST 
    0x4431c: CALLPRIVATE v442fc(0x606)

    Begin block 0x438dc
    prev=[0xd0], succ=[]
    =================================
    0x438fc: v438fc(0x5c4) = CONST 
    0x4391c: CALLPRIVATE v438fc(0x5c4)

    Begin block 0x42edc
    prev=[0xc5], succ=[]
    =================================
    0x42efc: v42efc(0x56a) = CONST 
    0x42f1c: CALLPRIVATE v42efc(0x56a)

    Begin block 0x424dc
    prev=[0xba], succ=[]
    =================================
    0x424fc: v424fc(0x510) = CONST 
    0x4251c: CALLPRIVATE v424fc(0x510)

    Begin block 0x41adc
    prev=[0xaf], succ=[]
    =================================
    0x41afc: v41afc(0x4bf) = CONST 
    0x41b1c: CALLPRIVATE v41afc(0x4bf)

    Begin block 0x410dc
    prev=[0xa4], succ=[]
    =================================
    0x410fc: v410fc(0x431) = CONST 
    0x4111c: CALLPRIVATE v410fc(0x431)

    Begin block 0x406dc
    prev=[0x99], succ=[]
    =================================
    0x406fc: v406fc(0x3e4) = CONST 
    0x4071c: CALLPRIVATE v406fc(0x3e4)

    Begin block 0x3fcdc
    prev=[0x8e], succ=[]
    =================================
    0x3fcfc: v3fcfc(0x3c1) = CONST 
    0x3fd1c: CALLPRIVATE v3fcfc(0x3c1)

    Begin block 0x3f2dc
    prev=[0x83], succ=[]
    =================================
    0x3f2fc: v3f2fc(0x35e) = CONST 
    0x3f31c: CALLPRIVATE v3f2fc(0x35e)

    Begin block 0x3e8dc
    prev=[0x78], succ=[]
    =================================
    0x3e8fc: v3e8fc(0x32f) = CONST 
    0x3e91c: CALLPRIVATE v3e8fc(0x32f)

    Begin block 0x3dedc
    prev=[0x6d], succ=[]
    =================================
    0x3defc: v3defc(0x2b6) = CONST 
    0x3df1c: CALLPRIVATE v3defc(0x2b6)

    Begin block 0x3d4dc
    prev=[0x62], succ=[]
    =================================
    0x3d4fc: v3d4fc(0x28d) = CONST 
    0x3d51c: CALLPRIVATE v3d4fc(0x28d)

    Begin block 0x3cadc
    prev=[0x57], succ=[]
    =================================
    0x3cafc: v3cafc(0x233) = CONST 
    0x3cb1c: CALLPRIVATE v3cafc(0x233)

    Begin block 0x3c0dc
    prev=[0x4c], succ=[]
    =================================
    0x3c0fc: v3c0fc(0x1d9) = CONST 
    0x3c11c: CALLPRIVATE v3c0fc(0x1d9)

    Begin block 0x3b6dc
    prev=[0x41], succ=[]
    =================================
    0x3b6fc: v3b6fc(0x14b) = CONST 
    0x3b71c: CALLPRIVATE v3b6fc(0x14b)

    Begin block 0x3acdc
    prev=[0xd], succ=[]
    =================================
    0x3acfc: v3acfc(0xf6) = CONST 
    0x3ad1c: CALLPRIVATE v3acfc(0xf6)

}

function 0x10ba(v10baarg0, v10baarg1, v10baarg2) private {
    Begin block 0x10ba
    prev=[], succ=[0x110f, 0x115d]
    =================================
    0x10bb: v10bb(0x0) = CONST 
    0x10bd: v10bd(0x4) = CONST 
    0x10bf: v10bf(0x0) = CONST 
    0x10c1: v10c1 = CALLER 
    0x10c2: v10c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d7: v10d7 = AND v10c2(0xffffffffffffffffffffffffffffffffffffffff), v10c1
    0x10d8: v10d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10ed: v10ed = AND v10d8(0xffffffffffffffffffffffffffffffffffffffff), v10d7
    0x10ef: MSTORE v10bf(0x0), v10ed
    0x10f0: v10f0(0x20) = CONST 
    0x10f2: v10f2(0x20) = ADD v10f0(0x20), v10bf(0x0)
    0x10f5: MSTORE v10f2(0x20), v10bd(0x4)
    0x10f6: v10f6(0x20) = CONST 
    0x10f8: v10f8(0x40) = ADD v10f6(0x20), v10f2(0x20)
    0x10f9: v10f9(0x0) = CONST 
    0x10fb: v10fb = SHA3 v10f9(0x0), v10f8(0x40)
    0x10fc: v10fc(0x0) = CONST 
    0x10ff: v10ff = SLOAD v10fb
    0x1101: v1101(0x100) = CONST 
    0x1104: v1104(0x1) = EXP v1101(0x100), v10fc(0x0)
    0x1106: v1106 = DIV v10ff, v1104(0x1)
    0x1107: v1107(0xff) = CONST 
    0x1109: v1109 = AND v1107(0xff), v1106
    0x110b: v110b(0x115d) = CONST 
    0x110e: JUMPI v110b(0x115d), v1109

    Begin block 0x110f
    prev=[0x10ba], succ=[0x115d]
    =================================
    0x1110: v1110(0x4) = CONST 
    0x1112: v1112(0x0) = CONST 
    0x1115: v1115(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x112a: v112a = AND v1115(0xffffffffffffffffffffffffffffffffffffffff), v10baarg1
    0x112b: v112b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1140: v1140 = AND v112b(0xffffffffffffffffffffffffffffffffffffffff), v112a
    0x1142: MSTORE v1112(0x0), v1140
    0x1143: v1143(0x20) = CONST 
    0x1145: v1145(0x20) = ADD v1143(0x20), v1112(0x0)
    0x1148: MSTORE v1145(0x20), v1110(0x4)
    0x1149: v1149(0x20) = CONST 
    0x114b: v114b(0x40) = ADD v1149(0x20), v1145(0x20)
    0x114c: v114c(0x0) = CONST 
    0x114e: v114e = SHA3 v114c(0x0), v114b(0x40)
    0x114f: v114f(0x0) = CONST 
    0x1152: v1152 = SLOAD v114e
    0x1154: v1154(0x100) = CONST 
    0x1157: v1157(0x1) = EXP v1154(0x100), v114f(0x0)
    0x1159: v1159 = DIV v1152, v1157(0x1)
    0x115a: v115a(0xff) = CONST 
    0x115c: v115c = AND v115a(0xff), v1159
    0x7f44: v7f44(0x115d) = CONST 
    0x7f64: JUMP v7f44(0x115d)

    Begin block 0x115d
    prev=[0x10ba, 0x110f], succ=[0x1164, 0x1168]
    =================================
    0x115d_0x0: v115d_0 = PHI v1109, v115c
    0x115e: v115e = ISZERO v115d_0
    0x115f: v115f = ISZERO v115e
    0x1160: v1160(0x1168) = CONST 
    0x1163: JUMPI v1160(0x1168), v115f

    Begin block 0x1164
    prev=[0x115d], succ=[]
    =================================
    0x1164: v1164(0x0) = CONST 
    0x1167: REVERT v1164(0x0), v1164(0x0)

    Begin block 0x1168
    prev=[0x115d], succ=[0x1172]
    =================================
    0x1169: v1169(0x1172) = CONST 
    0x116e: v116e(0x199e) = CONST 
    0x1171: v1171_0 = CALLPRIVATE v116e(0x199e), v10baarg0, v10baarg1, v1169(0x1172)

    Begin block 0x1172
    prev=[0x1168], succ=[]
    =================================
    0x1179: RETURNPRIVATE v10baarg2, v1171_0

}

function 0x117a(v117aarg0, v117aarg1) private {
    Begin block 0x117a
    prev=[], succ=[0x11d4, 0x11d8]
    =================================
    0x117b: v117b(0x0) = CONST 
    0x117d: v117d(0x3) = CONST 
    0x117f: v117f(0x0) = CONST 
    0x1182: v1182 = SLOAD v117d(0x3)
    0x1184: v1184(0x100) = CONST 
    0x1187: v1187(0x1) = EXP v1184(0x100), v117f(0x0)
    0x1189: v1189 = DIV v1182, v1187(0x1)
    0x118a: v118a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x119f: v119f = AND v118a(0xffffffffffffffffffffffffffffffffffffffff), v1189
    0x11a0: v11a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11b5: v11b5 = AND v11a0(0xffffffffffffffffffffffffffffffffffffffff), v119f
    0x11b6: v11b6 = CALLER 
    0x11b7: v11b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11cc: v11cc = AND v11b7(0xffffffffffffffffffffffffffffffffffffffff), v11b6
    0x11cd: v11cd = EQ v11cc, v11b5
    0x11ce: v11ce = ISZERO v11cd
    0x11cf: v11cf = ISZERO v11ce
    0x11d0: v11d0(0x11d8) = CONST 
    0x11d3: JUMPI v11d0(0x11d8), v11cf

    Begin block 0x11d4
    prev=[0x117a], succ=[]
    =================================
    0x11d4: v11d4(0x0) = CONST 
    0x11d7: REVERT v11d4(0x0), v11d4(0x0)

    Begin block 0x11d8
    prev=[0x117a], succ=[0x11dd]
    =================================
    0x11d9: v11d9(0x0) = CONST 
    0x8944: v8944(0x11dd) = CONST 
    0x8964: JUMP v8944(0x11dd)

    Begin block 0x11dd
    prev=[0x11d8, 0x11fa], succ=[0x11e7, 0x1262]
    =================================
    0x11dd_0x0: v11dd_0 = PHI v11d9(0x0), v125a
    0x11df: v11df = MLOAD v117aarg0
    0x11e1: v11e1 = LT v11dd_0, v11df
    0x11e2: v11e2 = ISZERO v11e1
    0x11e3: v11e3(0x1262) = CONST 
    0x11e6: JUMPI v11e3(0x1262), v11e2

    Begin block 0x11e7
    prev=[0x11dd], succ=[0x11f9, 0x11fa]
    =================================
    0x11e7: v11e7(0x0) = CONST 
    0x11e7_0x0: v11e7_0 = PHI v11d9(0x0), v125a
    0x11e9: v11e9(0x4) = CONST 
    0x11eb: v11eb(0x0) = CONST 
    0x11f0: v11f0 = MLOAD v117aarg0
    0x11f2: v11f2 = LT v11e7_0, v11f0
    0x11f3: v11f3 = ISZERO v11f2
    0x11f4: v11f4 = ISZERO v11f3
    0x11f5: v11f5(0x11fa) = CONST 
    0x11f8: JUMPI v11f5(0x11fa), v11f4

    Begin block 0x11f9
    prev=[0x11e7], succ=[]
    =================================
    0x11f9: THROW 

    Begin block 0x11fa
    prev=[0x11e7], succ=[0x11dd]
    =================================
    0x11fa_0x0: v11fa_0 = PHI v11d9(0x0), v125a
    0x11fa_0x5: v11fa_5 = PHI v11d9(0x0), v125a
    0x11fc: v11fc(0x20) = CONST 
    0x11fe: v11fe = ADD v11fc(0x20), v117aarg0
    0x1200: v1200(0x20) = CONST 
    0x1202: v1202 = MUL v1200(0x20), v11fa_0
    0x1203: v1203 = ADD v1202, v11fe
    0x1204: v1204 = MLOAD v1203
    0x1205: v1205(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x121a: v121a = AND v1205(0xffffffffffffffffffffffffffffffffffffffff), v1204
    0x121b: v121b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1230: v1230 = AND v121b(0xffffffffffffffffffffffffffffffffffffffff), v121a
    0x1232: MSTORE v11eb(0x0), v1230
    0x1233: v1233(0x20) = CONST 
    0x1235: v1235 = ADD v1233(0x20), v11eb(0x0)
    0x1238: MSTORE v1235, v11e9(0x4)
    0x1239: v1239(0x20) = CONST 
    0x123b: v123b = ADD v1239(0x20), v1235
    0x123c: v123c(0x0) = CONST 
    0x123e: v123e = SHA3 v123c(0x0), v123b
    0x123f: v123f(0x0) = CONST 
    0x1241: v1241(0x100) = CONST 
    0x1244: v1244(0x1) = EXP v1241(0x100), v123f(0x0)
    0x1246: v1246 = SLOAD v123e
    0x1248: v1248(0xff) = CONST 
    0x124a: v124a(0xff) = MUL v1248(0xff), v1244(0x1)
    0x124b: v124b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v124a(0xff)
    0x124c: v124c = AND v124b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1246
    0x124f: v124f = ISZERO v11e7(0x0)
    0x1250: v1250 = ISZERO v124f
    0x1251: v1251 = MUL v1250, v1244(0x1)
    0x1252: v1252 = OR v1251, v124c
    0x1254: SSTORE v123e, v1252
    0x1258: v1258(0x1) = CONST 
    0x125a: v125a = ADD v1258(0x1), v11fa_5
    0x125e: v125e(0x11dd) = CONST 
    0x1261: JUMP v125e(0x11dd)

    Begin block 0x1262
    prev=[0x11dd], succ=[]
    =================================
    0x1265: RETURNPRIVATE v117aarg1

}

function name()() public {
    Begin block 0x14b
    prev=[], succ=[0x152, 0x156]
    =================================
    0x14c: v14c = CALLVALUE 
    0x14d: v14d = ISZERO v14c
    0x14e: v14e(0x156) = CONST 
    0x151: JUMPI v14e(0x156), v14d

    Begin block 0x152
    prev=[0x14b], succ=[]
    =================================
    0x152: v152(0x0) = CONST 
    0x155: REVERT v152(0x0), v152(0x0)

    Begin block 0x156
    prev=[0x14b], succ=[0x6d1]
    =================================
    0x157: v157(0x15e) = CONST 
    0x15a: v15a(0x6d1) = CONST 
    0x15d: JUMP v15a(0x6d1)

    Begin block 0x6d1
    prev=[0x156], succ=[0x15e]
    =================================
    0x6d2: v6d2(0x40) = CONST 
    0x6d5: v6d5 = MLOAD v6d2(0x40)
    0x6d8: v6d8 = ADD v6d5, v6d2(0x40)
    0x6d9: v6d9(0x40) = CONST 
    0x6db: MSTORE v6d9(0x40), v6d8
    0x6dd: v6dd(0xf) = CONST 
    0x6e0: MSTORE v6d5, v6dd(0xf)
    0x6e1: v6e1(0x20) = CONST 
    0x6e3: v6e3 = ADD v6e1(0x20), v6d5
    0x6e4: v6e4(0x546f6b656e46616e7320546f6b656e0000000000000000000000000000000000) = CONST 
    0x706: MSTORE v6e3, v6e4(0x546f6b656e46616e7320546f6b656e0000000000000000000000000000000000)
    0x709: JUMP v157(0x15e)

    Begin block 0x15e
    prev=[0x6d1], succ=[0x183]
    =================================
    0x15f: v15f(0x40) = CONST 
    0x161: v161 = MLOAD v15f(0x40)
    0x164: v164(0x20) = CONST 
    0x166: v166 = ADD v164(0x20), v161
    0x169: v169 = SUB v166, v161
    0x16b: MSTORE v161, v169
    0x16f: v16f = MLOAD v6d5
    0x171: MSTORE v166, v16f
    0x172: v172(0x20) = CONST 
    0x174: v174 = ADD v172(0x20), v166
    0x178: v178 = MLOAD v6d5
    0x17a: v17a(0x20) = CONST 
    0x17c: v17c = ADD v17a(0x20), v6d5
    0x181: v181(0x0) = CONST 
    0x3944: v3944(0x183) = CONST 
    0x3964: JUMP v3944(0x183)

    Begin block 0x183
    prev=[0x15e, 0x18c], succ=[0x18c, 0x19e]
    =================================
    0x183_0x0: v183_0 = PHI v181(0x0), v197
    0x186: v186 = LT v183_0, v178
    0x187: v187 = ISZERO v186
    0x188: v188(0x19e) = CONST 
    0x18b: JUMPI v188(0x19e), v187

    Begin block 0x18c
    prev=[0x183], succ=[0x183]
    =================================
    0x18c_0x0: v18c_0 = PHI v181(0x0), v197
    0x18e: v18e = ADD v17c, v18c_0
    0x18f: v18f = MLOAD v18e
    0x192: v192 = ADD v174, v18c_0
    0x193: MSTORE v192, v18f
    0x194: v194(0x20) = CONST 
    0x197: v197 = ADD v18c_0, v194(0x20)
    0x19a: v19a(0x183) = CONST 
    0x19d: JUMP v19a(0x183)

    Begin block 0x19e
    prev=[0x183], succ=[0x1b2, 0x1cb]
    =================================
    0x1a7: v1a7 = ADD v178, v174
    0x1a9: v1a9(0x1f) = CONST 
    0x1ab: v1ab = AND v1a9(0x1f), v178
    0x1ad: v1ad = ISZERO v1ab
    0x1ae: v1ae(0x1cb) = CONST 
    0x1b1: JUMPI v1ae(0x1cb), v1ad

    Begin block 0x1b2
    prev=[0x19e], succ=[0x1cb]
    =================================
    0x1b4: v1b4 = SUB v1a7, v1ab
    0x1b6: v1b6 = MLOAD v1b4
    0x1b7: v1b7(0x1) = CONST 
    0x1ba: v1ba(0x20) = CONST 
    0x1bc: v1bc = SUB v1ba(0x20), v1ab
    0x1bd: v1bd(0x100) = CONST 
    0x1c0: v1c0 = EXP v1bd(0x100), v1bc
    0x1c1: v1c1 = SUB v1c0, v1b7(0x1)
    0x1c2: v1c2 = NOT v1c1
    0x1c3: v1c3 = AND v1c2, v1b6
    0x1c5: MSTORE v1b4, v1c3
    0x1c6: v1c6(0x20) = CONST 
    0x1c8: v1c8 = ADD v1c6(0x20), v1b4
    0x4344: v4344(0x1cb) = CONST 
    0x4364: JUMP v4344(0x1cb)

    Begin block 0x1cb
    prev=[0x19e, 0x1b2], succ=[]
    =================================
    0x1cb_0x1: v1cb_1 = PHI v1a7, v1c8
    0x1d1: v1d1(0x40) = CONST 
    0x1d3: v1d3 = MLOAD v1d1(0x40)
    0x1d6: v1d6 = SUB v1cb_1, v1d3
    0x1d8: RETURN v1d3, v1d6

}

function 0x152a(v152aarg0, v152aarg1, v152aarg2, v152aarg3) private {
    Begin block 0x152a
    prev=[], succ=[0x15e3, 0x15e7]
    =================================
    0x152b: v152b(0x0) = CONST 
    0x152e: v152e(0x0) = CONST 
    0x1531: v1531(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1546: v1546 = AND v1531(0xffffffffffffffffffffffffffffffffffffffff), v152aarg2
    0x1547: v1547(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x155c: v155c = AND v1547(0xffffffffffffffffffffffffffffffffffffffff), v1546
    0x155e: MSTORE v152e(0x0), v155c
    0x155f: v155f(0x20) = CONST 
    0x1561: v1561(0x20) = ADD v155f(0x20), v152e(0x0)
    0x1564: MSTORE v1561(0x20), v152b(0x0)
    0x1565: v1565(0x20) = CONST 
    0x1567: v1567(0x40) = ADD v1565(0x20), v1561(0x20)
    0x1568: v1568(0x0) = CONST 
    0x156a: v156a = SHA3 v1568(0x0), v1567(0x40)
    0x156b: v156b = SLOAD v156a
    0x156c: v156c(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3) = CONST 
    0x1581: v1581(0xe31c71c4) = CONST 
    0x1589: v1589(0x0) = CONST 
    0x158b: v158b(0x40) = CONST 
    0x158d: v158d = MLOAD v158b(0x40)
    0x158e: v158e(0x20) = CONST 
    0x1590: v1590 = ADD v158e(0x20), v158d
    0x1591: MSTORE v1590, v1589(0x0)
    0x1592: v1592(0x40) = CONST 
    0x1594: v1594 = MLOAD v1592(0x40)
    0x1596: v1596(0xffffffff) = CONST 
    0x159b: v159b(0xe31c71c4) = AND v1596(0xffffffff), v1581(0xe31c71c4)
    0x159c: v159c(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x15ba: v15ba(0xe31c71c400000000000000000000000000000000000000000000000000000000) = MUL v159c(0x100000000000000000000000000000000000000000000000000000000), v159b(0xe31c71c4)
    0x15bc: MSTORE v1594, v15ba(0xe31c71c400000000000000000000000000000000000000000000000000000000)
    0x15bd: v15bd(0x4) = CONST 
    0x15bf: v15bf = ADD v15bd(0x4), v1594
    0x15c3: MSTORE v15bf, v156b
    0x15c4: v15c4(0x20) = CONST 
    0x15c6: v15c6 = ADD v15c4(0x20), v15bf
    0x15c9: MSTORE v15c6, v152aarg0
    0x15ca: v15ca(0x20) = CONST 
    0x15cc: v15cc = ADD v15ca(0x20), v15c6
    0x15d1: v15d1(0x20) = CONST 
    0x15d3: v15d3(0x40) = CONST 
    0x15d5: v15d5 = MLOAD v15d3(0x40)
    0x15d8: v15d8 = SUB v15cc, v15d5
    0x15dc: v15dc = EXTCODESIZE v156c(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3)
    0x15dd: v15dd = ISZERO v15dc
    0x15de: v15de = ISZERO v15dd
    0x15df: v15df(0x15e7) = CONST 
    0x15e2: JUMPI v15df(0x15e7), v15de

    Begin block 0x15e3
    prev=[0x152a], succ=[]
    =================================
    0x15e3: v15e3(0x0) = CONST 
    0x15e6: REVERT v15e3(0x0), v15e3(0x0)

    Begin block 0x15e7
    prev=[0x152a], succ=[0x15f4, 0x15f8]
    =================================
    0x15e8: v15e8(0x2c6) = CONST 
    0x15eb: v15eb = GAS 
    0x15ec: v15ec = SUB v15eb, v15e8(0x2c6)
    0x15ed: v15ed = DELEGATECALL v15ec, v156c(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3), v15d5, v15d8, v15d5, v15d1(0x20)
    0x15ee: v15ee = ISZERO v15ed
    0x15ef: v15ef = ISZERO v15ee
    0x15f0: v15f0(0x15f8) = CONST 
    0x15f3: JUMPI v15f0(0x15f8), v15ef

    Begin block 0x15f4
    prev=[0x15e7], succ=[]
    =================================
    0x15f4: v15f4(0x0) = CONST 
    0x15f7: REVERT v15f4(0x0), v15f4(0x0)

    Begin block 0x15f8
    prev=[0x15e7], succ=[0x1609, 0x171f]
    =================================
    0x15fc: v15fc(0x40) = CONST 
    0x15fe: v15fe = MLOAD v15fc(0x40)
    0x1600: v1600 = MLOAD v15fe
    0x1603: v1603 = ISZERO v1600
    0x1605: v1605(0x171f) = CONST 
    0x1608: JUMPI v1605(0x171f), v1603

    Begin block 0x1609
    prev=[0x15f8], succ=[0x16fe, 0x1702]
    =================================
    0x160a: v160a(0x1) = CONST 
    0x160c: v160c(0x0) = CONST 
    0x160f: v160f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1624: v1624 = AND v160f(0xffffffffffffffffffffffffffffffffffffffff), v152aarg2
    0x1625: v1625(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x163a: v163a = AND v1625(0xffffffffffffffffffffffffffffffffffffffff), v1624
    0x163c: MSTORE v160c(0x0), v163a
    0x163d: v163d(0x20) = CONST 
    0x163f: v163f(0x20) = ADD v163d(0x20), v160c(0x0)
    0x1642: MSTORE v163f(0x20), v160a(0x1)
    0x1643: v1643(0x20) = CONST 
    0x1645: v1645(0x40) = ADD v1643(0x20), v163f(0x20)
    0x1646: v1646(0x0) = CONST 
    0x1648: v1648 = SHA3 v1646(0x0), v1645(0x40)
    0x1649: v1649(0x0) = CONST 
    0x164b: v164b = CALLER 
    0x164c: v164c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1661: v1661 = AND v164c(0xffffffffffffffffffffffffffffffffffffffff), v164b
    0x1662: v1662(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1677: v1677 = AND v1662(0xffffffffffffffffffffffffffffffffffffffff), v1661
    0x1679: MSTORE v1649(0x0), v1677
    0x167a: v167a(0x20) = CONST 
    0x167c: v167c(0x20) = ADD v167a(0x20), v1649(0x0)
    0x167f: MSTORE v167c(0x20), v1648
    0x1680: v1680(0x20) = CONST 
    0x1682: v1682(0x40) = ADD v1680(0x20), v167c(0x20)
    0x1683: v1683(0x0) = CONST 
    0x1685: v1685 = SHA3 v1683(0x0), v1682(0x40)
    0x1686: v1686 = SLOAD v1685
    0x1687: v1687(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3) = CONST 
    0x169c: v169c(0xe31c71c4) = CONST 
    0x16a4: v16a4(0x0) = CONST 
    0x16a6: v16a6(0x40) = CONST 
    0x16a8: v16a8 = MLOAD v16a6(0x40)
    0x16a9: v16a9(0x20) = CONST 
    0x16ab: v16ab = ADD v16a9(0x20), v16a8
    0x16ac: MSTORE v16ab, v16a4(0x0)
    0x16ad: v16ad(0x40) = CONST 
    0x16af: v16af = MLOAD v16ad(0x40)
    0x16b1: v16b1(0xffffffff) = CONST 
    0x16b6: v16b6(0xe31c71c4) = AND v16b1(0xffffffff), v169c(0xe31c71c4)
    0x16b7: v16b7(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x16d5: v16d5(0xe31c71c400000000000000000000000000000000000000000000000000000000) = MUL v16b7(0x100000000000000000000000000000000000000000000000000000000), v16b6(0xe31c71c4)
    0x16d7: MSTORE v16af, v16d5(0xe31c71c400000000000000000000000000000000000000000000000000000000)
    0x16d8: v16d8(0x4) = CONST 
    0x16da: v16da = ADD v16d8(0x4), v16af
    0x16de: MSTORE v16da, v1686
    0x16df: v16df(0x20) = CONST 
    0x16e1: v16e1 = ADD v16df(0x20), v16da
    0x16e4: MSTORE v16e1, v152aarg0
    0x16e5: v16e5(0x20) = CONST 
    0x16e7: v16e7 = ADD v16e5(0x20), v16e1
    0x16ec: v16ec(0x20) = CONST 
    0x16ee: v16ee(0x40) = CONST 
    0x16f0: v16f0 = MLOAD v16ee(0x40)
    0x16f3: v16f3 = SUB v16e7, v16f0
    0x16f7: v16f7 = EXTCODESIZE v1687(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3)
    0x16f8: v16f8 = ISZERO v16f7
    0x16f9: v16f9 = ISZERO v16f8
    0x16fa: v16fa(0x1702) = CONST 
    0x16fd: JUMPI v16fa(0x1702), v16f9

    Begin block 0x16fe
    prev=[0x1609], succ=[]
    =================================
    0x16fe: v16fe(0x0) = CONST 
    0x1701: REVERT v16fe(0x0), v16fe(0x0)

    Begin block 0x1702
    prev=[0x1609], succ=[0x170f, 0x1713]
    =================================
    0x1703: v1703(0x2c6) = CONST 
    0x1706: v1706 = GAS 
    0x1707: v1707 = SUB v1706, v1703(0x2c6)
    0x1708: v1708 = DELEGATECALL v1707, v1687(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3), v16f0, v16f3, v16f0, v16ec(0x20)
    0x1709: v1709 = ISZERO v1708
    0x170a: v170a = ISZERO v1709
    0x170b: v170b(0x1713) = CONST 
    0x170e: JUMPI v170b(0x1713), v170a

    Begin block 0x170f
    prev=[0x1702], succ=[]
    =================================
    0x170f: v170f(0x0) = CONST 
    0x1712: REVERT v170f(0x0), v170f(0x0)

    Begin block 0x1713
    prev=[0x1702], succ=[0x171f]
    =================================
    0x1717: v1717(0x40) = CONST 
    0x1719: v1719 = MLOAD v1717(0x40)
    0x171b: v171b = MLOAD v1719
    0x171e: v171e = ISZERO v171b
    0x9344: v9344(0x171f) = CONST 
    0x9364: JUMP v9344(0x171f)

    Begin block 0x171f
    prev=[0x15f8, 0x1713], succ=[0x1725, 0x17fd]
    =================================
    0x171f_0x0: v171f_0 = PHI v1603, v171e
    0x1721: v1721(0x17fd) = CONST 
    0x1724: JUMPI v1721(0x17fd), v171f_0

    Begin block 0x1725
    prev=[0x171f], succ=[0x17dc, 0x17e0]
    =================================
    0x1726: v1726(0x0) = CONST 
    0x172a: v172a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x173f: v173f = AND v172a(0xffffffffffffffffffffffffffffffffffffffff), v152aarg1
    0x1740: v1740(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1755: v1755 = AND v1740(0xffffffffffffffffffffffffffffffffffffffff), v173f
    0x1757: MSTORE v1726(0x0), v1755
    0x1758: v1758(0x20) = CONST 
    0x175a: v175a(0x20) = ADD v1758(0x20), v1726(0x0)
    0x175d: MSTORE v175a(0x20), v1726(0x0)
    0x175e: v175e(0x20) = CONST 
    0x1760: v1760(0x40) = ADD v175e(0x20), v175a(0x20)
    0x1761: v1761(0x0) = CONST 
    0x1763: v1763 = SHA3 v1761(0x0), v1760(0x40)
    0x1764: v1764 = SLOAD v1763
    0x1765: v1765(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3) = CONST 
    0x177a: v177a(0x4e30a66c) = CONST 
    0x1782: v1782(0x0) = CONST 
    0x1784: v1784(0x40) = CONST 
    0x1786: v1786 = MLOAD v1784(0x40)
    0x1787: v1787(0x20) = CONST 
    0x1789: v1789 = ADD v1787(0x20), v1786
    0x178a: MSTORE v1789, v1782(0x0)
    0x178b: v178b(0x40) = CONST 
    0x178d: v178d = MLOAD v178b(0x40)
    0x178f: v178f(0xffffffff) = CONST 
    0x1794: v1794(0x4e30a66c) = AND v178f(0xffffffff), v177a(0x4e30a66c)
    0x1795: v1795(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x17b3: v17b3(0x4e30a66c00000000000000000000000000000000000000000000000000000000) = MUL v1795(0x100000000000000000000000000000000000000000000000000000000), v1794(0x4e30a66c)
    0x17b5: MSTORE v178d, v17b3(0x4e30a66c00000000000000000000000000000000000000000000000000000000)
    0x17b6: v17b6(0x4) = CONST 
    0x17b8: v17b8 = ADD v17b6(0x4), v178d
    0x17bc: MSTORE v17b8, v1764
    0x17bd: v17bd(0x20) = CONST 
    0x17bf: v17bf = ADD v17bd(0x20), v17b8
    0x17c2: MSTORE v17bf, v152aarg0
    0x17c3: v17c3(0x20) = CONST 
    0x17c5: v17c5 = ADD v17c3(0x20), v17bf
    0x17ca: v17ca(0x20) = CONST 
    0x17cc: v17cc(0x40) = CONST 
    0x17ce: v17ce = MLOAD v17cc(0x40)
    0x17d1: v17d1 = SUB v17c5, v17ce
    0x17d5: v17d5 = EXTCODESIZE v1765(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3)
    0x17d6: v17d6 = ISZERO v17d5
    0x17d7: v17d7 = ISZERO v17d6
    0x17d8: v17d8(0x17e0) = CONST 
    0x17db: JUMPI v17d8(0x17e0), v17d7

    Begin block 0x17dc
    prev=[0x1725], succ=[]
    =================================
    0x17dc: v17dc(0x0) = CONST 
    0x17df: REVERT v17dc(0x0), v17dc(0x0)

    Begin block 0x17e0
    prev=[0x1725], succ=[0x17ed, 0x17f1]
    =================================
    0x17e1: v17e1(0x2c6) = CONST 
    0x17e4: v17e4 = GAS 
    0x17e5: v17e5 = SUB v17e4, v17e1(0x2c6)
    0x17e6: v17e6 = DELEGATECALL v17e5, v1765(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3), v17ce, v17d1, v17ce, v17ca(0x20)
    0x17e7: v17e7 = ISZERO v17e6
    0x17e8: v17e8 = ISZERO v17e7
    0x17e9: v17e9(0x17f1) = CONST 
    0x17ec: JUMPI v17e9(0x17f1), v17e8

    Begin block 0x17ed
    prev=[0x17e0], succ=[]
    =================================
    0x17ed: v17ed(0x0) = CONST 
    0x17f0: REVERT v17ed(0x0), v17ed(0x0)

    Begin block 0x17f1
    prev=[0x17e0], succ=[0x17fd]
    =================================
    0x17f5: v17f5(0x40) = CONST 
    0x17f7: v17f7 = MLOAD v17f5(0x40)
    0x17f9: v17f9 = MLOAD v17f7
    0x17fc: v17fc = ISZERO v17f9
    0x9d44: v9d44(0x17fd) = CONST 
    0x9d64: JUMP v9d44(0x17fd)

    Begin block 0x17fd
    prev=[0x171f, 0x17f1], succ=[0x1803, 0x180b]
    =================================
    0x17fd_0x0: v17fd_0 = PHI v1603, v171e, v17fc
    0x17fe: v17fe = ISZERO v17fd_0
    0x17ff: v17ff(0x180b) = CONST 
    0x1802: JUMPI v17ff(0x180b), v17fe

    Begin block 0x1803
    prev=[0x17fd], succ=[0x176e8]
    =================================
    0x1803: v1803(0x0) = CONST 
    0x1807: v1807(0x176e8) = CONST 
    0x180a: JUMP v1807(0x176e8)

    Begin block 0x176e8
    prev=[0x1803], succ=[]
    =================================
    0x176ee: RETURNPRIVATE v152aarg3, v1803(0x0)

    Begin block 0x180b
    prev=[0x17fd], succ=[0x17758]
    =================================
    0x180d: v180d(0x0) = CONST 
    0x1811: v1811(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1826: v1826 = AND v1811(0xffffffffffffffffffffffffffffffffffffffff), v152aarg2
    0x1827: v1827(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x183c: v183c = AND v1827(0xffffffffffffffffffffffffffffffffffffffff), v1826
    0x183e: MSTORE v180d(0x0), v183c
    0x183f: v183f(0x20) = CONST 
    0x1841: v1841(0x20) = ADD v183f(0x20), v180d(0x0)
    0x1844: MSTORE v1841(0x20), v180d(0x0)
    0x1845: v1845(0x20) = CONST 
    0x1847: v1847(0x40) = ADD v1845(0x20), v1841(0x20)
    0x1848: v1848(0x0) = CONST 
    0x184a: v184a = SHA3 v1848(0x0), v1847(0x40)
    0x184b: v184b(0x0) = CONST 
    0x184f: v184f = SLOAD v184a
    0x1850: v1850 = SUB v184f, v152aarg0
    0x1856: SSTORE v184a, v1850
    0x1859: v1859(0x1) = CONST 
    0x185b: v185b(0x0) = CONST 
    0x185e: v185e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1873: v1873 = AND v185e(0xffffffffffffffffffffffffffffffffffffffff), v152aarg2
    0x1874: v1874(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1889: v1889 = AND v1874(0xffffffffffffffffffffffffffffffffffffffff), v1873
    0x188b: MSTORE v185b(0x0), v1889
    0x188c: v188c(0x20) = CONST 
    0x188e: v188e(0x20) = ADD v188c(0x20), v185b(0x0)
    0x1891: MSTORE v188e(0x20), v1859(0x1)
    0x1892: v1892(0x20) = CONST 
    0x1894: v1894(0x40) = ADD v1892(0x20), v188e(0x20)
    0x1895: v1895(0x0) = CONST 
    0x1897: v1897 = SHA3 v1895(0x0), v1894(0x40)
    0x1898: v1898(0x0) = CONST 
    0x189a: v189a = CALLER 
    0x189b: v189b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18b0: v18b0 = AND v189b(0xffffffffffffffffffffffffffffffffffffffff), v189a
    0x18b1: v18b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18c6: v18c6 = AND v18b1(0xffffffffffffffffffffffffffffffffffffffff), v18b0
    0x18c8: MSTORE v1898(0x0), v18c6
    0x18c9: v18c9(0x20) = CONST 
    0x18cb: v18cb(0x20) = ADD v18c9(0x20), v1898(0x0)
    0x18ce: MSTORE v18cb(0x20), v1897
    0x18cf: v18cf(0x20) = CONST 
    0x18d1: v18d1(0x40) = ADD v18cf(0x20), v18cb(0x20)
    0x18d2: v18d2(0x0) = CONST 
    0x18d4: v18d4 = SHA3 v18d2(0x0), v18d1(0x40)
    0x18d5: v18d5(0x0) = CONST 
    0x18d9: v18d9 = SLOAD v18d4
    0x18da: v18da = SUB v18d9, v152aarg0
    0x18e0: SSTORE v18d4, v18da
    0x18e3: v18e3(0x0) = CONST 
    0x18e7: v18e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18fc: v18fc = AND v18e7(0xffffffffffffffffffffffffffffffffffffffff), v152aarg1
    0x18fd: v18fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1912: v1912 = AND v18fd(0xffffffffffffffffffffffffffffffffffffffff), v18fc
    0x1914: MSTORE v18e3(0x0), v1912
    0x1915: v1915(0x20) = CONST 
    0x1917: v1917(0x20) = ADD v1915(0x20), v18e3(0x0)
    0x191a: MSTORE v1917(0x20), v18e3(0x0)
    0x191b: v191b(0x20) = CONST 
    0x191d: v191d(0x40) = ADD v191b(0x20), v1917(0x20)
    0x191e: v191e(0x0) = CONST 
    0x1920: v1920 = SHA3 v191e(0x0), v191d(0x40)
    0x1921: v1921(0x0) = CONST 
    0x1925: v1925 = SLOAD v1920
    0x1926: v1926 = ADD v1925, v152aarg0
    0x192c: SSTORE v1920, v1926
    0x192f: v192f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1944: v1944 = AND v192f(0xffffffffffffffffffffffffffffffffffffffff), v152aarg1
    0x1946: v1946(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x195b: v195b = AND v1946(0xffffffffffffffffffffffffffffffffffffffff), v152aarg2
    0x195c: v195c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x197e: v197e(0x40) = CONST 
    0x1980: v1980 = MLOAD v197e(0x40)
    0x1984: MSTORE v1980, v152aarg0
    0x1985: v1985(0x20) = CONST 
    0x1987: v1987 = ADD v1985(0x20), v1980
    0x198b: v198b(0x40) = CONST 
    0x198d: v198d = MLOAD v198b(0x40)
    0x1990: v1990 = SUB v1987, v198d
    0x1992: LOG3 v198d, v1990, v195c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v195b, v1944
    0x1993: v1993(0x1) = CONST 
    0xa744: va744(0x17758) = CONST 
    0xa764: JUMP va744(0x17758)

    Begin block 0x17758
    prev=[0x180b], succ=[]
    =================================
    0x1775e: RETURNPRIVATE v152aarg3, v1993(0x1)

}

function 0x199e(v199earg0, v199earg1, v199earg2) private {
    Begin block 0x199e
    prev=[], succ=[0x1a57, 0x1a5b]
    =================================
    0x199f: v199f(0x0) = CONST 
    0x19a2: v19a2(0x0) = CONST 
    0x19a4: v19a4 = CALLER 
    0x19a5: v19a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19ba: v19ba = AND v19a5(0xffffffffffffffffffffffffffffffffffffffff), v19a4
    0x19bb: v19bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19d0: v19d0 = AND v19bb(0xffffffffffffffffffffffffffffffffffffffff), v19ba
    0x19d2: MSTORE v19a2(0x0), v19d0
    0x19d3: v19d3(0x20) = CONST 
    0x19d5: v19d5(0x20) = ADD v19d3(0x20), v19a2(0x0)
    0x19d8: MSTORE v19d5(0x20), v199f(0x0)
    0x19d9: v19d9(0x20) = CONST 
    0x19db: v19db(0x40) = ADD v19d9(0x20), v19d5(0x20)
    0x19dc: v19dc(0x0) = CONST 
    0x19de: v19de = SHA3 v19dc(0x0), v19db(0x40)
    0x19df: v19df = SLOAD v19de
    0x19e0: v19e0(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3) = CONST 
    0x19f5: v19f5(0xe31c71c4) = CONST 
    0x19fd: v19fd(0x0) = CONST 
    0x19ff: v19ff(0x40) = CONST 
    0x1a01: v1a01 = MLOAD v19ff(0x40)
    0x1a02: v1a02(0x20) = CONST 
    0x1a04: v1a04 = ADD v1a02(0x20), v1a01
    0x1a05: MSTORE v1a04, v19fd(0x0)
    0x1a06: v1a06(0x40) = CONST 
    0x1a08: v1a08 = MLOAD v1a06(0x40)
    0x1a0a: v1a0a(0xffffffff) = CONST 
    0x1a0f: v1a0f(0xe31c71c4) = AND v1a0a(0xffffffff), v19f5(0xe31c71c4)
    0x1a10: v1a10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1a2e: v1a2e(0xe31c71c400000000000000000000000000000000000000000000000000000000) = MUL v1a10(0x100000000000000000000000000000000000000000000000000000000), v1a0f(0xe31c71c4)
    0x1a30: MSTORE v1a08, v1a2e(0xe31c71c400000000000000000000000000000000000000000000000000000000)
    0x1a31: v1a31(0x4) = CONST 
    0x1a33: v1a33 = ADD v1a31(0x4), v1a08
    0x1a37: MSTORE v1a33, v19df
    0x1a38: v1a38(0x20) = CONST 
    0x1a3a: v1a3a = ADD v1a38(0x20), v1a33
    0x1a3d: MSTORE v1a3a, v199earg0
    0x1a3e: v1a3e(0x20) = CONST 
    0x1a40: v1a40 = ADD v1a3e(0x20), v1a3a
    0x1a45: v1a45(0x20) = CONST 
    0x1a47: v1a47(0x40) = CONST 
    0x1a49: v1a49 = MLOAD v1a47(0x40)
    0x1a4c: v1a4c = SUB v1a40, v1a49
    0x1a50: v1a50 = EXTCODESIZE v19e0(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3)
    0x1a51: v1a51 = ISZERO v1a50
    0x1a52: v1a52 = ISZERO v1a51
    0x1a53: v1a53(0x1a5b) = CONST 
    0x1a56: JUMPI v1a53(0x1a5b), v1a52

    Begin block 0x1a57
    prev=[0x199e], succ=[]
    =================================
    0x1a57: v1a57(0x0) = CONST 
    0x1a5a: REVERT v1a57(0x0), v1a57(0x0)

    Begin block 0x1a5b
    prev=[0x199e], succ=[0x1a68, 0x1a6c]
    =================================
    0x1a5c: v1a5c(0x2c6) = CONST 
    0x1a5f: v1a5f = GAS 
    0x1a60: v1a60 = SUB v1a5f, v1a5c(0x2c6)
    0x1a61: v1a61 = DELEGATECALL v1a60, v19e0(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3), v1a49, v1a4c, v1a49, v1a45(0x20)
    0x1a62: v1a62 = ISZERO v1a61
    0x1a63: v1a63 = ISZERO v1a62
    0x1a64: v1a64(0x1a6c) = CONST 
    0x1a67: JUMPI v1a64(0x1a6c), v1a63

    Begin block 0x1a68
    prev=[0x1a5b], succ=[]
    =================================
    0x1a68: v1a68(0x0) = CONST 
    0x1a6b: REVERT v1a68(0x0), v1a68(0x0)

    Begin block 0x1a6c
    prev=[0x1a5b], succ=[0x1a7d, 0x1b55]
    =================================
    0x1a70: v1a70(0x40) = CONST 
    0x1a72: v1a72 = MLOAD v1a70(0x40)
    0x1a74: v1a74 = MLOAD v1a72
    0x1a77: v1a77 = ISZERO v1a74
    0x1a79: v1a79(0x1b55) = CONST 
    0x1a7c: JUMPI v1a79(0x1b55), v1a77

    Begin block 0x1a7d
    prev=[0x1a6c], succ=[0x1b34, 0x1b38]
    =================================
    0x1a7e: v1a7e(0x0) = CONST 
    0x1a82: v1a82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a97: v1a97 = AND v1a82(0xffffffffffffffffffffffffffffffffffffffff), v199earg1
    0x1a98: v1a98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aad: v1aad = AND v1a98(0xffffffffffffffffffffffffffffffffffffffff), v1a97
    0x1aaf: MSTORE v1a7e(0x0), v1aad
    0x1ab0: v1ab0(0x20) = CONST 
    0x1ab2: v1ab2(0x20) = ADD v1ab0(0x20), v1a7e(0x0)
    0x1ab5: MSTORE v1ab2(0x20), v1a7e(0x0)
    0x1ab6: v1ab6(0x20) = CONST 
    0x1ab8: v1ab8(0x40) = ADD v1ab6(0x20), v1ab2(0x20)
    0x1ab9: v1ab9(0x0) = CONST 
    0x1abb: v1abb = SHA3 v1ab9(0x0), v1ab8(0x40)
    0x1abc: v1abc = SLOAD v1abb
    0x1abd: v1abd(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3) = CONST 
    0x1ad2: v1ad2(0x4e30a66c) = CONST 
    0x1ada: v1ada(0x0) = CONST 
    0x1adc: v1adc(0x40) = CONST 
    0x1ade: v1ade = MLOAD v1adc(0x40)
    0x1adf: v1adf(0x20) = CONST 
    0x1ae1: v1ae1 = ADD v1adf(0x20), v1ade
    0x1ae2: MSTORE v1ae1, v1ada(0x0)
    0x1ae3: v1ae3(0x40) = CONST 
    0x1ae5: v1ae5 = MLOAD v1ae3(0x40)
    0x1ae7: v1ae7(0xffffffff) = CONST 
    0x1aec: v1aec(0x4e30a66c) = AND v1ae7(0xffffffff), v1ad2(0x4e30a66c)
    0x1aed: v1aed(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1b0b: v1b0b(0x4e30a66c00000000000000000000000000000000000000000000000000000000) = MUL v1aed(0x100000000000000000000000000000000000000000000000000000000), v1aec(0x4e30a66c)
    0x1b0d: MSTORE v1ae5, v1b0b(0x4e30a66c00000000000000000000000000000000000000000000000000000000)
    0x1b0e: v1b0e(0x4) = CONST 
    0x1b10: v1b10 = ADD v1b0e(0x4), v1ae5
    0x1b14: MSTORE v1b10, v1abc
    0x1b15: v1b15(0x20) = CONST 
    0x1b17: v1b17 = ADD v1b15(0x20), v1b10
    0x1b1a: MSTORE v1b17, v199earg0
    0x1b1b: v1b1b(0x20) = CONST 
    0x1b1d: v1b1d = ADD v1b1b(0x20), v1b17
    0x1b22: v1b22(0x20) = CONST 
    0x1b24: v1b24(0x40) = CONST 
    0x1b26: v1b26 = MLOAD v1b24(0x40)
    0x1b29: v1b29 = SUB v1b1d, v1b26
    0x1b2d: v1b2d = EXTCODESIZE v1abd(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3)
    0x1b2e: v1b2e = ISZERO v1b2d
    0x1b2f: v1b2f = ISZERO v1b2e
    0x1b30: v1b30(0x1b38) = CONST 
    0x1b33: JUMPI v1b30(0x1b38), v1b2f

    Begin block 0x1b34
    prev=[0x1a7d], succ=[]
    =================================
    0x1b34: v1b34(0x0) = CONST 
    0x1b37: REVERT v1b34(0x0), v1b34(0x0)

    Begin block 0x1b38
    prev=[0x1a7d], succ=[0x1b45, 0x1b49]
    =================================
    0x1b39: v1b39(0x2c6) = CONST 
    0x1b3c: v1b3c = GAS 
    0x1b3d: v1b3d = SUB v1b3c, v1b39(0x2c6)
    0x1b3e: v1b3e = DELEGATECALL v1b3d, v1abd(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3), v1b26, v1b29, v1b26, v1b22(0x20)
    0x1b3f: v1b3f = ISZERO v1b3e
    0x1b40: v1b40 = ISZERO v1b3f
    0x1b41: v1b41(0x1b49) = CONST 
    0x1b44: JUMPI v1b41(0x1b49), v1b40

    Begin block 0x1b45
    prev=[0x1b38], succ=[]
    =================================
    0x1b45: v1b45(0x0) = CONST 
    0x1b48: REVERT v1b45(0x0), v1b45(0x0)

    Begin block 0x1b49
    prev=[0x1b38], succ=[0x1b55]
    =================================
    0x1b4d: v1b4d(0x40) = CONST 
    0x1b4f: v1b4f = MLOAD v1b4d(0x40)
    0x1b51: v1b51 = MLOAD v1b4f
    0x1b54: v1b54 = ISZERO v1b51
    0xb144: vb144(0x1b55) = CONST 
    0xb164: JUMP vb144(0x1b55)

    Begin block 0x1b55
    prev=[0x1a6c, 0x1b49], succ=[0x1b5b, 0x1b63]
    =================================
    0x1b55_0x0: v1b55_0 = PHI v1a77, v1b54
    0x1b56: v1b56 = ISZERO v1b55_0
    0x1b57: v1b57(0x1b63) = CONST 
    0x1b5a: JUMPI v1b57(0x1b63), v1b56

    Begin block 0x1b5b
    prev=[0x1b55], succ=[0x1770e]
    =================================
    0x1b5b: v1b5b(0x0) = CONST 
    0x1b5f: v1b5f(0x1770e) = CONST 
    0x1b62: JUMP v1b5f(0x1770e)

    Begin block 0x1770e
    prev=[0x1b5b], succ=[]
    =================================
    0x17713: RETURNPRIVATE v199earg2, v1b5b(0x0)

    Begin block 0x1b63
    prev=[0x1b55], succ=[0x17733]
    =================================
    0x1b65: v1b65(0x0) = CONST 
    0x1b68: v1b68 = CALLER 
    0x1b69: v1b69(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b7e: v1b7e = AND v1b69(0xffffffffffffffffffffffffffffffffffffffff), v1b68
    0x1b7f: v1b7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b94: v1b94 = AND v1b7f(0xffffffffffffffffffffffffffffffffffffffff), v1b7e
    0x1b96: MSTORE v1b65(0x0), v1b94
    0x1b97: v1b97(0x20) = CONST 
    0x1b99: v1b99(0x20) = ADD v1b97(0x20), v1b65(0x0)
    0x1b9c: MSTORE v1b99(0x20), v1b65(0x0)
    0x1b9d: v1b9d(0x20) = CONST 
    0x1b9f: v1b9f(0x40) = ADD v1b9d(0x20), v1b99(0x20)
    0x1ba0: v1ba0(0x0) = CONST 
    0x1ba2: v1ba2 = SHA3 v1ba0(0x0), v1b9f(0x40)
    0x1ba3: v1ba3(0x0) = CONST 
    0x1ba7: v1ba7 = SLOAD v1ba2
    0x1ba8: v1ba8 = SUB v1ba7, v199earg0
    0x1bae: SSTORE v1ba2, v1ba8
    0x1bb1: v1bb1(0x0) = CONST 
    0x1bb5: v1bb5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bca: v1bca = AND v1bb5(0xffffffffffffffffffffffffffffffffffffffff), v199earg1
    0x1bcb: v1bcb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1be0: v1be0 = AND v1bcb(0xffffffffffffffffffffffffffffffffffffffff), v1bca
    0x1be2: MSTORE v1bb1(0x0), v1be0
    0x1be3: v1be3(0x20) = CONST 
    0x1be5: v1be5(0x20) = ADD v1be3(0x20), v1bb1(0x0)
    0x1be8: MSTORE v1be5(0x20), v1bb1(0x0)
    0x1be9: v1be9(0x20) = CONST 
    0x1beb: v1beb(0x40) = ADD v1be9(0x20), v1be5(0x20)
    0x1bec: v1bec(0x0) = CONST 
    0x1bee: v1bee = SHA3 v1bec(0x0), v1beb(0x40)
    0x1bef: v1bef(0x0) = CONST 
    0x1bf3: v1bf3 = SLOAD v1bee
    0x1bf4: v1bf4 = ADD v1bf3, v199earg0
    0x1bfa: SSTORE v1bee, v1bf4
    0x1bfd: v1bfd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c12: v1c12 = AND v1bfd(0xffffffffffffffffffffffffffffffffffffffff), v199earg1
    0x1c13: v1c13 = CALLER 
    0x1c14: v1c14(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c29: v1c29 = AND v1c14(0xffffffffffffffffffffffffffffffffffffffff), v1c13
    0x1c2a: v1c2a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1c4c: v1c4c(0x40) = CONST 
    0x1c4e: v1c4e = MLOAD v1c4c(0x40)
    0x1c52: MSTORE v1c4e, v199earg0
    0x1c53: v1c53(0x20) = CONST 
    0x1c55: v1c55 = ADD v1c53(0x20), v1c4e
    0x1c59: v1c59(0x40) = CONST 
    0x1c5b: v1c5b = MLOAD v1c59(0x40)
    0x1c5e: v1c5e = SUB v1c55, v1c5b
    0x1c60: LOG3 v1c5b, v1c5e, v1c2a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1c29, v1c12
    0x1c61: v1c61(0x1) = CONST 
    0xbb44: vbb44(0x17733) = CONST 
    0xbb64: JUMP vbb44(0x17733)

    Begin block 0x17733
    prev=[0x1b63], succ=[]
    =================================
    0x17738: RETURNPRIVATE v199earg2, v1c61(0x1)

}

function approve(address,uint256)() public {
    Begin block 0x1d9
    prev=[], succ=[0x1e0, 0x1e4]
    =================================
    0x1da: v1da = CALLVALUE 
    0x1db: v1db = ISZERO v1da
    0x1dc: v1dc(0x1e4) = CONST 
    0x1df: JUMPI v1dc(0x1e4), v1db

    Begin block 0x1e0
    prev=[0x1d9], succ=[]
    =================================
    0x1e0: v1e0(0x0) = CONST 
    0x1e3: REVERT v1e0(0x0), v1e0(0x0)

    Begin block 0x1e4
    prev=[0x1d9], succ=[0x70a]
    =================================
    0x1e5: v1e5(0x219) = CONST 
    0x1e8: v1e8(0x4) = CONST 
    0x1ec: v1ec = CALLDATALOAD v1e8(0x4)
    0x1ed: v1ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x202: v202 = AND v1ed(0xffffffffffffffffffffffffffffffffffffffff), v1ec
    0x204: v204(0x20) = CONST 
    0x206: v206(0x24) = ADD v204(0x20), v1e8(0x4)
    0x20b: v20b = CALLDATALOAD v206(0x24)
    0x20d: v20d(0x20) = CONST 
    0x20f: v20f(0x44) = ADD v20d(0x20), v206(0x24)
    0x215: v215(0x70a) = CONST 
    0x218: JUMP v215(0x70a)

    Begin block 0x70a
    prev=[0x1e4], succ=[0x219]
    =================================
    0x70b: v70b(0x0) = CONST 
    0x70e: v70e(0x1) = CONST 
    0x710: v710(0x0) = CONST 
    0x712: v712 = CALLER 
    0x713: v713(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x728: v728 = AND v713(0xffffffffffffffffffffffffffffffffffffffff), v712
    0x729: v729(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x73e: v73e = AND v729(0xffffffffffffffffffffffffffffffffffffffff), v728
    0x740: MSTORE v710(0x0), v73e
    0x741: v741(0x20) = CONST 
    0x743: v743(0x20) = ADD v741(0x20), v710(0x0)
    0x746: MSTORE v743(0x20), v70e(0x1)
    0x747: v747(0x20) = CONST 
    0x749: v749(0x40) = ADD v747(0x20), v743(0x20)
    0x74a: v74a(0x0) = CONST 
    0x74c: v74c = SHA3 v74a(0x0), v749(0x40)
    0x74d: v74d(0x0) = CONST 
    0x750: v750(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x765: v765 = AND v750(0xffffffffffffffffffffffffffffffffffffffff), v202
    0x766: v766(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x77b: v77b = AND v766(0xffffffffffffffffffffffffffffffffffffffff), v765
    0x77d: MSTORE v74d(0x0), v77b
    0x77e: v77e(0x20) = CONST 
    0x780: v780(0x20) = ADD v77e(0x20), v74d(0x0)
    0x783: MSTORE v780(0x20), v74c
    0x784: v784(0x20) = CONST 
    0x786: v786(0x40) = ADD v784(0x20), v780(0x20)
    0x787: v787(0x0) = CONST 
    0x789: v789 = SHA3 v787(0x0), v786(0x40)
    0x78c: SSTORE v789, v20b
    0x78f: v78f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7a4: v7a4 = AND v78f(0xffffffffffffffffffffffffffffffffffffffff), v202
    0x7a5: v7a5 = CALLER 
    0x7a6: v7a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7bb: v7bb = AND v7a6(0xffffffffffffffffffffffffffffffffffffffff), v7a5
    0x7bc: v7bc(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x7de: v7de(0x40) = CONST 
    0x7e0: v7e0 = MLOAD v7de(0x40)
    0x7e4: MSTORE v7e0, v20b
    0x7e5: v7e5(0x20) = CONST 
    0x7e7: v7e7 = ADD v7e5(0x20), v7e0
    0x7eb: v7eb(0x40) = CONST 
    0x7ed: v7ed = MLOAD v7eb(0x40)
    0x7f0: v7f0 = SUB v7e7, v7ed
    0x7f2: LOG3 v7ed, v7f0, v7bc(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v7bb, v7a4
    0x7f3: v7f3(0x1) = CONST 
    0x7fb: JUMP v1e5(0x219)

    Begin block 0x219
    prev=[0x70a], succ=[]
    =================================
    0x21a: v21a(0x40) = CONST 
    0x21c: v21c = MLOAD v21a(0x40)
    0x21f: v21f = ISZERO v7f3(0x1)
    0x220: v220 = ISZERO v21f
    0x221: v221 = ISZERO v220
    0x222: v222 = ISZERO v221
    0x224: MSTORE v21c, v222
    0x225: v225(0x20) = CONST 
    0x227: v227 = ADD v225(0x20), v21c
    0x22b: v22b(0x40) = CONST 
    0x22d: v22d = MLOAD v22b(0x40)
    0x230: v230 = SUB v227, v22d
    0x232: RETURN v22d, v230

}

function allowTransfers(address[])() public {
    Begin block 0x233
    prev=[], succ=[0x23a, 0x23e]
    =================================
    0x234: v234 = CALLVALUE 
    0x235: v235 = ISZERO v234
    0x236: v236(0x23e) = CONST 
    0x239: JUMPI v236(0x23e), v235

    Begin block 0x23a
    prev=[0x233], succ=[]
    =================================
    0x23a: v23a(0x0) = CONST 
    0x23d: REVERT v23a(0x0), v23a(0x0)

    Begin block 0x23e
    prev=[0x233], succ=[0x28b]
    =================================
    0x23f: v23f(0x28b) = CONST 
    0x242: v242(0x4) = CONST 
    0x246: v246 = CALLDATALOAD v242(0x4)
    0x248: v248(0x20) = CONST 
    0x24a: v24a(0x24) = ADD v248(0x20), v242(0x4)
    0x24d: v24d = ADD v242(0x4), v246
    0x24f: v24f = CALLDATALOAD v24d
    0x251: v251(0x20) = CONST 
    0x253: v253 = ADD v251(0x20), v24d
    0x257: v257(0x20) = CONST 
    0x259: v259 = MUL v257(0x20), v24f
    0x25a: v25a(0x20) = CONST 
    0x25c: v25c = ADD v25a(0x20), v259
    0x25d: v25d(0x40) = CONST 
    0x25f: v25f = MLOAD v25d(0x40)
    0x262: v262 = ADD v25f, v25c
    0x263: v263(0x40) = CONST 
    0x265: MSTORE v263(0x40), v262
    0x26d: MSTORE v25f, v24f
    0x26e: v26e(0x20) = CONST 
    0x270: v270 = ADD v26e(0x20), v25f
    0x273: v273(0x20) = CONST 
    0x275: v275 = MUL v273(0x20), v24f
    0x279: CALLDATACOPY v270, v253, v275
    0x27b: v27b = ADD v270, v275
    0x287: v287(0x7fc) = CONST 
    0x28a: CALLPRIVATE v287(0x7fc), v25f, v23f(0x28b)

    Begin block 0x28b
    prev=[0x23e], succ=[]
    =================================
    0x28c: STOP 

}

function totalSupply()() public {
    Begin block 0x28d
    prev=[], succ=[0x294, 0x298]
    =================================
    0x28e: v28e = CALLVALUE 
    0x28f: v28f = ISZERO v28e
    0x290: v290(0x298) = CONST 
    0x293: JUMPI v290(0x298), v28f

    Begin block 0x294
    prev=[0x28d], succ=[]
    =================================
    0x294: v294(0x0) = CONST 
    0x297: REVERT v294(0x0), v294(0x0)

    Begin block 0x298
    prev=[0x28d], succ=[0x8e8]
    =================================
    0x299: v299(0x2a0) = CONST 
    0x29c: v29c(0x8e8) = CONST 
    0x29f: JUMP v29c(0x8e8)

    Begin block 0x8e8
    prev=[0x298], succ=[0x2a0]
    =================================
    0x8e9: v8e9(0x0) = CONST 
    0x8eb: v8eb(0x2) = CONST 
    0x8ed: v8ed = SLOAD v8eb(0x2)
    0x8f1: JUMP v299(0x2a0)

    Begin block 0x2a0
    prev=[0x8e8], succ=[]
    =================================
    0x2a1: v2a1(0x40) = CONST 
    0x2a3: v2a3 = MLOAD v2a1(0x40)
    0x2a7: MSTORE v2a3, v8ed
    0x2a8: v2a8(0x20) = CONST 
    0x2aa: v2aa = ADD v2a8(0x20), v2a3
    0x2ae: v2ae(0x40) = CONST 
    0x2b0: v2b0 = MLOAD v2ae(0x40)
    0x2b3: v2b3 = SUB v2aa, v2b0
    0x2b5: RETURN v2b0, v2b3

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2b6
    prev=[], succ=[0x2bd, 0x2c1]
    =================================
    0x2b7: v2b7 = CALLVALUE 
    0x2b8: v2b8 = ISZERO v2b7
    0x2b9: v2b9(0x2c1) = CONST 
    0x2bc: JUMPI v2b9(0x2c1), v2b8

    Begin block 0x2bd
    prev=[0x2b6], succ=[]
    =================================
    0x2bd: v2bd(0x0) = CONST 
    0x2c0: REVERT v2bd(0x0), v2bd(0x0)

    Begin block 0x2c1
    prev=[0x2b6], succ=[0x315]
    =================================
    0x2c2: v2c2(0x315) = CONST 
    0x2c5: v2c5(0x4) = CONST 
    0x2c9: v2c9 = CALLDATALOAD v2c5(0x4)
    0x2ca: v2ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2df: v2df = AND v2ca(0xffffffffffffffffffffffffffffffffffffffff), v2c9
    0x2e1: v2e1(0x20) = CONST 
    0x2e3: v2e3(0x24) = ADD v2e1(0x20), v2c5(0x4)
    0x2e8: v2e8 = CALLDATALOAD v2e3(0x24)
    0x2e9: v2e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2fe: v2fe = AND v2e9(0xffffffffffffffffffffffffffffffffffffffff), v2e8
    0x300: v300(0x20) = CONST 
    0x302: v302(0x44) = ADD v300(0x20), v2e3(0x24)
    0x307: v307 = CALLDATALOAD v302(0x44)
    0x309: v309(0x20) = CONST 
    0x30b: v30b(0x64) = ADD v309(0x20), v302(0x44)
    0x311: v311(0x8f2) = CONST 
    0x314: v314_0 = CALLPRIVATE v311(0x8f2), v307, v2fe, v2df, v2c2(0x315)

    Begin block 0x315
    prev=[0x2c1], succ=[]
    =================================
    0x316: v316(0x40) = CONST 
    0x318: v318 = MLOAD v316(0x40)
    0x31b: v31b = ISZERO v314_0
    0x31c: v31c = ISZERO v31b
    0x31d: v31d = ISZERO v31c
    0x31e: v31e = ISZERO v31d
    0x320: MSTORE v318, v31e
    0x321: v321(0x20) = CONST 
    0x323: v323 = ADD v321(0x20), v318
    0x327: v327(0x40) = CONST 
    0x329: v329 = MLOAD v327(0x40)
    0x32c: v32c = SUB v323, v329
    0x32e: RETURN v329, v32c

}

function decimals()() public {
    Begin block 0x32f
    prev=[], succ=[0x336, 0x33a]
    =================================
    0x330: v330 = CALLVALUE 
    0x331: v331 = ISZERO v330
    0x332: v332(0x33a) = CONST 
    0x335: JUMPI v332(0x33a), v331

    Begin block 0x336
    prev=[0x32f], succ=[]
    =================================
    0x336: v336(0x0) = CONST 
    0x339: REVERT v336(0x0), v336(0x0)

    Begin block 0x33a
    prev=[0x32f], succ=[0x9b4]
    =================================
    0x33b: v33b(0x342) = CONST 
    0x33e: v33e(0x9b4) = CONST 
    0x341: JUMP v33e(0x9b4)

    Begin block 0x9b4
    prev=[0x33a], succ=[0x342]
    =================================
    0x9b5: v9b5(0x0) = CONST 
    0x9b8: JUMP v33b(0x342)

    Begin block 0x342
    prev=[0x9b4], succ=[]
    =================================
    0x343: v343(0x40) = CONST 
    0x345: v345 = MLOAD v343(0x40)
    0x348: v348(0xff) = CONST 
    0x34a: v34a = AND v348(0xff), v9b5(0x0)
    0x34b: v34b(0xff) = CONST 
    0x34d: v34d = AND v34b(0xff), v34a
    0x34f: MSTORE v345, v34d
    0x350: v350(0x20) = CONST 
    0x352: v352 = ADD v350(0x20), v345
    0x356: v356(0x40) = CONST 
    0x358: v358 = MLOAD v356(0x40)
    0x35b: v35b = SUB v352, v358
    0x35d: RETURN v358, v35b

}

function issue(address[],uint256)() public {
    Begin block 0x35e
    prev=[], succ=[0x365, 0x369]
    =================================
    0x35f: v35f = CALLVALUE 
    0x360: v360 = ISZERO v35f
    0x361: v361(0x369) = CONST 
    0x364: JUMPI v361(0x369), v360

    Begin block 0x365
    prev=[0x35e], succ=[]
    =================================
    0x365: v365(0x0) = CONST 
    0x368: REVERT v365(0x0), v365(0x0)

    Begin block 0x369
    prev=[0x35e], succ=[0x9b9]
    =================================
    0x36a: v36a(0x3bf) = CONST 
    0x36d: v36d(0x4) = CONST 
    0x371: v371 = CALLDATALOAD v36d(0x4)
    0x373: v373(0x20) = CONST 
    0x375: v375(0x24) = ADD v373(0x20), v36d(0x4)
    0x378: v378 = ADD v36d(0x4), v371
    0x37a: v37a = CALLDATALOAD v378
    0x37c: v37c(0x20) = CONST 
    0x37e: v37e = ADD v37c(0x20), v378
    0x382: v382(0x20) = CONST 
    0x384: v384 = MUL v382(0x20), v37a
    0x385: v385(0x20) = CONST 
    0x387: v387 = ADD v385(0x20), v384
    0x388: v388(0x40) = CONST 
    0x38a: v38a = MLOAD v388(0x40)
    0x38d: v38d = ADD v38a, v387
    0x38e: v38e(0x40) = CONST 
    0x390: MSTORE v38e(0x40), v38d
    0x398: MSTORE v38a, v37a
    0x399: v399(0x20) = CONST 
    0x39b: v39b = ADD v399(0x20), v38a
    0x39e: v39e(0x20) = CONST 
    0x3a0: v3a0 = MUL v39e(0x20), v37a
    0x3a4: CALLDATACOPY v39b, v37e, v3a0
    0x3a6: v3a6 = ADD v39b, v3a0
    0x3b1: v3b1 = CALLDATALOAD v375(0x24)
    0x3b3: v3b3(0x20) = CONST 
    0x3b5: v3b5(0x44) = ADD v3b3(0x20), v375(0x24)
    0x3bb: v3bb(0x9b9) = CONST 
    0x3be: JUMP v3bb(0x9b9)

    Begin block 0x9b9
    prev=[0x369], succ=[0xa14, 0xa18]
    =================================
    0x9ba: v9ba(0x0) = CONST 
    0x9bd: v9bd(0x3) = CONST 
    0x9bf: v9bf(0x0) = CONST 
    0x9c2: v9c2 = SLOAD v9bd(0x3)
    0x9c4: v9c4(0x100) = CONST 
    0x9c7: v9c7(0x1) = EXP v9c4(0x100), v9bf(0x0)
    0x9c9: v9c9 = DIV v9c2, v9c7(0x1)
    0x9ca: v9ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9df: v9df = AND v9ca(0xffffffffffffffffffffffffffffffffffffffff), v9c9
    0x9e0: v9e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9f5: v9f5 = AND v9e0(0xffffffffffffffffffffffffffffffffffffffff), v9df
    0x9f6: v9f6 = CALLER 
    0x9f7: v9f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa0c: va0c = AND v9f7(0xffffffffffffffffffffffffffffffffffffffff), v9f6
    0xa0d: va0d = EQ va0c, v9f5
    0xa0e: va0e = ISZERO va0d
    0xa0f: va0f = ISZERO va0e
    0xa10: va10(0xa18) = CONST 
    0xa13: JUMPI va10(0xa18), va0f

    Begin block 0xa14
    prev=[0x9b9], succ=[]
    =================================
    0xa14: va14(0x0) = CONST 
    0xa17: REVERT va14(0x0), va14(0x0)

    Begin block 0xa18
    prev=[0x9b9], succ=[0xa1d]
    =================================
    0xa19: va19(0x0) = CONST 
    0x7544: v7544(0xa1d) = CONST 
    0x7564: JUMP v7544(0xa1d)

    Begin block 0xa1d
    prev=[0xa18, 0xb0c], succ=[0xa27, 0xc19]
    =================================
    0xa1d_0x1: va1d_1 = PHI va19(0x0), vc11
    0xa1f: va1f = MLOAD v38a
    0xa21: va21 = LT va1d_1, va1f
    0xa22: va22 = ISZERO va21
    0xa23: va23(0xc19) = CONST 
    0xa26: JUMPI va23(0xc19), va22

    Begin block 0xa27
    prev=[0xa1d], succ=[0xa33, 0xa34]
    =================================
    0xa27_0x1: va27_1 = PHI va19(0x0), vc11
    0xa2a: va2a = MLOAD v38a
    0xa2c: va2c = LT va27_1, va2a
    0xa2d: va2d = ISZERO va2c
    0xa2e: va2e = ISZERO va2d
    0xa2f: va2f(0xa34) = CONST 
    0xa32: JUMPI va2f(0xa34), va2e

    Begin block 0xa33
    prev=[0xa27], succ=[]
    =================================
    0xa33: THROW 

    Begin block 0xa34
    prev=[0xa27], succ=[0xaf7, 0xafb]
    =================================
    0xa34_0x0: va34_0 = PHI va19(0x0), vc11
    0xa36: va36(0x20) = CONST 
    0xa38: va38 = ADD va36(0x20), v38a
    0xa3a: va3a(0x20) = CONST 
    0xa3c: va3c = MUL va3a(0x20), va34_0
    0xa3d: va3d = ADD va3c, va38
    0xa3e: va3e = MLOAD va3d
    0xa41: va41(0x0) = CONST 
    0xa45: va45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa5a: va5a = AND va45(0xffffffffffffffffffffffffffffffffffffffff), va3e
    0xa5b: va5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa70: va70 = AND va5b(0xffffffffffffffffffffffffffffffffffffffff), va5a
    0xa72: MSTORE va41(0x0), va70
    0xa73: va73(0x20) = CONST 
    0xa75: va75(0x20) = ADD va73(0x20), va41(0x0)
    0xa78: MSTORE va75(0x20), va41(0x0)
    0xa79: va79(0x20) = CONST 
    0xa7b: va7b(0x40) = ADD va79(0x20), va75(0x20)
    0xa7c: va7c(0x0) = CONST 
    0xa7e: va7e = SHA3 va7c(0x0), va7b(0x40)
    0xa7f: va7f = SLOAD va7e
    0xa80: va80(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3) = CONST 
    0xa95: va95(0x771602f7) = CONST 
    0xa9d: va9d(0x0) = CONST 
    0xa9f: va9f(0x40) = CONST 
    0xaa1: vaa1 = MLOAD va9f(0x40)
    0xaa2: vaa2(0x20) = CONST 
    0xaa4: vaa4 = ADD vaa2(0x20), vaa1
    0xaa5: MSTORE vaa4, va9d(0x0)
    0xaa6: vaa6(0x40) = CONST 
    0xaa8: vaa8 = MLOAD vaa6(0x40)
    0xaaa: vaaa(0xffffffff) = CONST 
    0xaaf: vaaf(0x771602f7) = AND vaaa(0xffffffff), va95(0x771602f7)
    0xab0: vab0(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xace: vace(0x771602f700000000000000000000000000000000000000000000000000000000) = MUL vab0(0x100000000000000000000000000000000000000000000000000000000), vaaf(0x771602f7)
    0xad0: MSTORE vaa8, vace(0x771602f700000000000000000000000000000000000000000000000000000000)
    0xad1: vad1(0x4) = CONST 
    0xad3: vad3 = ADD vad1(0x4), vaa8
    0xad7: MSTORE vad3, va7f
    0xad8: vad8(0x20) = CONST 
    0xada: vada = ADD vad8(0x20), vad3
    0xadd: MSTORE vada, v3b1
    0xade: vade(0x20) = CONST 
    0xae0: vae0 = ADD vade(0x20), vada
    0xae5: vae5(0x20) = CONST 
    0xae7: vae7(0x40) = CONST 
    0xae9: vae9 = MLOAD vae7(0x40)
    0xaec: vaec = SUB vae0, vae9
    0xaf0: vaf0 = EXTCODESIZE va80(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3)
    0xaf1: vaf1 = ISZERO vaf0
    0xaf2: vaf2 = ISZERO vaf1
    0xaf3: vaf3(0xafb) = CONST 
    0xaf6: JUMPI vaf3(0xafb), vaf2

    Begin block 0xaf7
    prev=[0xa34], succ=[]
    =================================
    0xaf7: vaf7(0x0) = CONST 
    0xafa: REVERT vaf7(0x0), vaf7(0x0)

    Begin block 0xafb
    prev=[0xa34], succ=[0xb08, 0xb0c]
    =================================
    0xafc: vafc(0x2c6) = CONST 
    0xaff: vaff = GAS 
    0xb00: vb00 = SUB vaff, vafc(0x2c6)
    0xb01: vb01 = DELEGATECALL vb00, va80(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3), vae9, vaec, vae9, vae5(0x20)
    0xb02: vb02 = ISZERO vb01
    0xb03: vb03 = ISZERO vb02
    0xb04: vb04(0xb0c) = CONST 
    0xb07: JUMPI vb04(0xb0c), vb03

    Begin block 0xb08
    prev=[0xafb], succ=[]
    =================================
    0xb08: vb08(0x0) = CONST 
    0xb0b: REVERT vb08(0x0), vb08(0x0)

    Begin block 0xb0c
    prev=[0xafb], succ=[0xa1d]
    =================================
    0xb0c_0x4: vb0c_4 = PHI va19(0x0), vc11
    0xb10: vb10(0x40) = CONST 
    0xb12: vb12 = MLOAD vb10(0x40)
    0xb14: vb14 = MLOAD vb12
    0xb17: vb17(0x0) = CONST 
    0xb1b: vb1b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb30: vb30 = AND vb1b(0xffffffffffffffffffffffffffffffffffffffff), va3e
    0xb31: vb31(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb46: vb46 = AND vb31(0xffffffffffffffffffffffffffffffffffffffff), vb30
    0xb48: MSTORE vb17(0x0), vb46
    0xb49: vb49(0x20) = CONST 
    0xb4b: vb4b(0x20) = ADD vb49(0x20), vb17(0x0)
    0xb4e: MSTORE vb4b(0x20), vb17(0x0)
    0xb4f: vb4f(0x20) = CONST 
    0xb51: vb51(0x40) = ADD vb4f(0x20), vb4b(0x20)
    0xb52: vb52(0x0) = CONST 
    0xb54: vb54 = SHA3 vb52(0x0), vb51(0x40)
    0xb57: SSTORE vb54, vb14
    0xb5a: vb5a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb6f: vb6f = AND vb5a(0xffffffffffffffffffffffffffffffffffffffff), va3e
    0xb70: vb70(0x9cb9c14f7bc76e3a89b796b091850526236115352a198b1e472f00e91376bbcb) = CONST 
    0xb92: vb92(0x40) = CONST 
    0xb94: vb94 = MLOAD vb92(0x40)
    0xb98: MSTORE vb94, v3b1
    0xb99: vb99(0x20) = CONST 
    0xb9b: vb9b = ADD vb99(0x20), vb94
    0xb9f: vb9f(0x40) = CONST 
    0xba1: vba1 = MLOAD vb9f(0x40)
    0xba4: vba4 = SUB vb9b, vba1
    0xba6: LOG2 vba1, vba4, vb70(0x9cb9c14f7bc76e3a89b796b091850526236115352a198b1e472f00e91376bbcb), vb6f
    0xba8: vba8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbbd: vbbd = AND vba8(0xffffffffffffffffffffffffffffffffffffffff), va3e
    0xbbe: vbbe(0x0) = CONST 
    0xbc0: vbc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd5: vbd5(0x0) = AND vbc0(0xffffffffffffffffffffffffffffffffffffffff), vbbe(0x0)
    0xbd6: vbd6(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xbf8: vbf8(0x40) = CONST 
    0xbfa: vbfa = MLOAD vbf8(0x40)
    0xbfe: MSTORE vbfa, v3b1
    0xbff: vbff(0x20) = CONST 
    0xc01: vc01 = ADD vbff(0x20), vbfa
    0xc05: vc05(0x40) = CONST 
    0xc07: vc07 = MLOAD vc05(0x40)
    0xc0a: vc0a = SUB vc01, vc07
    0xc0c: LOG3 vc07, vc0a, vbd6(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vbd5(0x0), vbbd
    0xc0f: vc0f(0x1) = CONST 
    0xc11: vc11 = ADD vc0f(0x1), vb0c_4
    0xc15: vc15(0xa1d) = CONST 
    0xc18: JUMP vc15(0xa1d)

    Begin block 0xc19
    prev=[0xa1d], succ=[0xcb2, 0xcb6]
    =================================
    0xc1a: vc1a(0x2) = CONST 
    0xc1c: vc1c = SLOAD vc1a(0x2)
    0xc1d: vc1d(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3) = CONST 
    0xc32: vc32(0x771602f7) = CONST 
    0xc3a: vc3a(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3) = CONST 
    0xc4f: vc4f(0xc8a4ac9c) = CONST 
    0xc57: vc57 = MLOAD v38a
    0xc58: vc58(0x0) = CONST 
    0xc5a: vc5a(0x40) = CONST 
    0xc5c: vc5c = MLOAD vc5a(0x40)
    0xc5d: vc5d(0x20) = CONST 
    0xc5f: vc5f = ADD vc5d(0x20), vc5c
    0xc60: MSTORE vc5f, vc58(0x0)
    0xc61: vc61(0x40) = CONST 
    0xc63: vc63 = MLOAD vc61(0x40)
    0xc65: vc65(0xffffffff) = CONST 
    0xc6a: vc6a(0xc8a4ac9c) = AND vc65(0xffffffff), vc4f(0xc8a4ac9c)
    0xc6b: vc6b(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xc89: vc89(0xc8a4ac9c00000000000000000000000000000000000000000000000000000000) = MUL vc6b(0x100000000000000000000000000000000000000000000000000000000), vc6a(0xc8a4ac9c)
    0xc8b: MSTORE vc63, vc89(0xc8a4ac9c00000000000000000000000000000000000000000000000000000000)
    0xc8c: vc8c(0x4) = CONST 
    0xc8e: vc8e = ADD vc8c(0x4), vc63
    0xc92: MSTORE vc8e, v3b1
    0xc93: vc93(0x20) = CONST 
    0xc95: vc95 = ADD vc93(0x20), vc8e
    0xc98: MSTORE vc95, vc57
    0xc99: vc99(0x20) = CONST 
    0xc9b: vc9b = ADD vc99(0x20), vc95
    0xca0: vca0(0x20) = CONST 
    0xca2: vca2(0x40) = CONST 
    0xca4: vca4 = MLOAD vca2(0x40)
    0xca7: vca7 = SUB vc9b, vca4
    0xcab: vcab = EXTCODESIZE vc3a(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3)
    0xcac: vcac = ISZERO vcab
    0xcad: vcad = ISZERO vcac
    0xcae: vcae(0xcb6) = CONST 
    0xcb1: JUMPI vcae(0xcb6), vcad

    Begin block 0xcb2
    prev=[0xc19], succ=[]
    =================================
    0xcb2: vcb2(0x0) = CONST 
    0xcb5: REVERT vcb2(0x0), vcb2(0x0)

    Begin block 0xcb6
    prev=[0xc19], succ=[0xcc3, 0xcc7]
    =================================
    0xcb7: vcb7(0x2c6) = CONST 
    0xcba: vcba = GAS 
    0xcbb: vcbb = SUB vcba, vcb7(0x2c6)
    0xcbc: vcbc = DELEGATECALL vcbb, vc3a(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3), vca4, vca7, vca4, vca0(0x20)
    0xcbd: vcbd = ISZERO vcbc
    0xcbe: vcbe = ISZERO vcbd
    0xcbf: vcbf(0xcc7) = CONST 
    0xcc2: JUMPI vcbf(0xcc7), vcbe

    Begin block 0xcc3
    prev=[0xcb6], succ=[]
    =================================
    0xcc3: vcc3(0x0) = CONST 
    0xcc6: REVERT vcc3(0x0), vcc3(0x0)

    Begin block 0xcc7
    prev=[0xcb6], succ=[0xd2c, 0xd30]
    =================================
    0xccb: vccb(0x40) = CONST 
    0xccd: vccd = MLOAD vccb(0x40)
    0xccf: vccf = MLOAD vccd
    0xcd2: vcd2(0x0) = CONST 
    0xcd4: vcd4(0x40) = CONST 
    0xcd6: vcd6 = MLOAD vcd4(0x40)
    0xcd7: vcd7(0x20) = CONST 
    0xcd9: vcd9 = ADD vcd7(0x20), vcd6
    0xcda: MSTORE vcd9, vcd2(0x0)
    0xcdb: vcdb(0x40) = CONST 
    0xcdd: vcdd = MLOAD vcdb(0x40)
    0xcdf: vcdf(0xffffffff) = CONST 
    0xce4: vce4 = AND vcdf(0xffffffff), vc32(0x771602f7)
    0xce5: vce5(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xd03: vd03 = MUL vce5(0x100000000000000000000000000000000000000000000000000000000), vce4
    0xd05: MSTORE vcdd, vd03
    0xd06: vd06(0x4) = CONST 
    0xd08: vd08 = ADD vd06(0x4), vcdd
    0xd0c: MSTORE vd08, vc1c
    0xd0d: vd0d(0x20) = CONST 
    0xd0f: vd0f = ADD vd0d(0x20), vd08
    0xd12: MSTORE vd0f, vccf
    0xd13: vd13(0x20) = CONST 
    0xd15: vd15 = ADD vd13(0x20), vd0f
    0xd1a: vd1a(0x20) = CONST 
    0xd1c: vd1c(0x40) = CONST 
    0xd1e: vd1e = MLOAD vd1c(0x40)
    0xd21: vd21 = SUB vd15, vd1e
    0xd25: vd25 = EXTCODESIZE vc1d(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3)
    0xd26: vd26 = ISZERO vd25
    0xd27: vd27 = ISZERO vd26
    0xd28: vd28(0xd30) = CONST 
    0xd2b: JUMPI vd28(0xd30), vd27

    Begin block 0xd2c
    prev=[0xcc7], succ=[]
    =================================
    0xd2c: vd2c(0x0) = CONST 
    0xd2f: REVERT vd2c(0x0), vd2c(0x0)

    Begin block 0xd30
    prev=[0xcc7], succ=[0xd3d, 0xd41]
    =================================
    0xd31: vd31(0x2c6) = CONST 
    0xd34: vd34 = GAS 
    0xd35: vd35 = SUB vd34, vd31(0x2c6)
    0xd36: vd36 = DELEGATECALL vd35, vc1d(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3), vd1e, vd21, vd1e, vd1a(0x20)
    0xd37: vd37 = ISZERO vd36
    0xd38: vd38 = ISZERO vd37
    0xd39: vd39(0xd41) = CONST 
    0xd3c: JUMPI vd39(0xd41), vd38

    Begin block 0xd3d
    prev=[0xd30], succ=[]
    =================================
    0xd3d: vd3d(0x0) = CONST 
    0xd40: REVERT vd3d(0x0), vd3d(0x0)

    Begin block 0xd41
    prev=[0xd30], succ=[0x3bf]
    =================================
    0xd45: vd45(0x40) = CONST 
    0xd47: vd47 = MLOAD vd45(0x40)
    0xd49: vd49 = MLOAD vd47
    0xd4c: vd4c(0x2) = CONST 
    0xd50: SSTORE vd4c(0x2), vd49
    0xd56: JUMP v36a(0x3bf)

    Begin block 0x3bf
    prev=[0xd41], succ=[]
    =================================
    0x3c0: STOP 

}

function burn(uint256)() public {
    Begin block 0x3c1
    prev=[], succ=[0x3c8, 0x3cc]
    =================================
    0x3c2: v3c2 = CALLVALUE 
    0x3c3: v3c3 = ISZERO v3c2
    0x3c4: v3c4(0x3cc) = CONST 
    0x3c7: JUMPI v3c4(0x3cc), v3c3

    Begin block 0x3c8
    prev=[0x3c1], succ=[]
    =================================
    0x3c8: v3c8(0x0) = CONST 
    0x3cb: REVERT v3c8(0x0), v3c8(0x0)

    Begin block 0x3cc
    prev=[0x3c1], succ=[0xd57]
    =================================
    0x3cd: v3cd(0x3e2) = CONST 
    0x3d0: v3d0(0x4) = CONST 
    0x3d4: v3d4 = CALLDATALOAD v3d0(0x4)
    0x3d6: v3d6(0x20) = CONST 
    0x3d8: v3d8(0x24) = ADD v3d6(0x20), v3d0(0x4)
    0x3de: v3de(0xd57) = CONST 
    0x3e1: JUMP v3de(0xd57)

    Begin block 0xd57
    prev=[0x3cc], succ=[0xda2, 0xda6]
    =================================
    0xd58: vd58(0x0) = CONST 
    0xd5b: vd5b(0x0) = CONST 
    0xd5d: vd5d = CALLER 
    0xd5e: vd5e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd73: vd73 = AND vd5e(0xffffffffffffffffffffffffffffffffffffffff), vd5d
    0xd74: vd74(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd89: vd89 = AND vd74(0xffffffffffffffffffffffffffffffffffffffff), vd73
    0xd8b: MSTORE vd5b(0x0), vd89
    0xd8c: vd8c(0x20) = CONST 
    0xd8e: vd8e(0x20) = ADD vd8c(0x20), vd5b(0x0)
    0xd91: MSTORE vd8e(0x20), vd58(0x0)
    0xd92: vd92(0x20) = CONST 
    0xd94: vd94(0x40) = ADD vd92(0x20), vd8e(0x20)
    0xd95: vd95(0x0) = CONST 
    0xd97: vd97 = SHA3 vd95(0x0), vd94(0x40)
    0xd98: vd98 = SLOAD vd97
    0xd9a: vd9a = GT v3d4, vd98
    0xd9b: vd9b = ISZERO vd9a
    0xd9c: vd9c = ISZERO vd9b
    0xd9d: vd9d = ISZERO vd9c
    0xd9e: vd9e(0xda6) = CONST 
    0xda1: JUMPI vd9e(0xda6), vd9d

    Begin block 0xda2
    prev=[0xd57], succ=[]
    =================================
    0xda2: vda2(0x0) = CONST 
    0xda5: REVERT vda2(0x0), vda2(0x0)

    Begin block 0xda6
    prev=[0xd57], succ=[0xe60, 0xe64]
    =================================
    0xda7: vda7 = CALLER 
    0xdaa: vdaa(0x0) = CONST 
    0xdae: vdae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc3: vdc3 = AND vdae(0xffffffffffffffffffffffffffffffffffffffff), vda7
    0xdc4: vdc4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd9: vdd9 = AND vdc4(0xffffffffffffffffffffffffffffffffffffffff), vdc3
    0xddb: MSTORE vdaa(0x0), vdd9
    0xddc: vddc(0x20) = CONST 
    0xdde: vdde(0x20) = ADD vddc(0x20), vdaa(0x0)
    0xde1: MSTORE vdde(0x20), vdaa(0x0)
    0xde2: vde2(0x20) = CONST 
    0xde4: vde4(0x40) = ADD vde2(0x20), vdde(0x20)
    0xde5: vde5(0x0) = CONST 
    0xde7: vde7 = SHA3 vde5(0x0), vde4(0x40)
    0xde8: vde8 = SLOAD vde7
    0xde9: vde9(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3) = CONST 
    0xdfe: vdfe(0xb67d77c5) = CONST 
    0xe06: ve06(0x0) = CONST 
    0xe08: ve08(0x40) = CONST 
    0xe0a: ve0a = MLOAD ve08(0x40)
    0xe0b: ve0b(0x20) = CONST 
    0xe0d: ve0d = ADD ve0b(0x20), ve0a
    0xe0e: MSTORE ve0d, ve06(0x0)
    0xe0f: ve0f(0x40) = CONST 
    0xe11: ve11 = MLOAD ve0f(0x40)
    0xe13: ve13(0xffffffff) = CONST 
    0xe18: ve18(0xb67d77c5) = AND ve13(0xffffffff), vdfe(0xb67d77c5)
    0xe19: ve19(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xe37: ve37(0xb67d77c500000000000000000000000000000000000000000000000000000000) = MUL ve19(0x100000000000000000000000000000000000000000000000000000000), ve18(0xb67d77c5)
    0xe39: MSTORE ve11, ve37(0xb67d77c500000000000000000000000000000000000000000000000000000000)
    0xe3a: ve3a(0x4) = CONST 
    0xe3c: ve3c = ADD ve3a(0x4), ve11
    0xe40: MSTORE ve3c, vde8
    0xe41: ve41(0x20) = CONST 
    0xe43: ve43 = ADD ve41(0x20), ve3c
    0xe46: MSTORE ve43, v3d4
    0xe47: ve47(0x20) = CONST 
    0xe49: ve49 = ADD ve47(0x20), ve43
    0xe4e: ve4e(0x20) = CONST 
    0xe50: ve50(0x40) = CONST 
    0xe52: ve52 = MLOAD ve50(0x40)
    0xe55: ve55 = SUB ve49, ve52
    0xe59: ve59 = EXTCODESIZE vde9(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3)
    0xe5a: ve5a = ISZERO ve59
    0xe5b: ve5b = ISZERO ve5a
    0xe5c: ve5c(0xe64) = CONST 
    0xe5f: JUMPI ve5c(0xe64), ve5b

    Begin block 0xe60
    prev=[0xda6], succ=[]
    =================================
    0xe60: ve60(0x0) = CONST 
    0xe63: REVERT ve60(0x0), ve60(0x0)

    Begin block 0xe64
    prev=[0xda6], succ=[0xe71, 0xe75]
    =================================
    0xe65: ve65(0x2c6) = CONST 
    0xe68: ve68 = GAS 
    0xe69: ve69 = SUB ve68, ve65(0x2c6)
    0xe6a: ve6a = DELEGATECALL ve69, vde9(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3), ve52, ve55, ve52, ve4e(0x20)
    0xe6b: ve6b = ISZERO ve6a
    0xe6c: ve6c = ISZERO ve6b
    0xe6d: ve6d(0xe75) = CONST 
    0xe70: JUMPI ve6d(0xe75), ve6c

    Begin block 0xe71
    prev=[0xe64], succ=[]
    =================================
    0xe71: ve71(0x0) = CONST 
    0xe74: REVERT ve71(0x0), ve71(0x0)

    Begin block 0xe75
    prev=[0xe64], succ=[0xf3c, 0xf40]
    =================================
    0xe79: ve79(0x40) = CONST 
    0xe7b: ve7b = MLOAD ve79(0x40)
    0xe7d: ve7d = MLOAD ve7b
    0xe80: ve80(0x0) = CONST 
    0xe84: ve84(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe99: ve99 = AND ve84(0xffffffffffffffffffffffffffffffffffffffff), vda7
    0xe9a: ve9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeaf: veaf = AND ve9a(0xffffffffffffffffffffffffffffffffffffffff), ve99
    0xeb1: MSTORE ve80(0x0), veaf
    0xeb2: veb2(0x20) = CONST 
    0xeb4: veb4(0x20) = ADD veb2(0x20), ve80(0x0)
    0xeb7: MSTORE veb4(0x20), ve80(0x0)
    0xeb8: veb8(0x20) = CONST 
    0xeba: veba(0x40) = ADD veb8(0x20), veb4(0x20)
    0xebb: vebb(0x0) = CONST 
    0xebd: vebd = SHA3 vebb(0x0), veba(0x40)
    0xec0: SSTORE vebd, ve7d
    0xec2: vec2(0x2) = CONST 
    0xec4: vec4 = SLOAD vec2(0x2)
    0xec5: vec5(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3) = CONST 
    0xeda: veda(0xb67d77c5) = CONST 
    0xee2: vee2(0x0) = CONST 
    0xee4: vee4(0x40) = CONST 
    0xee6: vee6 = MLOAD vee4(0x40)
    0xee7: vee7(0x20) = CONST 
    0xee9: vee9 = ADD vee7(0x20), vee6
    0xeea: MSTORE vee9, vee2(0x0)
    0xeeb: veeb(0x40) = CONST 
    0xeed: veed = MLOAD veeb(0x40)
    0xeef: veef(0xffffffff) = CONST 
    0xef4: vef4(0xb67d77c5) = AND veef(0xffffffff), veda(0xb67d77c5)
    0xef5: vef5(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xf13: vf13(0xb67d77c500000000000000000000000000000000000000000000000000000000) = MUL vef5(0x100000000000000000000000000000000000000000000000000000000), vef4(0xb67d77c5)
    0xf15: MSTORE veed, vf13(0xb67d77c500000000000000000000000000000000000000000000000000000000)
    0xf16: vf16(0x4) = CONST 
    0xf18: vf18 = ADD vf16(0x4), veed
    0xf1c: MSTORE vf18, vec4
    0xf1d: vf1d(0x20) = CONST 
    0xf1f: vf1f = ADD vf1d(0x20), vf18
    0xf22: MSTORE vf1f, v3d4
    0xf23: vf23(0x20) = CONST 
    0xf25: vf25 = ADD vf23(0x20), vf1f
    0xf2a: vf2a(0x20) = CONST 
    0xf2c: vf2c(0x40) = CONST 
    0xf2e: vf2e = MLOAD vf2c(0x40)
    0xf31: vf31 = SUB vf25, vf2e
    0xf35: vf35 = EXTCODESIZE vec5(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3)
    0xf36: vf36 = ISZERO vf35
    0xf37: vf37 = ISZERO vf36
    0xf38: vf38(0xf40) = CONST 
    0xf3b: JUMPI vf38(0xf40), vf37

    Begin block 0xf3c
    prev=[0xe75], succ=[]
    =================================
    0xf3c: vf3c(0x0) = CONST 
    0xf3f: REVERT vf3c(0x0), vf3c(0x0)

    Begin block 0xf40
    prev=[0xe75], succ=[0xf4d, 0xf51]
    =================================
    0xf41: vf41(0x2c6) = CONST 
    0xf44: vf44 = GAS 
    0xf45: vf45 = SUB vf44, vf41(0x2c6)
    0xf46: vf46 = DELEGATECALL vf45, vec5(0xa6a67e10d132ce7511f842d10c4022bb6276a2c3), vf2e, vf31, vf2e, vf2a(0x20)
    0xf47: vf47 = ISZERO vf46
    0xf48: vf48 = ISZERO vf47
    0xf49: vf49(0xf51) = CONST 
    0xf4c: JUMPI vf49(0xf51), vf48

    Begin block 0xf4d
    prev=[0xf40], succ=[]
    =================================
    0xf4d: vf4d(0x0) = CONST 
    0xf50: REVERT vf4d(0x0), vf4d(0x0)

    Begin block 0xf51
    prev=[0xf40], succ=[0x3e2]
    =================================
    0xf55: vf55(0x40) = CONST 
    0xf57: vf57 = MLOAD vf55(0x40)
    0xf59: vf59 = MLOAD vf57
    0xf5c: vf5c(0x2) = CONST 
    0xf60: SSTORE vf5c(0x2), vf59
    0xf63: vf63(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf78: vf78 = AND vf63(0xffffffffffffffffffffffffffffffffffffffff), vda7
    0xf79: vf79(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xf9b: vf9b(0x40) = CONST 
    0xf9d: vf9d = MLOAD vf9b(0x40)
    0xfa1: MSTORE vf9d, v3d4
    0xfa2: vfa2(0x20) = CONST 
    0xfa4: vfa4 = ADD vfa2(0x20), vf9d
    0xfa8: vfa8(0x40) = CONST 
    0xfaa: vfaa = MLOAD vfa8(0x40)
    0xfad: vfad = SUB vfa4, vfaa
    0xfaf: LOG2 vfaa, vfad, vf79(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), vf78
    0xfb0: vfb0(0x0) = CONST 
    0xfb2: vfb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc7: vfc7(0x0) = AND vfb2(0xffffffffffffffffffffffffffffffffffffffff), vfb0(0x0)
    0xfc9: vfc9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfde: vfde = AND vfc9(0xffffffffffffffffffffffffffffffffffffffff), vda7
    0xfdf: vfdf(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1001: v1001(0x40) = CONST 
    0x1003: v1003 = MLOAD v1001(0x40)
    0x1007: MSTORE v1003, v3d4
    0x1008: v1008(0x20) = CONST 
    0x100a: v100a = ADD v1008(0x20), v1003
    0x100e: v100e(0x40) = CONST 
    0x1010: v1010 = MLOAD v100e(0x40)
    0x1013: v1013 = SUB v100a, v1010
    0x1015: LOG3 v1010, v1013, vfdf(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vfde, vfc7(0x0)
    0x1018: JUMP v3cd(0x3e2)

    Begin block 0x3e2
    prev=[0xf51], succ=[]
    =================================
    0x3e3: STOP 

}

function balanceOf(address)() public {
    Begin block 0x3e4
    prev=[], succ=[0x3eb, 0x3ef]
    =================================
    0x3e5: v3e5 = CALLVALUE 
    0x3e6: v3e6 = ISZERO v3e5
    0x3e7: v3e7(0x3ef) = CONST 
    0x3ea: JUMPI v3e7(0x3ef), v3e6

    Begin block 0x3eb
    prev=[0x3e4], succ=[]
    =================================
    0x3eb: v3eb(0x0) = CONST 
    0x3ee: REVERT v3eb(0x0), v3eb(0x0)

    Begin block 0x3ef
    prev=[0x3e4], succ=[0x1019]
    =================================
    0x3f0: v3f0(0x41b) = CONST 
    0x3f3: v3f3(0x4) = CONST 
    0x3f7: v3f7 = CALLDATALOAD v3f3(0x4)
    0x3f8: v3f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x40d: v40d = AND v3f8(0xffffffffffffffffffffffffffffffffffffffff), v3f7
    0x40f: v40f(0x20) = CONST 
    0x411: v411(0x24) = ADD v40f(0x20), v3f3(0x4)
    0x417: v417(0x1019) = CONST 
    0x41a: JUMP v417(0x1019)

    Begin block 0x1019
    prev=[0x3ef], succ=[0x41b]
    =================================
    0x101a: v101a(0x0) = CONST 
    0x101d: v101d(0x0) = CONST 
    0x1020: v1020(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1035: v1035 = AND v1020(0xffffffffffffffffffffffffffffffffffffffff), v40d
    0x1036: v1036(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x104b: v104b = AND v1036(0xffffffffffffffffffffffffffffffffffffffff), v1035
    0x104d: MSTORE v101d(0x0), v104b
    0x104e: v104e(0x20) = CONST 
    0x1050: v1050(0x20) = ADD v104e(0x20), v101d(0x0)
    0x1053: MSTORE v1050(0x20), v101a(0x0)
    0x1054: v1054(0x20) = CONST 
    0x1056: v1056(0x40) = ADD v1054(0x20), v1050(0x20)
    0x1057: v1057(0x0) = CONST 
    0x1059: v1059 = SHA3 v1057(0x0), v1056(0x40)
    0x105a: v105a = SLOAD v1059
    0x1060: JUMP v3f0(0x41b)

    Begin block 0x41b
    prev=[0x1019], succ=[]
    =================================
    0x41c: v41c(0x40) = CONST 
    0x41e: v41e = MLOAD v41c(0x40)
    0x422: MSTORE v41e, v105a
    0x423: v423(0x20) = CONST 
    0x425: v425 = ADD v423(0x20), v41e
    0x429: v429(0x40) = CONST 
    0x42b: v42b = MLOAD v429(0x40)
    0x42e: v42e = SUB v425, v42b
    0x430: RETURN v42b, v42e

}

function symbol()() public {
    Begin block 0x431
    prev=[], succ=[0x438, 0x43c]
    =================================
    0x432: v432 = CALLVALUE 
    0x433: v433 = ISZERO v432
    0x434: v434(0x43c) = CONST 
    0x437: JUMPI v434(0x43c), v433

    Begin block 0x438
    prev=[0x431], succ=[]
    =================================
    0x438: v438(0x0) = CONST 
    0x43b: REVERT v438(0x0), v438(0x0)

    Begin block 0x43c
    prev=[0x431], succ=[0x1061]
    =================================
    0x43d: v43d(0x444) = CONST 
    0x440: v440(0x1061) = CONST 
    0x443: JUMP v440(0x1061)

    Begin block 0x1061
    prev=[0x43c], succ=[0x444]
    =================================
    0x1062: v1062(0x40) = CONST 
    0x1065: v1065 = MLOAD v1062(0x40)
    0x1068: v1068 = ADD v1065, v1062(0x40)
    0x1069: v1069(0x40) = CONST 
    0x106b: MSTORE v1069(0x40), v1068
    0x106d: v106d(0x3) = CONST 
    0x1070: MSTORE v1065, v106d(0x3)
    0x1071: v1071(0x20) = CONST 
    0x1073: v1073 = ADD v1071(0x20), v1065
    0x1074: v1074(0x5446540000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1096: MSTORE v1073, v1074(0x5446540000000000000000000000000000000000000000000000000000000000)
    0x1099: JUMP v43d(0x444)

    Begin block 0x444
    prev=[0x1061], succ=[0x469]
    =================================
    0x445: v445(0x40) = CONST 
    0x447: v447 = MLOAD v445(0x40)
    0x44a: v44a(0x20) = CONST 
    0x44c: v44c = ADD v44a(0x20), v447
    0x44f: v44f = SUB v44c, v447
    0x451: MSTORE v447, v44f
    0x455: v455 = MLOAD v1065
    0x457: MSTORE v44c, v455
    0x458: v458(0x20) = CONST 
    0x45a: v45a = ADD v458(0x20), v44c
    0x45e: v45e = MLOAD v1065
    0x460: v460(0x20) = CONST 
    0x462: v462 = ADD v460(0x20), v1065
    0x467: v467(0x0) = CONST 
    0x4d44: v4d44(0x469) = CONST 
    0x4d64: JUMP v4d44(0x469)

    Begin block 0x469
    prev=[0x444, 0x472], succ=[0x472, 0x484]
    =================================
    0x469_0x0: v469_0 = PHI v467(0x0), v47d
    0x46c: v46c = LT v469_0, v45e
    0x46d: v46d = ISZERO v46c
    0x46e: v46e(0x484) = CONST 
    0x471: JUMPI v46e(0x484), v46d

    Begin block 0x472
    prev=[0x469], succ=[0x469]
    =================================
    0x472_0x0: v472_0 = PHI v467(0x0), v47d
    0x474: v474 = ADD v462, v472_0
    0x475: v475 = MLOAD v474
    0x478: v478 = ADD v45a, v472_0
    0x479: MSTORE v478, v475
    0x47a: v47a(0x20) = CONST 
    0x47d: v47d = ADD v472_0, v47a(0x20)
    0x480: v480(0x469) = CONST 
    0x483: JUMP v480(0x469)

    Begin block 0x484
    prev=[0x469], succ=[0x498, 0x4b1]
    =================================
    0x48d: v48d = ADD v45e, v45a
    0x48f: v48f(0x1f) = CONST 
    0x491: v491 = AND v48f(0x1f), v45e
    0x493: v493 = ISZERO v491
    0x494: v494(0x4b1) = CONST 
    0x497: JUMPI v494(0x4b1), v493

    Begin block 0x498
    prev=[0x484], succ=[0x4b1]
    =================================
    0x49a: v49a = SUB v48d, v491
    0x49c: v49c = MLOAD v49a
    0x49d: v49d(0x1) = CONST 
    0x4a0: v4a0(0x20) = CONST 
    0x4a2: v4a2 = SUB v4a0(0x20), v491
    0x4a3: v4a3(0x100) = CONST 
    0x4a6: v4a6 = EXP v4a3(0x100), v4a2
    0x4a7: v4a7 = SUB v4a6, v49d(0x1)
    0x4a8: v4a8 = NOT v4a7
    0x4a9: v4a9 = AND v4a8, v49c
    0x4ab: MSTORE v49a, v4a9
    0x4ac: v4ac(0x20) = CONST 
    0x4ae: v4ae = ADD v4ac(0x20), v49a
    0x5744: v5744(0x4b1) = CONST 
    0x5764: JUMP v5744(0x4b1)

    Begin block 0x4b1
    prev=[0x484, 0x498], succ=[]
    =================================
    0x4b1_0x1: v4b1_1 = PHI v48d, v4ae
    0x4b7: v4b7(0x40) = CONST 
    0x4b9: v4b9 = MLOAD v4b7(0x40)
    0x4bc: v4bc = SUB v4b1_1, v4b9
    0x4be: RETURN v4b9, v4bc

}

function whitelist(address)() public {
    Begin block 0x4bf
    prev=[], succ=[0x4c6, 0x4ca]
    =================================
    0x4c0: v4c0 = CALLVALUE 
    0x4c1: v4c1 = ISZERO v4c0
    0x4c2: v4c2(0x4ca) = CONST 
    0x4c5: JUMPI v4c2(0x4ca), v4c1

    Begin block 0x4c6
    prev=[0x4bf], succ=[]
    =================================
    0x4c6: v4c6(0x0) = CONST 
    0x4c9: REVERT v4c6(0x0), v4c6(0x0)

    Begin block 0x4ca
    prev=[0x4bf], succ=[0x109a]
    =================================
    0x4cb: v4cb(0x4f6) = CONST 
    0x4ce: v4ce(0x4) = CONST 
    0x4d2: v4d2 = CALLDATALOAD v4ce(0x4)
    0x4d3: v4d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4e8: v4e8 = AND v4d3(0xffffffffffffffffffffffffffffffffffffffff), v4d2
    0x4ea: v4ea(0x20) = CONST 
    0x4ec: v4ec(0x24) = ADD v4ea(0x20), v4ce(0x4)
    0x4f2: v4f2(0x109a) = CONST 
    0x4f5: JUMP v4f2(0x109a)

    Begin block 0x109a
    prev=[0x4ca], succ=[0x4f6]
    =================================
    0x109b: v109b(0x4) = CONST 
    0x109d: v109d(0x20) = CONST 
    0x109f: MSTORE v109d(0x20), v109b(0x4)
    0x10a1: v10a1(0x0) = CONST 
    0x10a3: MSTORE v10a1(0x0), v4e8
    0x10a4: v10a4(0x40) = CONST 
    0x10a6: v10a6(0x0) = CONST 
    0x10a8: v10a8 = SHA3 v10a6(0x0), v10a4(0x40)
    0x10a9: v10a9(0x0) = CONST 
    0x10ad: v10ad = SLOAD v10a8
    0x10af: v10af(0x100) = CONST 
    0x10b2: v10b2(0x1) = EXP v10af(0x100), v10a9(0x0)
    0x10b4: v10b4 = DIV v10ad, v10b2(0x1)
    0x10b5: v10b5(0xff) = CONST 
    0x10b7: v10b7 = AND v10b5(0xff), v10b4
    0x10b9: JUMP v4cb(0x4f6)

    Begin block 0x4f6
    prev=[0x109a], succ=[]
    =================================
    0x4f7: v4f7(0x40) = CONST 
    0x4f9: v4f9 = MLOAD v4f7(0x40)
    0x4fc: v4fc = ISZERO v10b7
    0x4fd: v4fd = ISZERO v4fc
    0x4fe: v4fe = ISZERO v4fd
    0x4ff: v4ff = ISZERO v4fe
    0x501: MSTORE v4f9, v4ff
    0x502: v502(0x20) = CONST 
    0x504: v504 = ADD v502(0x20), v4f9
    0x508: v508(0x40) = CONST 
    0x50a: v50a = MLOAD v508(0x40)
    0x50d: v50d = SUB v504, v50a
    0x50f: RETURN v50a, v50d

}

function transfer(address,uint256)() public {
    Begin block 0x510
    prev=[], succ=[0x517, 0x51b]
    =================================
    0x511: v511 = CALLVALUE 
    0x512: v512 = ISZERO v511
    0x513: v513(0x51b) = CONST 
    0x516: JUMPI v513(0x51b), v512

    Begin block 0x517
    prev=[0x510], succ=[]
    =================================
    0x517: v517(0x0) = CONST 
    0x51a: REVERT v517(0x0), v517(0x0)

    Begin block 0x51b
    prev=[0x510], succ=[0x550]
    =================================
    0x51c: v51c(0x550) = CONST 
    0x51f: v51f(0x4) = CONST 
    0x523: v523 = CALLDATALOAD v51f(0x4)
    0x524: v524(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x539: v539 = AND v524(0xffffffffffffffffffffffffffffffffffffffff), v523
    0x53b: v53b(0x20) = CONST 
    0x53d: v53d(0x24) = ADD v53b(0x20), v51f(0x4)
    0x542: v542 = CALLDATALOAD v53d(0x24)
    0x544: v544(0x20) = CONST 
    0x546: v546(0x44) = ADD v544(0x20), v53d(0x24)
    0x54c: v54c(0x10ba) = CONST 
    0x54f: v54f_0 = CALLPRIVATE v54c(0x10ba), v542, v539, v51c(0x550)

    Begin block 0x550
    prev=[0x51b], succ=[]
    =================================
    0x551: v551(0x40) = CONST 
    0x553: v553 = MLOAD v551(0x40)
    0x556: v556 = ISZERO v54f_0
    0x557: v557 = ISZERO v556
    0x558: v558 = ISZERO v557
    0x559: v559 = ISZERO v558
    0x55b: MSTORE v553, v559
    0x55c: v55c(0x20) = CONST 
    0x55e: v55e = ADD v55c(0x20), v553
    0x562: v562(0x40) = CONST 
    0x564: v564 = MLOAD v562(0x40)
    0x567: v567 = SUB v55e, v564
    0x569: RETURN v564, v567

}

function disallowTransfers(address[])() public {
    Begin block 0x56a
    prev=[], succ=[0x571, 0x575]
    =================================
    0x56b: v56b = CALLVALUE 
    0x56c: v56c = ISZERO v56b
    0x56d: v56d(0x575) = CONST 
    0x570: JUMPI v56d(0x575), v56c

    Begin block 0x571
    prev=[0x56a], succ=[]
    =================================
    0x571: v571(0x0) = CONST 
    0x574: REVERT v571(0x0), v571(0x0)

    Begin block 0x575
    prev=[0x56a], succ=[0x5c2]
    =================================
    0x576: v576(0x5c2) = CONST 
    0x579: v579(0x4) = CONST 
    0x57d: v57d = CALLDATALOAD v579(0x4)
    0x57f: v57f(0x20) = CONST 
    0x581: v581(0x24) = ADD v57f(0x20), v579(0x4)
    0x584: v584 = ADD v579(0x4), v57d
    0x586: v586 = CALLDATALOAD v584
    0x588: v588(0x20) = CONST 
    0x58a: v58a = ADD v588(0x20), v584
    0x58e: v58e(0x20) = CONST 
    0x590: v590 = MUL v58e(0x20), v586
    0x591: v591(0x20) = CONST 
    0x593: v593 = ADD v591(0x20), v590
    0x594: v594(0x40) = CONST 
    0x596: v596 = MLOAD v594(0x40)
    0x599: v599 = ADD v596, v593
    0x59a: v59a(0x40) = CONST 
    0x59c: MSTORE v59a(0x40), v599
    0x5a4: MSTORE v596, v586
    0x5a5: v5a5(0x20) = CONST 
    0x5a7: v5a7 = ADD v5a5(0x20), v596
    0x5aa: v5aa(0x20) = CONST 
    0x5ac: v5ac = MUL v5aa(0x20), v586
    0x5b0: CALLDATACOPY v5a7, v58a, v5ac
    0x5b2: v5b2 = ADD v5a7, v5ac
    0x5be: v5be(0x117a) = CONST 
    0x5c1: CALLPRIVATE v5be(0x117a), v596, v576(0x5c2)

    Begin block 0x5c2
    prev=[0x575], succ=[]
    =================================
    0x5c3: STOP 

}

function emergencyERC20Drain(address,uint256)() public {
    Begin block 0x5c4
    prev=[], succ=[0x5cb, 0x5cf]
    =================================
    0x5c5: v5c5 = CALLVALUE 
    0x5c6: v5c6 = ISZERO v5c5
    0x5c7: v5c7(0x5cf) = CONST 
    0x5ca: JUMPI v5c7(0x5cf), v5c6

    Begin block 0x5cb
    prev=[0x5c4], succ=[]
    =================================
    0x5cb: v5cb(0x0) = CONST 
    0x5ce: REVERT v5cb(0x0), v5cb(0x0)

    Begin block 0x5cf
    prev=[0x5c4], succ=[0x1266]
    =================================
    0x5d0: v5d0(0x604) = CONST 
    0x5d3: v5d3(0x4) = CONST 
    0x5d7: v5d7 = CALLDATALOAD v5d3(0x4)
    0x5d8: v5d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ed: v5ed = AND v5d8(0xffffffffffffffffffffffffffffffffffffffff), v5d7
    0x5ef: v5ef(0x20) = CONST 
    0x5f1: v5f1(0x24) = ADD v5ef(0x20), v5d3(0x4)
    0x5f6: v5f6 = CALLDATALOAD v5f1(0x24)
    0x5f8: v5f8(0x20) = CONST 
    0x5fa: v5fa(0x44) = ADD v5f8(0x20), v5f1(0x24)
    0x600: v600(0x1266) = CONST 
    0x603: JUMP v600(0x1266)

    Begin block 0x1266
    prev=[0x5cf], succ=[0x1326, 0x132a]
    =================================
    0x1267: v1267(0x0) = CONST 
    0x1269: v1269(0xb9e29984fe50602e7a619662ebed4f90d93824c7) = CONST 
    0x1281: v1281(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1296: v1296 = AND v1281(0xffffffffffffffffffffffffffffffffffffffff), v5ed
    0x1297: v1297(0xa9059cbb) = CONST 
    0x129e: v129e(0x0) = CONST 
    0x12a0: v12a0(0x40) = CONST 
    0x12a2: v12a2 = MLOAD v12a0(0x40)
    0x12a3: v12a3(0x20) = CONST 
    0x12a5: v12a5 = ADD v12a3(0x20), v12a2
    0x12a6: MSTORE v12a5, v129e(0x0)
    0x12a7: v12a7(0x40) = CONST 
    0x12a9: v12a9 = MLOAD v12a7(0x40)
    0x12ab: v12ab(0xffffffff) = CONST 
    0x12b0: v12b0(0xa9059cbb) = AND v12ab(0xffffffff), v1297(0xa9059cbb)
    0x12b1: v12b1(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x12cf: v12cf(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v12b1(0x100000000000000000000000000000000000000000000000000000000), v12b0(0xa9059cbb)
    0x12d1: MSTORE v12a9, v12cf(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x12d2: v12d2(0x4) = CONST 
    0x12d4: v12d4 = ADD v12d2(0x4), v12a9
    0x12d7: v12d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ec: v12ec(0xb9e29984fe50602e7a619662ebed4f90d93824c7) = AND v12d7(0xffffffffffffffffffffffffffffffffffffffff), v1269(0xb9e29984fe50602e7a619662ebed4f90d93824c7)
    0x12ed: v12ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1302: v1302(0xb9e29984fe50602e7a619662ebed4f90d93824c7) = AND v12ed(0xffffffffffffffffffffffffffffffffffffffff), v12ec(0xb9e29984fe50602e7a619662ebed4f90d93824c7)
    0x1304: MSTORE v12d4, v1302(0xb9e29984fe50602e7a619662ebed4f90d93824c7)
    0x1305: v1305(0x20) = CONST 
    0x1307: v1307 = ADD v1305(0x20), v12d4
    0x130a: MSTORE v1307, v5f6
    0x130b: v130b(0x20) = CONST 
    0x130d: v130d = ADD v130b(0x20), v1307
    0x1312: v1312(0x20) = CONST 
    0x1314: v1314(0x40) = CONST 
    0x1316: v1316 = MLOAD v1314(0x40)
    0x1319: v1319 = SUB v130d, v1316
    0x131b: v131b(0x0) = CONST 
    0x131f: v131f = EXTCODESIZE v1296
    0x1320: v1320 = ISZERO v131f
    0x1321: v1321 = ISZERO v1320
    0x1322: v1322(0x132a) = CONST 
    0x1325: JUMPI v1322(0x132a), v1321

    Begin block 0x1326
    prev=[0x1266], succ=[]
    =================================
    0x1326: v1326(0x0) = CONST 
    0x1329: REVERT v1326(0x0), v1326(0x0)

    Begin block 0x132a
    prev=[0x1266], succ=[0x1337, 0x133b]
    =================================
    0x132b: v132b(0x2c6) = CONST 
    0x132e: v132e = GAS 
    0x132f: v132f = SUB v132e, v132b(0x2c6)
    0x1330: v1330 = CALL v132f, v1296, v131b(0x0), v1316, v1319, v1316, v1312(0x20)
    0x1331: v1331 = ISZERO v1330
    0x1332: v1332 = ISZERO v1331
    0x1333: v1333(0x133b) = CONST 
    0x1336: JUMPI v1333(0x133b), v1332

    Begin block 0x1337
    prev=[0x132a], succ=[]
    =================================
    0x1337: v1337(0x0) = CONST 
    0x133a: REVERT v1337(0x0), v1337(0x0)

    Begin block 0x133b
    prev=[0x132a], succ=[0x604]
    =================================
    0x133f: v133f(0x40) = CONST 
    0x1341: v1341 = MLOAD v133f(0x40)
    0x1343: v1343 = MLOAD v1341
    0x134a: JUMP v5d0(0x604)

    Begin block 0x604
    prev=[0x133b], succ=[]
    =================================
    0x605: STOP 

}

function allowance(address,address)() public {
    Begin block 0x606
    prev=[], succ=[0x60d, 0x611]
    =================================
    0x607: v607 = CALLVALUE 
    0x608: v608 = ISZERO v607
    0x609: v609(0x611) = CONST 
    0x60c: JUMPI v609(0x611), v608

    Begin block 0x60d
    prev=[0x606], succ=[]
    =================================
    0x60d: v60d(0x0) = CONST 
    0x610: REVERT v60d(0x0), v60d(0x0)

    Begin block 0x611
    prev=[0x606], succ=[0x134b]
    =================================
    0x612: v612(0x65c) = CONST 
    0x615: v615(0x4) = CONST 
    0x619: v619 = CALLDATALOAD v615(0x4)
    0x61a: v61a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x62f: v62f = AND v61a(0xffffffffffffffffffffffffffffffffffffffff), v619
    0x631: v631(0x20) = CONST 
    0x633: v633(0x24) = ADD v631(0x20), v615(0x4)
    0x638: v638 = CALLDATALOAD v633(0x24)
    0x639: v639(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x64e: v64e = AND v639(0xffffffffffffffffffffffffffffffffffffffff), v638
    0x650: v650(0x20) = CONST 
    0x652: v652(0x44) = ADD v650(0x20), v633(0x24)
    0x658: v658(0x134b) = CONST 
    0x65b: JUMP v658(0x134b)

    Begin block 0x134b
    prev=[0x611], succ=[0x65c]
    =================================
    0x134c: v134c(0x0) = CONST 
    0x134e: v134e(0x1) = CONST 
    0x1350: v1350(0x0) = CONST 
    0x1353: v1353(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1368: v1368 = AND v1353(0xffffffffffffffffffffffffffffffffffffffff), v62f
    0x1369: v1369(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x137e: v137e = AND v1369(0xffffffffffffffffffffffffffffffffffffffff), v1368
    0x1380: MSTORE v1350(0x0), v137e
    0x1381: v1381(0x20) = CONST 
    0x1383: v1383(0x20) = ADD v1381(0x20), v1350(0x0)
    0x1386: MSTORE v1383(0x20), v134e(0x1)
    0x1387: v1387(0x20) = CONST 
    0x1389: v1389(0x40) = ADD v1387(0x20), v1383(0x20)
    0x138a: v138a(0x0) = CONST 
    0x138c: v138c = SHA3 v138a(0x0), v1389(0x40)
    0x138d: v138d(0x0) = CONST 
    0x1390: v1390(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13a5: v13a5 = AND v1390(0xffffffffffffffffffffffffffffffffffffffff), v64e
    0x13a6: v13a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13bb: v13bb = AND v13a6(0xffffffffffffffffffffffffffffffffffffffff), v13a5
    0x13bd: MSTORE v138d(0x0), v13bb
    0x13be: v13be(0x20) = CONST 
    0x13c0: v13c0(0x20) = ADD v13be(0x20), v138d(0x0)
    0x13c3: MSTORE v13c0(0x20), v138c
    0x13c4: v13c4(0x20) = CONST 
    0x13c6: v13c6(0x40) = ADD v13c4(0x20), v13c0(0x20)
    0x13c7: v13c7(0x0) = CONST 
    0x13c9: v13c9 = SHA3 v13c7(0x0), v13c6(0x40)
    0x13ca: v13ca = SLOAD v13c9
    0x13d1: JUMP v612(0x65c)

    Begin block 0x65c
    prev=[0x134b], succ=[]
    =================================
    0x65d: v65d(0x40) = CONST 
    0x65f: v65f = MLOAD v65d(0x40)
    0x663: MSTORE v65f, v13ca
    0x664: v664(0x20) = CONST 
    0x666: v666 = ADD v664(0x20), v65f
    0x66a: v66a(0x40) = CONST 
    0x66c: v66c = MLOAD v66a(0x40)
    0x66f: v66f = SUB v666, v66c
    0x671: RETURN v66c, v66f

}

function transferOwnership(address)() public {
    Begin block 0x672
    prev=[], succ=[0x679, 0x67d]
    =================================
    0x673: v673 = CALLVALUE 
    0x674: v674 = ISZERO v673
    0x675: v675(0x67d) = CONST 
    0x678: JUMPI v675(0x67d), v674

    Begin block 0x679
    prev=[0x672], succ=[]
    =================================
    0x679: v679(0x0) = CONST 
    0x67c: REVERT v679(0x0), v679(0x0)

    Begin block 0x67d
    prev=[0x672], succ=[0x13d2]
    =================================
    0x67e: v67e(0x6a9) = CONST 
    0x681: v681(0x4) = CONST 
    0x685: v685 = CALLDATALOAD v681(0x4)
    0x686: v686(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x69b: v69b = AND v686(0xffffffffffffffffffffffffffffffffffffffff), v685
    0x69d: v69d(0x20) = CONST 
    0x69f: v69f(0x24) = ADD v69d(0x20), v681(0x4)
    0x6a5: v6a5(0x13d2) = CONST 
    0x6a8: JUMP v6a5(0x13d2)

    Begin block 0x13d2
    prev=[0x67d], succ=[0x142a, 0x142e]
    =================================
    0x13d3: v13d3(0x3) = CONST 
    0x13d5: v13d5(0x0) = CONST 
    0x13d8: v13d8 = SLOAD v13d3(0x3)
    0x13da: v13da(0x100) = CONST 
    0x13dd: v13dd(0x1) = EXP v13da(0x100), v13d5(0x0)
    0x13df: v13df = DIV v13d8, v13dd(0x1)
    0x13e0: v13e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13f5: v13f5 = AND v13e0(0xffffffffffffffffffffffffffffffffffffffff), v13df
    0x13f6: v13f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x140b: v140b = AND v13f6(0xffffffffffffffffffffffffffffffffffffffff), v13f5
    0x140c: v140c = CALLER 
    0x140d: v140d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1422: v1422 = AND v140d(0xffffffffffffffffffffffffffffffffffffffff), v140c
    0x1423: v1423 = EQ v1422, v140b
    0x1424: v1424 = ISZERO v1423
    0x1425: v1425 = ISZERO v1424
    0x1426: v1426(0x142e) = CONST 
    0x1429: JUMPI v1426(0x142e), v1425

    Begin block 0x142a
    prev=[0x13d2], succ=[]
    =================================
    0x142a: v142a(0x0) = CONST 
    0x142d: REVERT v142a(0x0), v142a(0x0)

    Begin block 0x142e
    prev=[0x13d2], succ=[0x1466, 0x146a]
    =================================
    0x142f: v142f(0x0) = CONST 
    0x1431: v1431(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1446: v1446(0x0) = AND v1431(0xffffffffffffffffffffffffffffffffffffffff), v142f(0x0)
    0x1448: v1448(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x145d: v145d = AND v1448(0xffffffffffffffffffffffffffffffffffffffff), v69b
    0x145e: v145e = EQ v145d, v1446(0x0)
    0x145f: v145f = ISZERO v145e
    0x1460: v1460 = ISZERO v145f
    0x1461: v1461 = ISZERO v1460
    0x1462: v1462(0x146a) = CONST 
    0x1465: JUMPI v1462(0x146a), v1461

    Begin block 0x1466
    prev=[0x142e], succ=[]
    =================================
    0x1466: v1466(0x0) = CONST 
    0x1469: REVERT v1466(0x0), v1466(0x0)

    Begin block 0x146a
    prev=[0x142e], succ=[0x6a9]
    =================================
    0x146c: v146c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1481: v1481 = AND v146c(0xffffffffffffffffffffffffffffffffffffffff), v69b
    0x1482: v1482(0x3) = CONST 
    0x1484: v1484(0x0) = CONST 
    0x1487: v1487 = SLOAD v1482(0x3)
    0x1489: v1489(0x100) = CONST 
    0x148c: v148c(0x1) = EXP v1489(0x100), v1484(0x0)
    0x148e: v148e = DIV v1487, v148c(0x1)
    0x148f: v148f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14a4: v14a4 = AND v148f(0xffffffffffffffffffffffffffffffffffffffff), v148e
    0x14a5: v14a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ba: v14ba = AND v14a5(0xffffffffffffffffffffffffffffffffffffffff), v14a4
    0x14bb: v14bb(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x14dc: v14dc(0x40) = CONST 
    0x14de: v14de = MLOAD v14dc(0x40)
    0x14df: v14df(0x40) = CONST 
    0x14e1: v14e1 = MLOAD v14df(0x40)
    0x14e4: v14e4 = SUB v14de, v14e1
    0x14e6: LOG3 v14e1, v14e4, v14bb(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v14ba, v1481
    0x14e8: v14e8(0x3) = CONST 
    0x14ea: v14ea(0x0) = CONST 
    0x14ec: v14ec(0x100) = CONST 
    0x14ef: v14ef(0x1) = EXP v14ec(0x100), v14ea(0x0)
    0x14f1: v14f1 = SLOAD v14e8(0x3)
    0x14f3: v14f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1508: v1508(0xffffffffffffffffffffffffffffffffffffffff) = MUL v14f3(0xffffffffffffffffffffffffffffffffffffffff), v14ef(0x1)
    0x1509: v1509(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1508(0xffffffffffffffffffffffffffffffffffffffff)
    0x150a: v150a = AND v1509(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v14f1
    0x150d: v150d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1522: v1522 = AND v150d(0xffffffffffffffffffffffffffffffffffffffff), v69b
    0x1523: v1523 = MUL v1522, v14ef(0x1)
    0x1524: v1524 = OR v1523, v150a
    0x1526: SSTORE v14e8(0x3), v1524
    0x1529: JUMP v67e(0x6a9)

    Begin block 0x6a9
    prev=[0x146a], succ=[]
    =================================
    0x6aa: STOP 

}

function 0x7fc(v7fcarg0, v7fcarg1) private {
    Begin block 0x7fc
    prev=[], succ=[0x856, 0x85a]
    =================================
    0x7fd: v7fd(0x0) = CONST 
    0x7ff: v7ff(0x3) = CONST 
    0x801: v801(0x0) = CONST 
    0x804: v804 = SLOAD v7ff(0x3)
    0x806: v806(0x100) = CONST 
    0x809: v809(0x1) = EXP v806(0x100), v801(0x0)
    0x80b: v80b = DIV v804, v809(0x1)
    0x80c: v80c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x821: v821 = AND v80c(0xffffffffffffffffffffffffffffffffffffffff), v80b
    0x822: v822(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x837: v837 = AND v822(0xffffffffffffffffffffffffffffffffffffffff), v821
    0x838: v838 = CALLER 
    0x839: v839(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x84e: v84e = AND v839(0xffffffffffffffffffffffffffffffffffffffff), v838
    0x84f: v84f = EQ v84e, v837
    0x850: v850 = ISZERO v84f
    0x851: v851 = ISZERO v850
    0x852: v852(0x85a) = CONST 
    0x855: JUMPI v852(0x85a), v851

    Begin block 0x856
    prev=[0x7fc], succ=[]
    =================================
    0x856: v856(0x0) = CONST 
    0x859: REVERT v856(0x0), v856(0x0)

    Begin block 0x85a
    prev=[0x7fc], succ=[0x85f]
    =================================
    0x85b: v85b(0x0) = CONST 
    0x6144: v6144(0x85f) = CONST 
    0x6164: JUMP v6144(0x85f)

    Begin block 0x85f
    prev=[0x85a, 0x87c], succ=[0x869, 0x8e4]
    =================================
    0x85f_0x0: v85f_0 = PHI v85b(0x0), v8dc
    0x861: v861 = MLOAD v7fcarg0
    0x863: v863 = LT v85f_0, v861
    0x864: v864 = ISZERO v863
    0x865: v865(0x8e4) = CONST 
    0x868: JUMPI v865(0x8e4), v864

    Begin block 0x869
    prev=[0x85f], succ=[0x87b, 0x87c]
    =================================
    0x869: v869(0x1) = CONST 
    0x869_0x0: v869_0 = PHI v85b(0x0), v8dc
    0x86b: v86b(0x4) = CONST 
    0x86d: v86d(0x0) = CONST 
    0x872: v872 = MLOAD v7fcarg0
    0x874: v874 = LT v869_0, v872
    0x875: v875 = ISZERO v874
    0x876: v876 = ISZERO v875
    0x877: v877(0x87c) = CONST 
    0x87a: JUMPI v877(0x87c), v876

    Begin block 0x87b
    prev=[0x869], succ=[]
    =================================
    0x87b: THROW 

    Begin block 0x87c
    prev=[0x869], succ=[0x85f]
    =================================
    0x87c_0x0: v87c_0 = PHI v85b(0x0), v8dc
    0x87c_0x5: v87c_5 = PHI v85b(0x0), v8dc
    0x87e: v87e(0x20) = CONST 
    0x880: v880 = ADD v87e(0x20), v7fcarg0
    0x882: v882(0x20) = CONST 
    0x884: v884 = MUL v882(0x20), v87c_0
    0x885: v885 = ADD v884, v880
    0x886: v886 = MLOAD v885
    0x887: v887(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x89c: v89c = AND v887(0xffffffffffffffffffffffffffffffffffffffff), v886
    0x89d: v89d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b2: v8b2 = AND v89d(0xffffffffffffffffffffffffffffffffffffffff), v89c
    0x8b4: MSTORE v86d(0x0), v8b2
    0x8b5: v8b5(0x20) = CONST 
    0x8b7: v8b7 = ADD v8b5(0x20), v86d(0x0)
    0x8ba: MSTORE v8b7, v86b(0x4)
    0x8bb: v8bb(0x20) = CONST 
    0x8bd: v8bd = ADD v8bb(0x20), v8b7
    0x8be: v8be(0x0) = CONST 
    0x8c0: v8c0 = SHA3 v8be(0x0), v8bd
    0x8c1: v8c1(0x0) = CONST 
    0x8c3: v8c3(0x100) = CONST 
    0x8c6: v8c6(0x1) = EXP v8c3(0x100), v8c1(0x0)
    0x8c8: v8c8 = SLOAD v8c0
    0x8ca: v8ca(0xff) = CONST 
    0x8cc: v8cc(0xff) = MUL v8ca(0xff), v8c6(0x1)
    0x8cd: v8cd(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v8cc(0xff)
    0x8ce: v8ce = AND v8cd(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v8c8
    0x8d1: v8d1 = ISZERO v869(0x1)
    0x8d2: v8d2 = ISZERO v8d1
    0x8d3: v8d3 = MUL v8d2, v8c6(0x1)
    0x8d4: v8d4 = OR v8d3, v8ce
    0x8d6: SSTORE v8c0, v8d4
    0x8da: v8da(0x1) = CONST 
    0x8dc: v8dc = ADD v8da(0x1), v87c_5
    0x8e0: v8e0(0x85f) = CONST 
    0x8e3: JUMP v8e0(0x85f)

    Begin block 0x8e4
    prev=[0x85f], succ=[]
    =================================
    0x8e7: RETURNPRIVATE v7fcarg1

}

function 0x8f2(v8f2arg0, v8f2arg1, v8f2arg2, v8f2arg3) private {
    Begin block 0x8f2
    prev=[], succ=[0x947, 0x995]
    =================================
    0x8f3: v8f3(0x0) = CONST 
    0x8f5: v8f5(0x4) = CONST 
    0x8f7: v8f7(0x0) = CONST 
    0x8fa: v8fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x90f: v90f = AND v8fa(0xffffffffffffffffffffffffffffffffffffffff), v8f2arg2
    0x910: v910(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x925: v925 = AND v910(0xffffffffffffffffffffffffffffffffffffffff), v90f
    0x927: MSTORE v8f7(0x0), v925
    0x928: v928(0x20) = CONST 
    0x92a: v92a(0x20) = ADD v928(0x20), v8f7(0x0)
    0x92d: MSTORE v92a(0x20), v8f5(0x4)
    0x92e: v92e(0x20) = CONST 
    0x930: v930(0x40) = ADD v92e(0x20), v92a(0x20)
    0x931: v931(0x0) = CONST 
    0x933: v933 = SHA3 v931(0x0), v930(0x40)
    0x934: v934(0x0) = CONST 
    0x937: v937 = SLOAD v933
    0x939: v939(0x100) = CONST 
    0x93c: v93c(0x1) = EXP v939(0x100), v934(0x0)
    0x93e: v93e = DIV v937, v93c(0x1)
    0x93f: v93f(0xff) = CONST 
    0x941: v941 = AND v93f(0xff), v93e
    0x943: v943(0x995) = CONST 
    0x946: JUMPI v943(0x995), v941

    Begin block 0x947
    prev=[0x8f2], succ=[0x995]
    =================================
    0x948: v948(0x4) = CONST 
    0x94a: v94a(0x0) = CONST 
    0x94d: v94d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x962: v962 = AND v94d(0xffffffffffffffffffffffffffffffffffffffff), v8f2arg1
    0x963: v963(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x978: v978 = AND v963(0xffffffffffffffffffffffffffffffffffffffff), v962
    0x97a: MSTORE v94a(0x0), v978
    0x97b: v97b(0x20) = CONST 
    0x97d: v97d(0x20) = ADD v97b(0x20), v94a(0x0)
    0x980: MSTORE v97d(0x20), v948(0x4)
    0x981: v981(0x20) = CONST 
    0x983: v983(0x40) = ADD v981(0x20), v97d(0x20)
    0x984: v984(0x0) = CONST 
    0x986: v986 = SHA3 v984(0x0), v983(0x40)
    0x987: v987(0x0) = CONST 
    0x98a: v98a = SLOAD v986
    0x98c: v98c(0x100) = CONST 
    0x98f: v98f(0x1) = EXP v98c(0x100), v987(0x0)
    0x991: v991 = DIV v98a, v98f(0x1)
    0x992: v992(0xff) = CONST 
    0x994: v994 = AND v992(0xff), v991
    0x6b44: v6b44(0x995) = CONST 
    0x6b64: JUMP v6b44(0x995)

    Begin block 0x995
    prev=[0x8f2, 0x947], succ=[0x99c, 0x9a0]
    =================================
    0x995_0x0: v995_0 = PHI v941, v994
    0x996: v996 = ISZERO v995_0
    0x997: v997 = ISZERO v996
    0x998: v998(0x9a0) = CONST 
    0x99b: JUMPI v998(0x9a0), v997

    Begin block 0x99c
    prev=[0x995], succ=[]
    =================================
    0x99c: v99c(0x0) = CONST 
    0x99f: REVERT v99c(0x0), v99c(0x0)

    Begin block 0x9a0
    prev=[0x995], succ=[0x9ab]
    =================================
    0x9a1: v9a1(0x9ab) = CONST 
    0x9a7: v9a7(0x152a) = CONST 
    0x9aa: v9aa_0 = CALLPRIVATE v9a7(0x152a), v8f2arg0, v8f2arg1, v8f2arg2, v9a1(0x9ab)

    Begin block 0x9ab
    prev=[0x9a0], succ=[]
    =================================
    0x9b3: RETURNPRIVATE v8f2arg3, v9aa_0

}

function fallback()() public {
    Begin block 0xf1
    prev=[], succ=[]
    =================================
    0xf2: vf2(0x0) = CONST 
    0xf5: REVERT vf2(0x0), vf2(0x0)

}

function creator()() public {
    Begin block 0xf6
    prev=[], succ=[0xfd, 0x101]
    =================================
    0xf7: vf7 = CALLVALUE 
    0xf8: vf8 = ISZERO vf7
    0xf9: vf9(0x101) = CONST 
    0xfc: JUMPI vf9(0x101), vf8

    Begin block 0xfd
    prev=[0xf6], succ=[]
    =================================
    0xfd: vfd(0x0) = CONST 
    0x100: REVERT vfd(0x0), vfd(0x0)

    Begin block 0x101
    prev=[0xf6], succ=[0x6ab]
    =================================
    0x102: v102(0x109) = CONST 
    0x105: v105(0x6ab) = CONST 
    0x108: JUMP v105(0x6ab)

    Begin block 0x6ab
    prev=[0x101], succ=[0x109]
    =================================
    0x6ac: v6ac(0x3) = CONST 
    0x6ae: v6ae(0x0) = CONST 
    0x6b1: v6b1 = SLOAD v6ac(0x3)
    0x6b3: v6b3(0x100) = CONST 
    0x6b6: v6b6(0x1) = EXP v6b3(0x100), v6ae(0x0)
    0x6b8: v6b8 = DIV v6b1, v6b6(0x1)
    0x6b9: v6b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ce: v6ce = AND v6b9(0xffffffffffffffffffffffffffffffffffffffff), v6b8
    0x6d0: JUMP v102(0x109)

    Begin block 0x109
    prev=[0x6ab], succ=[]
    =================================
    0x10a: v10a(0x40) = CONST 
    0x10c: v10c = MLOAD v10a(0x40)
    0x10f: v10f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x124: v124 = AND v10f(0xffffffffffffffffffffffffffffffffffffffff), v6ce
    0x125: v125(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13a: v13a = AND v125(0xffffffffffffffffffffffffffffffffffffffff), v124
    0x13c: MSTORE v10c, v13a
    0x13d: v13d(0x20) = CONST 
    0x13f: v13f = ADD v13d(0x20), v10c
    0x143: v143(0x40) = CONST 
    0x145: v145 = MLOAD v143(0x40)
    0x148: v148 = SUB v13f, v145
    0x14a: RETURN v145, v148

}

