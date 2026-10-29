// ---- Gigahorse recovered facts ----
// Contract: b05_contract_036
// Public functions (27):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   burnFrom(address,uint256)  [0x79cc6790]
//   buy()  [0xa6f2ae3a]
//   buyMultiplier()  [0x3121c7c0]
//   buyPrice()  [0x8620410b]
//   decimals()  [0x313ce567]
//   etherTransfer(address,uint256)  [0x9c250dd8]
//   fallback()  [0x00000000]
//   freezeAccount(address,bool)  [0xe724529c]
//   frozenAccount(address)  [0xb414d4b6]
//   genericTransfer(address,uint256,bytes)  [0x887f6178]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   sell(uint256)  [0xe4849b32]
//   sellMultiplier()  [0xfed0d2a1]
//   sellPrice()  [0x4b750334]
//   setPrices(uint256,uint256,uint256,uint256)  [0xd8e86854]
//   symbol()  [0x95d89b41]
//   tokenTransfer(address,uint256)  [0x68cdafe6]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (12 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (6):
//   burn(uint256) guarded by 0x5
//   burnFrom(address,uint256) guarded by 0x6
//   freezeAccount(address,bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   setPrices(uint256,uint256,uint256,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by 0x6
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x33c38]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x22e38: v22e38(0x33c38) = CONST 
    0x22e58: JUMPI v22e38(0x33c38), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x34638]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x23838: v23838(0x34638) = CONST 
    0x23858: JUMPI v23838(0x34638), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x35038]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x24238: v24238(0x35038) = CONST 
    0x24258: JUMPI v24238(0x35038), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x35a38]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x24c38: v24c38(0x35a38) = CONST 
    0x24c58: JUMPI v24c38(0x35a38), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x36438]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x25638: v25638(0x36438) = CONST 
    0x25658: JUMPI v25638(0x36438), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x36e38]
    =================================
    0x62: v62(0x3121c7c0) = CONST 
    0x67: v67 = EQ v62(0x3121c7c0), v34
    0x26038: v26038(0x36e38) = CONST 
    0x26058: JUMPI v26038(0x36e38), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x37838]
    =================================
    0x6d: v6d(0x313ce567) = CONST 
    0x72: v72 = EQ v6d(0x313ce567), v34
    0x26a38: v26a38(0x37838) = CONST 
    0x26a58: JUMPI v26a38(0x37838), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x38238]
    =================================
    0x78: v78(0x42966c68) = CONST 
    0x7d: v7d = EQ v78(0x42966c68), v34
    0x27438: v27438(0x38238) = CONST 
    0x27458: JUMPI v27438(0x38238), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x38c38]
    =================================
    0x83: v83(0x4b750334) = CONST 
    0x88: v88 = EQ v83(0x4b750334), v34
    0x27e38: v27e38(0x38c38) = CONST 
    0x27e58: JUMPI v27e38(0x38c38), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x39638]
    =================================
    0x8e: v8e(0x68cdafe6) = CONST 
    0x93: v93 = EQ v8e(0x68cdafe6), v34
    0x28838: v28838(0x39638) = CONST 
    0x28858: JUMPI v28838(0x39638), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x3a038]
    =================================
    0x99: v99(0x70a08231) = CONST 
    0x9e: v9e = EQ v99(0x70a08231), v34
    0x29238: v29238(0x3a038) = CONST 
    0x29258: JUMPI v29238(0x3a038), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x3aa38]
    =================================
    0xa4: va4(0x79cc6790) = CONST 
    0xa9: va9 = EQ va4(0x79cc6790), v34
    0x29c38: v29c38(0x3aa38) = CONST 
    0x29c58: JUMPI v29c38(0x3aa38), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x3b438]
    =================================
    0xaf: vaf(0x8620410b) = CONST 
    0xb4: vb4 = EQ vaf(0x8620410b), v34
    0x2a638: v2a638(0x3b438) = CONST 
    0x2a658: JUMPI v2a638(0x3b438), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x3be38]
    =================================
    0xba: vba(0x887f6178) = CONST 
    0xbf: vbf = EQ vba(0x887f6178), v34
    0x2b038: v2b038(0x3be38) = CONST 
    0x2b058: JUMPI v2b038(0x3be38), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x3c838]
    =================================
    0xc5: vc5(0x8da5cb5b) = CONST 
    0xca: vca = EQ vc5(0x8da5cb5b), v34
    0x2ba38: v2ba38(0x3c838) = CONST 
    0x2ba58: JUMPI v2ba38(0x3c838), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x3d238]
    =================================
    0xd0: vd0(0x95d89b41) = CONST 
    0xd5: vd5 = EQ vd0(0x95d89b41), v34
    0x2c438: v2c438(0x3d238) = CONST 
    0x2c458: JUMPI v2c438(0x3d238), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x3dc38]
    =================================
    0xdb: vdb(0x9c250dd8) = CONST 
    0xe0: ve0 = EQ vdb(0x9c250dd8), v34
    0x2ce38: v2ce38(0x3dc38) = CONST 
    0x2ce58: JUMPI v2ce38(0x3dc38), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x3e638]
    =================================
    0xe6: ve6(0xa6f2ae3a) = CONST 
    0xeb: veb = EQ ve6(0xa6f2ae3a), v34
    0x2d838: v2d838(0x3e638) = CONST 
    0x2d858: JUMPI v2d838(0x3e638), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x3f038]
    =================================
    0xf1: vf1(0xa9059cbb) = CONST 
    0xf6: vf6 = EQ vf1(0xa9059cbb), v34
    0x2e238: v2e238(0x3f038) = CONST 
    0x2e258: JUMPI v2e238(0x3f038), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x3fa38]
    =================================
    0xfc: vfc(0xb414d4b6) = CONST 
    0x101: v101 = EQ vfc(0xb414d4b6), v34
    0x2ec38: v2ec38(0x3fa38) = CONST 
    0x2ec58: JUMPI v2ec38(0x3fa38), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x40438]
    =================================
    0x107: v107(0xcae9ca51) = CONST 
    0x10c: v10c = EQ v107(0xcae9ca51), v34
    0x2f638: v2f638(0x40438) = CONST 
    0x2f658: JUMPI v2f638(0x40438), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x40e38]
    =================================
    0x112: v112(0xd8e86854) = CONST 
    0x117: v117 = EQ v112(0xd8e86854), v34
    0x30038: v30038(0x40e38) = CONST 
    0x30058: JUMPI v30038(0x40e38), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x41838]
    =================================
    0x11d: v11d(0xdd62ed3e) = CONST 
    0x122: v122 = EQ v11d(0xdd62ed3e), v34
    0x30a38: v30a38(0x41838) = CONST 
    0x30a58: JUMPI v30a38(0x41838), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x42238]
    =================================
    0x128: v128(0xe4849b32) = CONST 
    0x12d: v12d = EQ v128(0xe4849b32), v34
    0x31438: v31438(0x42238) = CONST 
    0x31458: JUMPI v31438(0x42238), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x42c38]
    =================================
    0x133: v133(0xe724529c) = CONST 
    0x138: v138 = EQ v133(0xe724529c), v34
    0x31e38: v31e38(0x42c38) = CONST 
    0x31e58: JUMPI v31e38(0x42c38), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x148, 0x43638]
    =================================
    0x13e: v13e(0xf2fde38b) = CONST 
    0x143: v143 = EQ v13e(0xf2fde38b), v34
    0x32838: v32838(0x43638) = CONST 
    0x32858: JUMPI v32838(0x43638), v143

    Begin block 0x148
    prev=[0x13d], succ=[0x33c38, 0x44038]
    =================================
    0x149: v149(0xfed0d2a1) = CONST 
    0x14e: v14e = EQ v149(0xfed0d2a1), v34
    0x33238: v33238(0x44038) = CONST 
    0x33258: JUMPI v33238(0x44038), v14e

    Begin block 0x33c38
    prev=[0x0, 0x148], succ=[]
    =================================
    0x33c58: v33c58(0x153) = CONST 
    0x33c78: CALLPRIVATE v33c58(0x153)

    Begin block 0x44038
    prev=[0x148], succ=[]
    =================================
    0x44058: v44058(0x575) = CONST 
    0x44078: CALLPRIVATE v44058(0x575)

    Begin block 0x43638
    prev=[0x13d], succ=[]
    =================================
    0x43658: v43658(0x556) = CONST 
    0x43678: CALLPRIVATE v43658(0x556)

    Begin block 0x42c38
    prev=[0x132], succ=[]
    =================================
    0x42c58: v42c58(0x532) = CONST 
    0x42c78: CALLPRIVATE v42c58(0x532)

    Begin block 0x42238
    prev=[0x127], succ=[]
    =================================
    0x42258: v42258(0x51c) = CONST 
    0x42278: CALLPRIVATE v42258(0x51c)

    Begin block 0x41838
    prev=[0x11c], succ=[]
    =================================
    0x41858: v41858(0x4f7) = CONST 
    0x41878: CALLPRIVATE v41858(0x4f7)

    Begin block 0x40e38
    prev=[0x111], succ=[]
    =================================
    0x40e58: v40e58(0x4d8) = CONST 
    0x40e78: CALLPRIVATE v40e58(0x4d8)

    Begin block 0x40438
    prev=[0x106], succ=[]
    =================================
    0x40458: v40458(0x473) = CONST 
    0x40478: CALLPRIVATE v40458(0x473)

    Begin block 0x3fa38
    prev=[0xfb], succ=[]
    =================================
    0x3fa58: v3fa58(0x454) = CONST 
    0x3fa78: CALLPRIVATE v3fa58(0x454)

    Begin block 0x3f038
    prev=[0xf0], succ=[]
    =================================
    0x3f058: v3f058(0x432) = CONST 
    0x3f078: CALLPRIVATE v3f058(0x432)

    Begin block 0x3e638
    prev=[0xe5], succ=[]
    =================================
    0x3e658: v3e658(0x42a) = CONST 
    0x3e678: CALLPRIVATE v3e658(0x42a)

    Begin block 0x3dc38
    prev=[0xda], succ=[]
    =================================
    0x3dc58: v3dc58(0x408) = CONST 
    0x3dc78: CALLPRIVATE v3dc58(0x408)

    Begin block 0x3d238
    prev=[0xcf], succ=[]
    =================================
    0x3d258: v3d258(0x3f5) = CONST 
    0x3d278: CALLPRIVATE v3d258(0x3f5)

    Begin block 0x3c838
    prev=[0xc4], succ=[]
    =================================
    0x3c858: v3c858(0x3c6) = CONST 
    0x3c878: CALLPRIVATE v3c858(0x3c6)

    Begin block 0x3be38
    prev=[0xb9], succ=[]
    =================================
    0x3be58: v3be58(0x361) = CONST 
    0x3be78: CALLPRIVATE v3be58(0x361)

    Begin block 0x3b438
    prev=[0xae], succ=[]
    =================================
    0x3b458: v3b458(0x34e) = CONST 
    0x3b478: CALLPRIVATE v3b458(0x34e)

    Begin block 0x3aa38
    prev=[0xa3], succ=[]
    =================================
    0x3aa58: v3aa58(0x32c) = CONST 
    0x3aa78: CALLPRIVATE v3aa58(0x32c)

    Begin block 0x3a038
    prev=[0x98], succ=[]
    =================================
    0x3a058: v3a058(0x30d) = CONST 
    0x3a078: CALLPRIVATE v3a058(0x30d)

    Begin block 0x39638
    prev=[0x8d], succ=[]
    =================================
    0x39658: v39658(0x2e9) = CONST 
    0x39678: CALLPRIVATE v39658(0x2e9)

    Begin block 0x38c38
    prev=[0x82], succ=[]
    =================================
    0x38c58: v38c58(0x2d6) = CONST 
    0x38c78: CALLPRIVATE v38c58(0x2d6)

    Begin block 0x38238
    prev=[0x77], succ=[]
    =================================
    0x38258: v38258(0x2c0) = CONST 
    0x38278: CALLPRIVATE v38258(0x2c0)

    Begin block 0x37838
    prev=[0x6c], succ=[]
    =================================
    0x37858: v37858(0x297) = CONST 
    0x37878: CALLPRIVATE v37858(0x297)

    Begin block 0x36e38
    prev=[0x61], succ=[]
    =================================
    0x36e58: v36e58(0x284) = CONST 
    0x36e78: CALLPRIVATE v36e58(0x284)

    Begin block 0x36438
    prev=[0x56], succ=[]
    =================================
    0x36458: v36458(0x25c) = CONST 
    0x36478: CALLPRIVATE v36458(0x25c)

    Begin block 0x35a38
    prev=[0x4b], succ=[]
    =================================
    0x35a58: v35a58(0x237) = CONST 
    0x35a78: CALLPRIVATE v35a58(0x237)

    Begin block 0x35038
    prev=[0x40], succ=[]
    =================================
    0x35058: v35058(0x201) = CONST 
    0x35078: CALLPRIVATE v35058(0x201)

    Begin block 0x34638
    prev=[0xd], succ=[]
    =================================
    0x34658: v34658(0x177) = CONST 
    0x34678: CALLPRIVATE v34658(0x177)

}

function fallback()() public {
    Begin block 0x153
    prev=[], succ=[0x165, 0x166]
    =================================
    0x154: v154(0x0) = CONST 
    0x156: v156(0x9) = CONST 
    0x158: v158 = SLOAD v156(0x9)
    0x159: v159(0xa) = CONST 
    0x15b: v15b = SLOAD v159(0xa)
    0x15c: v15c = CALLVALUE 
    0x15d: v15d = MUL v15c, v15b
    0x15f: v15f = ISZERO v158
    0x160: v160 = ISZERO v15f
    0x161: v161(0x166) = CONST 
    0x164: JUMPI v161(0x166), v160

    Begin block 0x165
    prev=[0x153], succ=[]
    =================================
    0x165: THROW 

    Begin block 0x166
    prev=[0x153], succ=[0x174]
    =================================
    0x167: v167 = DIV v15d, v158
    0x16a: v16a(0x174) = CONST 
    0x16d: v16d = ADDRESS 
    0x16e: v16e = CALLER 
    0x170: v170(0x588) = CONST 
    0x173: CALLPRIVATE v170(0x588), v167, v16e, v16d, v16a(0x174)

    Begin block 0x174
    prev=[0x166], succ=[]
    =================================
    0x176: STOP 

}

function name()() public {
    Begin block 0x177
    prev=[], succ=[0x17e, 0x182]
    =================================
    0x178: v178 = CALLVALUE 
    0x179: v179 = ISZERO v178
    0x17a: v17a(0x182) = CONST 
    0x17d: JUMPI v17a(0x182), v179

    Begin block 0x17e
    prev=[0x177], succ=[]
    =================================
    0x17e: v17e(0x0) = CONST 
    0x181: REVERT v17e(0x0), v17e(0x0)

    Begin block 0x182
    prev=[0x177], succ=[0xda58]
    =================================
    0x183: v183(0xda58) = CONST 
    0x186: v186(0x69f) = CONST 
    0x189: v189_0, v189_1 = CALLPRIVATE v186(0x69f), v183(0xda58)

    Begin block 0xda58
    prev=[0x182], succ=[0x1ae0x177]
    =================================
    0xda59: vda59(0x40) = CONST 
    0xda5b: vda5b = MLOAD vda59(0x40)
    0xda5c: vda5c(0x20) = CONST 
    0xda60: MSTORE vda5b, vda5c(0x20)
    0xda64: vda64 = ADD vda5b, vda5c(0x20)
    0xda68: vda68 = MLOAD v189_0
    0xda6a: MSTORE vda64, vda68
    0xda6b: vda6b(0x20) = CONST 
    0xda6d: vda6d = ADD vda6b(0x20), vda64
    0xda71: vda71 = MLOAD v189_0
    0xda73: vda73(0x20) = CONST 
    0xda75: vda75 = ADD vda73(0x20), v189_0
    0xda7a: vda7a(0x0) = CONST 
    0xf5ca: vf5ca(0x1ae) = CONST 
    0xf5ea: JUMP vf5ca(0x1ae)

    Begin block 0x1ae0x177
    prev=[0xda58, 0x1b70x177], succ=[0x1c60x177, 0x1b70x177]
    =================================
    0x1ae0x177_0x0: v1ae177_0 = PHI vda7a(0x0), v1771c1
    0x1b10x177: v1771b1 = LT v1ae177_0, vda71
    0x1b20x177: v1771b2 = ISZERO v1771b1
    0x1b30x177: v1771b3(0x1c6) = CONST 
    0x1b60x177: JUMPI v1771b3(0x1c6), v1771b2

    Begin block 0x1c60x177
    prev=[0x1ae0x177], succ=[0x1f30x177, 0x1da0x177]
    =================================
    0x1cf0x177: v1771cf = ADD vda71, vda6d
    0x1d10x177: v1771d1(0x1f) = CONST 
    0x1d30x177: v1771d3 = AND v1771d1(0x1f), vda71
    0x1d50x177: v1771d5 = ISZERO v1771d3
    0x1d60x177: v1771d6(0x1f3) = CONST 
    0x1d90x177: JUMPI v1771d6(0x1f3), v1771d5

    Begin block 0x1f30x177
    prev=[0x1da0x177, 0x1c60x177], succ=[]
    =================================
    0x1f30x177_0x1: v1f3177_1 = PHI v1771cf, v1771f0
    0x1f90x177: v1771f9(0x40) = CONST 
    0x1fb0x177: v1771fb = MLOAD v1771f9(0x40)
    0x1fe0x177: v1771fe = SUB v1f3177_1, v1771fb
    0x2000x177: RETURN v1771fb, v1771fe

    Begin block 0x1da0x177
    prev=[0x1c60x177], succ=[0x1f30x177]
    =================================
    0x1dc0x177: v1771dc = SUB v1771cf, v1771d3
    0x1de0x177: v1771de = MLOAD v1771dc
    0x1df0x177: v1771df(0x1) = CONST 
    0x1e20x177: v1771e2(0x20) = CONST 
    0x1e40x177: v1771e4 = SUB v1771e2(0x20), v1771d3
    0x1e50x177: v1771e5(0x100) = CONST 
    0x1e80x177: v1771e8 = EXP v1771e5(0x100), v1771e4
    0x1e90x177: v1771e9 = SUB v1771e8, v1771df(0x1)
    0x1ea0x177: v1771ea = NOT v1771e9
    0x1eb0x177: v1771eb = AND v1771ea, v1771de
    0x1ed0x177: MSTORE v1771dc, v1771eb
    0x1ee0x177: v1771ee(0x20) = CONST 
    0x1f00x177: v1771f0 = ADD v1771ee(0x20), v1771dc
    0x26fc0x177: v17726fc(0x1f3) = CONST 
    0x271c0x177: JUMP v17726fc(0x1f3)

    Begin block 0x1b70x177
    prev=[0x1ae0x177], succ=[0x1ae0x177]
    =================================
    0x1b70x177_0x0: v1b7177_0 = PHI vda7a(0x0), v1771c1
    0x1b90x177: v1771b9 = ADD vda75, v1b7177_0
    0x1ba0x177: v1771ba = MLOAD v1771b9
    0x1bd0x177: v1771bd = ADD v1b7177_0, vda6d
    0x1be0x177: MSTORE v1771bd, v1771ba
    0x1bf0x177: v1771bf(0x20) = CONST 
    0x1c10x177: v1771c1 = ADD v1771bf(0x20), v1b7177_0
    0x1c20x177: v1771c2(0x1ae) = CONST 
    0x1c50x177: JUMP v1771c2(0x1ae)

}

function approve(address,uint256)() public {
    Begin block 0x201
    prev=[], succ=[0x208, 0x20c]
    =================================
    0x202: v202 = CALLVALUE 
    0x203: v203 = ISZERO v202
    0x204: v204(0x20c) = CONST 
    0x207: JUMPI v204(0x20c), v203

    Begin block 0x208
    prev=[0x201], succ=[]
    =================================
    0x208: v208(0x0) = CONST 
    0x20b: REVERT v208(0x0), v208(0x0)

    Begin block 0x20c
    prev=[0x201], succ=[0xf60a]
    =================================
    0x20d: v20d(0xf60a) = CONST 
    0x210: v210(0x1) = CONST 
    0x212: v212(0xa0) = CONST 
    0x214: v214(0x2) = CONST 
    0x216: v216(0x10000000000000000000000000000000000000000) = EXP v214(0x2), v212(0xa0)
    0x217: v217(0xffffffffffffffffffffffffffffffffffffffff) = SUB v216(0x10000000000000000000000000000000000000000), v210(0x1)
    0x218: v218(0x4) = CONST 
    0x21a: v21a = CALLDATALOAD v218(0x4)
    0x21b: v21b = AND v21a, v217(0xffffffffffffffffffffffffffffffffffffffff)
    0x21c: v21c(0x24) = CONST 
    0x21e: v21e = CALLDATALOAD v21c(0x24)
    0x21f: v21f(0x73d) = CONST 
    0x222: v222_0 = CALLPRIVATE v21f(0x73d), v21e, v21b, v20d(0xf60a)

    Begin block 0xf60a
    prev=[0x20c], succ=[]
    =================================
    0xf60b: vf60b(0x40) = CONST 
    0xf60d: vf60d = MLOAD vf60b(0x40)
    0xf60f: vf60f = ISZERO v222_0
    0xf610: vf610 = ISZERO vf60f
    0xf612: MSTORE vf60d, vf610
    0xf613: vf613(0x20) = CONST 
    0xf615: vf615 = ADD vf613(0x20), vf60d
    0xf616: vf616(0x40) = CONST 
    0xf618: vf618 = MLOAD vf616(0x40)
    0xf61b: vf61b = SUB vf615, vf618
    0xf61d: RETURN vf618, vf61b

}

function totalSupply()() public {
    Begin block 0x237
    prev=[], succ=[0x23e, 0x242]
    =================================
    0x238: v238 = CALLVALUE 
    0x239: v239 = ISZERO v238
    0x23a: v23a(0x242) = CONST 
    0x23d: JUMPI v23a(0x242), v239

    Begin block 0x23e
    prev=[0x237], succ=[]
    =================================
    0x23e: v23e(0x0) = CONST 
    0x241: REVERT v23e(0x0), v23e(0x0)

    Begin block 0x242
    prev=[0x237], succ=[0x76d]
    =================================
    0x243: v243(0xf63d) = CONST 
    0x246: v246(0x76d) = CONST 
    0x249: JUMP v246(0x76d)

    Begin block 0x76d
    prev=[0x242], succ=[0xf63d]
    =================================
    0x76e: v76e(0x4) = CONST 
    0x770: v770 = SLOAD v76e(0x4)
    0x772: JUMP v243(0xf63d)

    Begin block 0xf63d
    prev=[0x76d], succ=[]
    =================================
    0xf63e: vf63e(0x40) = CONST 
    0xf640: vf640 = MLOAD vf63e(0x40)
    0xf643: MSTORE vf640, v770
    0xf644: vf644(0x20) = CONST 
    0xf646: vf646 = ADD vf644(0x20), vf640
    0xf647: vf647(0x40) = CONST 
    0xf649: vf649 = MLOAD vf647(0x40)
    0xf64c: vf64c = SUB vf646, vf649
    0xf64e: RETURN vf649, vf64c

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x25c
    prev=[], succ=[0x263, 0x267]
    =================================
    0x25d: v25d = CALLVALUE 
    0x25e: v25e = ISZERO v25d
    0x25f: v25f(0x267) = CONST 
    0x262: JUMPI v25f(0x267), v25e

    Begin block 0x263
    prev=[0x25c], succ=[]
    =================================
    0x263: v263(0x0) = CONST 
    0x266: REVERT v263(0x0), v263(0x0)

    Begin block 0x267
    prev=[0x25c], succ=[0x773]
    =================================
    0x268: v268(0xf66e) = CONST 
    0x26b: v26b(0x1) = CONST 
    0x26d: v26d(0xa0) = CONST 
    0x26f: v26f(0x2) = CONST 
    0x271: v271(0x10000000000000000000000000000000000000000) = EXP v26f(0x2), v26d(0xa0)
    0x272: v272(0xffffffffffffffffffffffffffffffffffffffff) = SUB v271(0x10000000000000000000000000000000000000000), v26b(0x1)
    0x273: v273(0x4) = CONST 
    0x275: v275 = CALLDATALOAD v273(0x4)
    0x277: v277 = AND v272(0xffffffffffffffffffffffffffffffffffffffff), v275
    0x279: v279(0x24) = CONST 
    0x27b: v27b = CALLDATALOAD v279(0x24)
    0x27c: v27c = AND v27b, v272(0xffffffffffffffffffffffffffffffffffffffff)
    0x27d: v27d(0x44) = CONST 
    0x27f: v27f = CALLDATALOAD v27d(0x44)
    0x280: v280(0x773) = CONST 
    0x283: JUMP v280(0x773)

    Begin block 0x773
    prev=[0x267], succ=[0x7a4, 0x7a8]
    =================================
    0x774: v774(0x1) = CONST 
    0x776: v776(0xa0) = CONST 
    0x778: v778(0x2) = CONST 
    0x77a: v77a(0x10000000000000000000000000000000000000000) = EXP v778(0x2), v776(0xa0)
    0x77b: v77b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v77a(0x10000000000000000000000000000000000000000), v774(0x1)
    0x77e: v77e = AND v277, v77b(0xffffffffffffffffffffffffffffffffffffffff)
    0x77f: v77f(0x0) = CONST 
    0x783: MSTORE v77f(0x0), v77e
    0x784: v784(0x6) = CONST 
    0x786: v786(0x20) = CONST 
    0x78a: MSTORE v786(0x20), v784(0x6)
    0x78b: v78b(0x40) = CONST 
    0x78f: v78f = SHA3 v77f(0x0), v78b(0x40)
    0x790: v790 = CALLER 
    0x793: v793 = AND v77b(0xffffffffffffffffffffffffffffffffffffffff), v790
    0x795: MSTORE v77f(0x0), v793
    0x798: MSTORE v786(0x20), v78f
    0x79b: v79b = SHA3 v77f(0x0), v78b(0x40)
    0x79c: v79c = SLOAD v79b
    0x79e: v79e = GT v27f, v79c
    0x79f: v79f = ISZERO v79e
    0x7a0: v7a0(0x7a8) = CONST 
    0x7a3: JUMPI v7a0(0x7a8), v79f

    Begin block 0x7a4
    prev=[0x773], succ=[]
    =================================
    0x7a4: v7a4(0x0) = CONST 
    0x7a7: REVERT v7a4(0x0), v7a4(0x0)

    Begin block 0x7a8
    prev=[0x773], succ=[0x7e0]
    =================================
    0x7a9: v7a9(0x1) = CONST 
    0x7ab: v7ab(0xa0) = CONST 
    0x7ad: v7ad(0x2) = CONST 
    0x7af: v7af(0x10000000000000000000000000000000000000000) = EXP v7ad(0x2), v7ab(0xa0)
    0x7b0: v7b0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7af(0x10000000000000000000000000000000000000000), v7a9(0x1)
    0x7b3: v7b3 = AND v277, v7b0(0xffffffffffffffffffffffffffffffffffffffff)
    0x7b4: v7b4(0x0) = CONST 
    0x7b8: MSTORE v7b4(0x0), v7b3
    0x7b9: v7b9(0x6) = CONST 
    0x7bb: v7bb(0x20) = CONST 
    0x7bf: MSTORE v7bb(0x20), v7b9(0x6)
    0x7c0: v7c0(0x40) = CONST 
    0x7c4: v7c4 = SHA3 v7b4(0x0), v7c0(0x40)
    0x7c5: v7c5 = CALLER 
    0x7c8: v7c8 = AND v7b0(0xffffffffffffffffffffffffffffffffffffffff), v7c5
    0x7ca: MSTORE v7b4(0x0), v7c8
    0x7cd: MSTORE v7bb(0x20), v7c4
    0x7ce: v7ce = SHA3 v7b4(0x0), v7c0(0x40)
    0x7d0: v7d0 = SLOAD v7ce
    0x7d3: v7d3 = SUB v7d0, v27f
    0x7d5: SSTORE v7ce, v7d3
    0x7d6: v7d6(0x7e0) = CONST 
    0x7dc: v7dc(0x588) = CONST 
    0x7df: CALLPRIVATE v7dc(0x588), v27f, v27c, v277, v7d6(0x7e0)

    Begin block 0x7e0
    prev=[0x7a8], succ=[0xf66e]
    =================================
    0x7e2: v7e2(0x1) = CONST 
    0x7e9: JUMP v268(0xf66e)

    Begin block 0xf66e
    prev=[0x7e0], succ=[]
    =================================
    0xf66f: vf66f(0x40) = CONST 
    0xf671: vf671 = MLOAD vf66f(0x40)
    0xf673: vf673 = ISZERO v7e2(0x1)
    0xf674: vf674 = ISZERO vf673
    0xf676: MSTORE vf671, vf674
    0xf677: vf677(0x20) = CONST 
    0xf679: vf679 = ADD vf677(0x20), vf671
    0xf67a: vf67a(0x40) = CONST 
    0xf67c: vf67c = MLOAD vf67a(0x40)
    0xf67f: vf67f = SUB vf679, vf67c
    0xf681: RETURN vf67c, vf67f

}

function buyMultiplier()() public {
    Begin block 0x284
    prev=[], succ=[0x28b, 0x28f]
    =================================
    0x285: v285 = CALLVALUE 
    0x286: v286 = ISZERO v285
    0x287: v287(0x28f) = CONST 
    0x28a: JUMPI v287(0x28f), v286

    Begin block 0x28b
    prev=[0x284], succ=[]
    =================================
    0x28b: v28b(0x0) = CONST 
    0x28e: REVERT v28b(0x0), v28b(0x0)

    Begin block 0x28f
    prev=[0x284], succ=[0x7ea]
    =================================
    0x290: v290(0xf6a1) = CONST 
    0x293: v293(0x7ea) = CONST 
    0x296: JUMP v293(0x7ea)

    Begin block 0x7ea
    prev=[0x28f], succ=[0xf6a1]
    =================================
    0x7eb: v7eb(0xa) = CONST 
    0x7ed: v7ed = SLOAD v7eb(0xa)
    0x7ef: JUMP v290(0xf6a1)

    Begin block 0xf6a1
    prev=[0x7ea], succ=[]
    =================================
    0xf6a2: vf6a2(0x40) = CONST 
    0xf6a4: vf6a4 = MLOAD vf6a2(0x40)
    0xf6a7: MSTORE vf6a4, v7ed
    0xf6a8: vf6a8(0x20) = CONST 
    0xf6aa: vf6aa = ADD vf6a8(0x20), vf6a4
    0xf6ab: vf6ab(0x40) = CONST 
    0xf6ad: vf6ad = MLOAD vf6ab(0x40)
    0xf6b0: vf6b0 = SUB vf6aa, vf6ad
    0xf6b2: RETURN vf6ad, vf6b0

}

function decimals()() public {
    Begin block 0x297
    prev=[], succ=[0x29e, 0x2a2]
    =================================
    0x298: v298 = CALLVALUE 
    0x299: v299 = ISZERO v298
    0x29a: v29a(0x2a2) = CONST 
    0x29d: JUMPI v29a(0x2a2), v299

    Begin block 0x29e
    prev=[0x297], succ=[]
    =================================
    0x29e: v29e(0x0) = CONST 
    0x2a1: REVERT v29e(0x0), v29e(0x0)

    Begin block 0x2a2
    prev=[0x297], succ=[0x7f0]
    =================================
    0x2a3: v2a3(0x2aa) = CONST 
    0x2a6: v2a6(0x7f0) = CONST 
    0x2a9: JUMP v2a6(0x7f0)

    Begin block 0x7f0
    prev=[0x2a2], succ=[0x2aa]
    =================================
    0x7f1: v7f1(0x3) = CONST 
    0x7f3: v7f3 = SLOAD v7f1(0x3)
    0x7f4: v7f4(0xff) = CONST 
    0x7f6: v7f6 = AND v7f4(0xff), v7f3
    0x7f8: JUMP v2a3(0x2aa)

    Begin block 0x2aa
    prev=[0x7f0], succ=[]
    =================================
    0x2ab: v2ab(0x40) = CONST 
    0x2ad: v2ad = MLOAD v2ab(0x40)
    0x2ae: v2ae(0xff) = CONST 
    0x2b2: v2b2 = AND v7f6, v2ae(0xff)
    0x2b4: MSTORE v2ad, v2b2
    0x2b5: v2b5(0x20) = CONST 
    0x2b7: v2b7 = ADD v2b5(0x20), v2ad
    0x2b8: v2b8(0x40) = CONST 
    0x2ba: v2ba = MLOAD v2b8(0x40)
    0x2bd: v2bd = SUB v2b7, v2ba
    0x2bf: RETURN v2ba, v2bd

}

function burn(uint256)() public {
    Begin block 0x2c0
    prev=[], succ=[0x2c7, 0x2cb]
    =================================
    0x2c1: v2c1 = CALLVALUE 
    0x2c2: v2c2 = ISZERO v2c1
    0x2c3: v2c3(0x2cb) = CONST 
    0x2c6: JUMPI v2c3(0x2cb), v2c2

    Begin block 0x2c7
    prev=[0x2c0], succ=[]
    =================================
    0x2c7: v2c7(0x0) = CONST 
    0x2ca: REVERT v2c7(0x0), v2c7(0x0)

    Begin block 0x2cb
    prev=[0x2c0], succ=[0x7f9]
    =================================
    0x2cc: v2cc(0xf6d2) = CONST 
    0x2cf: v2cf(0x4) = CONST 
    0x2d1: v2d1 = CALLDATALOAD v2cf(0x4)
    0x2d2: v2d2(0x7f9) = CONST 
    0x2d5: JUMP v2d2(0x7f9)

    Begin block 0x7f9
    prev=[0x2cb], succ=[0x81b, 0x81f]
    =================================
    0x7fa: v7fa(0x1) = CONST 
    0x7fc: v7fc(0xa0) = CONST 
    0x7fe: v7fe(0x2) = CONST 
    0x800: v800(0x10000000000000000000000000000000000000000) = EXP v7fe(0x2), v7fc(0xa0)
    0x801: v801(0xffffffffffffffffffffffffffffffffffffffff) = SUB v800(0x10000000000000000000000000000000000000000), v7fa(0x1)
    0x802: v802 = CALLER 
    0x803: v803 = AND v802, v801(0xffffffffffffffffffffffffffffffffffffffff)
    0x804: v804(0x0) = CONST 
    0x808: MSTORE v804(0x0), v803
    0x809: v809(0x5) = CONST 
    0x80b: v80b(0x20) = CONST 
    0x80d: MSTORE v80b(0x20), v809(0x5)
    0x80e: v80e(0x40) = CONST 
    0x811: v811 = SHA3 v804(0x0), v80e(0x40)
    0x812: v812 = SLOAD v811
    0x815: v815 = LT v812, v2d1
    0x816: v816 = ISZERO v815
    0x817: v817(0x81f) = CONST 
    0x81a: JUMPI v817(0x81f), v816

    Begin block 0x81b
    prev=[0x7f9], succ=[]
    =================================
    0x81b: v81b(0x0) = CONST 
    0x81e: REVERT v81b(0x0), v81b(0x0)

    Begin block 0x81f
    prev=[0x7f9], succ=[0xf6d2]
    =================================
    0x820: v820(0x1) = CONST 
    0x822: v822(0xa0) = CONST 
    0x824: v824(0x2) = CONST 
    0x826: v826(0x10000000000000000000000000000000000000000) = EXP v824(0x2), v822(0xa0)
    0x827: v827(0xffffffffffffffffffffffffffffffffffffffff) = SUB v826(0x10000000000000000000000000000000000000000), v820(0x1)
    0x828: v828 = CALLER 
    0x829: v829 = AND v828, v827(0xffffffffffffffffffffffffffffffffffffffff)
    0x82a: v82a(0x0) = CONST 
    0x82e: MSTORE v82a(0x0), v829
    0x82f: v82f(0x5) = CONST 
    0x831: v831(0x20) = CONST 
    0x833: MSTORE v831(0x20), v82f(0x5)
    0x834: v834(0x40) = CONST 
    0x839: v839 = SHA3 v82a(0x0), v834(0x40)
    0x83b: v83b = SLOAD v839
    0x83e: v83e = SUB v83b, v2d1
    0x840: SSTORE v839, v83e
    0x841: v841(0x4) = CONST 
    0x844: v844 = SLOAD v841(0x4)
    0x847: v847 = SUB v844, v2d1
    0x849: SSTORE v841(0x4), v847
    0x84a: v84a(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x86e: v86e = MLOAD v834(0x40)
    0x871: MSTORE v86e, v2d1
    0x872: v872(0x20) = CONST 
    0x874: v874 = ADD v872(0x20), v86e
    0x875: v875(0x40) = CONST 
    0x877: v877 = MLOAD v875(0x40)
    0x87a: v87a = SUB v874, v877
    0x87c: LOG2 v877, v87a, v84a(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v829
    0x87e: v87e(0x1) = CONST 
    0x883: JUMP v2cc(0xf6d2)

    Begin block 0xf6d2
    prev=[0x81f], succ=[]
    =================================
    0xf6d3: vf6d3(0x40) = CONST 
    0xf6d5: vf6d5 = MLOAD vf6d3(0x40)
    0xf6d7: vf6d7 = ISZERO v87e(0x1)
    0xf6d8: vf6d8 = ISZERO vf6d7
    0xf6da: MSTORE vf6d5, vf6d8
    0xf6db: vf6db(0x20) = CONST 
    0xf6dd: vf6dd = ADD vf6db(0x20), vf6d5
    0xf6de: vf6de(0x40) = CONST 
    0xf6e0: vf6e0 = MLOAD vf6de(0x40)
    0xf6e3: vf6e3 = SUB vf6dd, vf6e0
    0xf6e5: RETURN vf6e0, vf6e3

}

function sellPrice()() public {
    Begin block 0x2d6
    prev=[], succ=[0x2dd, 0x2e1]
    =================================
    0x2d7: v2d7 = CALLVALUE 
    0x2d8: v2d8 = ISZERO v2d7
    0x2d9: v2d9(0x2e1) = CONST 
    0x2dc: JUMPI v2d9(0x2e1), v2d8

    Begin block 0x2dd
    prev=[0x2d6], succ=[]
    =================================
    0x2dd: v2dd(0x0) = CONST 
    0x2e0: REVERT v2dd(0x0), v2dd(0x0)

    Begin block 0x2e1
    prev=[0x2d6], succ=[0x884]
    =================================
    0x2e2: v2e2(0xf705) = CONST 
    0x2e5: v2e5(0x884) = CONST 
    0x2e8: JUMP v2e5(0x884)

    Begin block 0x884
    prev=[0x2e1], succ=[0xf705]
    =================================
    0x885: v885(0x7) = CONST 
    0x887: v887 = SLOAD v885(0x7)
    0x889: JUMP v2e2(0xf705)

    Begin block 0xf705
    prev=[0x884], succ=[]
    =================================
    0xf706: vf706(0x40) = CONST 
    0xf708: vf708 = MLOAD vf706(0x40)
    0xf70b: MSTORE vf708, v887
    0xf70c: vf70c(0x20) = CONST 
    0xf70e: vf70e = ADD vf70c(0x20), vf708
    0xf70f: vf70f(0x40) = CONST 
    0xf711: vf711 = MLOAD vf70f(0x40)
    0xf714: vf714 = SUB vf70e, vf711
    0xf716: RETURN vf711, vf714

}

function tokenTransfer(address,uint256)() public {
    Begin block 0x2e9
    prev=[], succ=[0x2f0, 0x2f4]
    =================================
    0x2ea: v2ea = CALLVALUE 
    0x2eb: v2eb = ISZERO v2ea
    0x2ec: v2ec(0x2f4) = CONST 
    0x2ef: JUMPI v2ec(0x2f4), v2eb

    Begin block 0x2f0
    prev=[0x2e9], succ=[]
    =================================
    0x2f0: v2f0(0x0) = CONST 
    0x2f3: REVERT v2f0(0x0), v2f0(0x0)

    Begin block 0x2f4
    prev=[0x2e9], succ=[0xf736]
    =================================
    0x2f5: v2f5(0xf736) = CONST 
    0x2f8: v2f8(0x1) = CONST 
    0x2fa: v2fa(0xa0) = CONST 
    0x2fc: v2fc(0x2) = CONST 
    0x2fe: v2fe(0x10000000000000000000000000000000000000000) = EXP v2fc(0x2), v2fa(0xa0)
    0x2ff: v2ff(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2fe(0x10000000000000000000000000000000000000000), v2f8(0x1)
    0x300: v300(0x4) = CONST 
    0x302: v302 = CALLDATALOAD v300(0x4)
    0x303: v303 = AND v302, v2ff(0xffffffffffffffffffffffffffffffffffffffff)
    0x304: v304(0x24) = CONST 
    0x306: v306 = CALLDATALOAD v304(0x24)
    0x307: v307(0x88a) = CONST 
    0x30a: CALLPRIVATE v307(0x88a), v306, v303, v2f5(0xf736)

    Begin block 0xf736
    prev=[0x2f4], succ=[]
    =================================
    0xf737: STOP 

}

function balanceOf(address)() public {
    Begin block 0x30d
    prev=[], succ=[0x314, 0x318]
    =================================
    0x30e: v30e = CALLVALUE 
    0x30f: v30f = ISZERO v30e
    0x310: v310(0x318) = CONST 
    0x313: JUMPI v310(0x318), v30f

    Begin block 0x314
    prev=[0x30d], succ=[]
    =================================
    0x314: v314(0x0) = CONST 
    0x317: REVERT v314(0x0), v314(0x0)

    Begin block 0x318
    prev=[0x30d], succ=[0x8b4]
    =================================
    0x319: v319(0xf757) = CONST 
    0x31c: v31c(0x1) = CONST 
    0x31e: v31e(0xa0) = CONST 
    0x320: v320(0x2) = CONST 
    0x322: v322(0x10000000000000000000000000000000000000000) = EXP v320(0x2), v31e(0xa0)
    0x323: v323(0xffffffffffffffffffffffffffffffffffffffff) = SUB v322(0x10000000000000000000000000000000000000000), v31c(0x1)
    0x324: v324(0x4) = CONST 
    0x326: v326 = CALLDATALOAD v324(0x4)
    0x327: v327 = AND v326, v323(0xffffffffffffffffffffffffffffffffffffffff)
    0x328: v328(0x8b4) = CONST 
    0x32b: JUMP v328(0x8b4)

    Begin block 0x8b4
    prev=[0x318], succ=[0xf757]
    =================================
    0x8b5: v8b5(0x5) = CONST 
    0x8b7: v8b7(0x20) = CONST 
    0x8b9: MSTORE v8b7(0x20), v8b5(0x5)
    0x8ba: v8ba(0x0) = CONST 
    0x8be: MSTORE v8ba(0x0), v327
    0x8bf: v8bf(0x40) = CONST 
    0x8c2: v8c2 = SHA3 v8ba(0x0), v8bf(0x40)
    0x8c3: v8c3 = SLOAD v8c2
    0x8c5: JUMP v319(0xf757)

    Begin block 0xf757
    prev=[0x8b4], succ=[]
    =================================
    0xf758: vf758(0x40) = CONST 
    0xf75a: vf75a = MLOAD vf758(0x40)
    0xf75d: MSTORE vf75a, v8c3
    0xf75e: vf75e(0x20) = CONST 
    0xf760: vf760 = ADD vf75e(0x20), vf75a
    0xf761: vf761(0x40) = CONST 
    0xf763: vf763 = MLOAD vf761(0x40)
    0xf766: vf766 = SUB vf760, vf763
    0xf768: RETURN vf763, vf766

}

function burnFrom(address,uint256)() public {
    Begin block 0x32c
    prev=[], succ=[0x333, 0x337]
    =================================
    0x32d: v32d = CALLVALUE 
    0x32e: v32e = ISZERO v32d
    0x32f: v32f(0x337) = CONST 
    0x332: JUMPI v32f(0x337), v32e

    Begin block 0x333
    prev=[0x32c], succ=[]
    =================================
    0x333: v333(0x0) = CONST 
    0x336: REVERT v333(0x0), v333(0x0)

    Begin block 0x337
    prev=[0x32c], succ=[0x8c6]
    =================================
    0x338: v338(0xf788) = CONST 
    0x33b: v33b(0x1) = CONST 
    0x33d: v33d(0xa0) = CONST 
    0x33f: v33f(0x2) = CONST 
    0x341: v341(0x10000000000000000000000000000000000000000) = EXP v33f(0x2), v33d(0xa0)
    0x342: v342(0xffffffffffffffffffffffffffffffffffffffff) = SUB v341(0x10000000000000000000000000000000000000000), v33b(0x1)
    0x343: v343(0x4) = CONST 
    0x345: v345 = CALLDATALOAD v343(0x4)
    0x346: v346 = AND v345, v342(0xffffffffffffffffffffffffffffffffffffffff)
    0x347: v347(0x24) = CONST 
    0x349: v349 = CALLDATALOAD v347(0x24)
    0x34a: v34a(0x8c6) = CONST 
    0x34d: JUMP v34a(0x8c6)

    Begin block 0x8c6
    prev=[0x337], succ=[0x8e8, 0x8ec]
    =================================
    0x8c7: v8c7(0x1) = CONST 
    0x8c9: v8c9(0xa0) = CONST 
    0x8cb: v8cb(0x2) = CONST 
    0x8cd: v8cd(0x10000000000000000000000000000000000000000) = EXP v8cb(0x2), v8c9(0xa0)
    0x8ce: v8ce(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8cd(0x10000000000000000000000000000000000000000), v8c7(0x1)
    0x8d0: v8d0 = AND v346, v8ce(0xffffffffffffffffffffffffffffffffffffffff)
    0x8d1: v8d1(0x0) = CONST 
    0x8d5: MSTORE v8d1(0x0), v8d0
    0x8d6: v8d6(0x5) = CONST 
    0x8d8: v8d8(0x20) = CONST 
    0x8da: MSTORE v8d8(0x20), v8d6(0x5)
    0x8db: v8db(0x40) = CONST 
    0x8de: v8de = SHA3 v8d1(0x0), v8db(0x40)
    0x8df: v8df = SLOAD v8de
    0x8e2: v8e2 = LT v8df, v349
    0x8e3: v8e3 = ISZERO v8e2
    0x8e4: v8e4(0x8ec) = CONST 
    0x8e7: JUMPI v8e4(0x8ec), v8e3

    Begin block 0x8e8
    prev=[0x8c6], succ=[]
    =================================
    0x8e8: v8e8(0x0) = CONST 
    0x8eb: REVERT v8e8(0x0), v8e8(0x0)

    Begin block 0x8ec
    prev=[0x8c6], succ=[0x91b, 0x91f]
    =================================
    0x8ed: v8ed(0x1) = CONST 
    0x8ef: v8ef(0xa0) = CONST 
    0x8f1: v8f1(0x2) = CONST 
    0x8f3: v8f3(0x10000000000000000000000000000000000000000) = EXP v8f1(0x2), v8ef(0xa0)
    0x8f4: v8f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8f3(0x10000000000000000000000000000000000000000), v8ed(0x1)
    0x8f7: v8f7 = AND v346, v8f4(0xffffffffffffffffffffffffffffffffffffffff)
    0x8f8: v8f8(0x0) = CONST 
    0x8fc: MSTORE v8f8(0x0), v8f7
    0x8fd: v8fd(0x6) = CONST 
    0x8ff: v8ff(0x20) = CONST 
    0x903: MSTORE v8ff(0x20), v8fd(0x6)
    0x904: v904(0x40) = CONST 
    0x908: v908 = SHA3 v8f8(0x0), v904(0x40)
    0x909: v909 = CALLER 
    0x90c: v90c = AND v8f4(0xffffffffffffffffffffffffffffffffffffffff), v909
    0x90e: MSTORE v8f8(0x0), v90c
    0x911: MSTORE v8ff(0x20), v908
    0x912: v912 = SHA3 v8f8(0x0), v904(0x40)
    0x913: v913 = SLOAD v912
    0x915: v915 = GT v349, v913
    0x916: v916 = ISZERO v915
    0x917: v917(0x91f) = CONST 
    0x91a: JUMPI v917(0x91f), v916

    Begin block 0x91b
    prev=[0x8ec], succ=[]
    =================================
    0x91b: v91b(0x0) = CONST 
    0x91e: REVERT v91b(0x0), v91b(0x0)

    Begin block 0x91f
    prev=[0x8ec], succ=[0xf788]
    =================================
    0x920: v920(0x1) = CONST 
    0x922: v922(0xa0) = CONST 
    0x924: v924(0x2) = CONST 
    0x926: v926(0x10000000000000000000000000000000000000000) = EXP v924(0x2), v922(0xa0)
    0x927: v927(0xffffffffffffffffffffffffffffffffffffffff) = SUB v926(0x10000000000000000000000000000000000000000), v920(0x1)
    0x92a: v92a = AND v346, v927(0xffffffffffffffffffffffffffffffffffffffff)
    0x92b: v92b(0x0) = CONST 
    0x92f: MSTORE v92b(0x0), v92a
    0x930: v930(0x5) = CONST 
    0x932: v932(0x20) = CONST 
    0x936: MSTORE v932(0x20), v930(0x5)
    0x937: v937(0x40) = CONST 
    0x93b: v93b = SHA3 v92b(0x0), v937(0x40)
    0x93d: v93d = SLOAD v93b
    0x940: v940 = SUB v93d, v349
    0x942: SSTORE v93b, v940
    0x943: v943(0x6) = CONST 
    0x946: MSTORE v932(0x20), v943(0x6)
    0x949: v949 = SHA3 v92b(0x0), v937(0x40)
    0x94a: v94a = CALLER 
    0x94d: v94d = AND v927(0xffffffffffffffffffffffffffffffffffffffff), v94a
    0x94f: MSTORE v92b(0x0), v94d
    0x952: MSTORE v932(0x20), v949
    0x955: v955 = SHA3 v92b(0x0), v937(0x40)
    0x957: v957 = SLOAD v955
    0x95a: v95a = SUB v957, v349
    0x95c: SSTORE v955, v95a
    0x95d: v95d(0x4) = CONST 
    0x960: v960 = SLOAD v95d(0x4)
    0x963: v963 = SUB v960, v349
    0x965: SSTORE v95d(0x4), v963
    0x967: v967(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x98b: v98b = MLOAD v937(0x40)
    0x98e: MSTORE v98b, v349
    0x98f: v98f(0x20) = CONST 
    0x991: v991 = ADD v98f(0x20), v98b
    0x992: v992(0x40) = CONST 
    0x994: v994 = MLOAD v992(0x40)
    0x997: v997 = SUB v991, v994
    0x999: LOG2 v994, v997, v967(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v92a
    0x99b: v99b(0x1) = CONST 
    0x9a1: JUMP v338(0xf788)

    Begin block 0xf788
    prev=[0x91f], succ=[]
    =================================
    0xf789: vf789(0x40) = CONST 
    0xf78b: vf78b = MLOAD vf789(0x40)
    0xf78d: vf78d = ISZERO v99b(0x1)
    0xf78e: vf78e = ISZERO vf78d
    0xf790: MSTORE vf78b, vf78e
    0xf791: vf791(0x20) = CONST 
    0xf793: vf793 = ADD vf791(0x20), vf78b
    0xf794: vf794(0x40) = CONST 
    0xf796: vf796 = MLOAD vf794(0x40)
    0xf799: vf799 = SUB vf793, vf796
    0xf79b: RETURN vf796, vf799

}

function buyPrice()() public {
    Begin block 0x34e
    prev=[], succ=[0x355, 0x359]
    =================================
    0x34f: v34f = CALLVALUE 
    0x350: v350 = ISZERO v34f
    0x351: v351(0x359) = CONST 
    0x354: JUMPI v351(0x359), v350

    Begin block 0x355
    prev=[0x34e], succ=[]
    =================================
    0x355: v355(0x0) = CONST 
    0x358: REVERT v355(0x0), v355(0x0)

    Begin block 0x359
    prev=[0x34e], succ=[0x9a2]
    =================================
    0x35a: v35a(0xf7bb) = CONST 
    0x35d: v35d(0x9a2) = CONST 
    0x360: JUMP v35d(0x9a2)

    Begin block 0x9a2
    prev=[0x359], succ=[0xf7bb]
    =================================
    0x9a3: v9a3(0x9) = CONST 
    0x9a5: v9a5 = SLOAD v9a3(0x9)
    0x9a7: JUMP v35a(0xf7bb)

    Begin block 0xf7bb
    prev=[0x9a2], succ=[]
    =================================
    0xf7bc: vf7bc(0x40) = CONST 
    0xf7be: vf7be = MLOAD vf7bc(0x40)
    0xf7c1: MSTORE vf7be, v9a5
    0xf7c2: vf7c2(0x20) = CONST 
    0xf7c4: vf7c4 = ADD vf7c2(0x20), vf7be
    0xf7c5: vf7c5(0x40) = CONST 
    0xf7c7: vf7c7 = MLOAD vf7c5(0x40)
    0xf7ca: vf7ca = SUB vf7c4, vf7c7
    0xf7cc: RETURN vf7c7, vf7ca

}

function genericTransfer(address,uint256,bytes)() public {
    Begin block 0x361
    prev=[], succ=[0x368, 0x36c]
    =================================
    0x362: v362 = CALLVALUE 
    0x363: v363 = ISZERO v362
    0x364: v364(0x36c) = CONST 
    0x367: JUMPI v364(0x36c), v363

    Begin block 0x368
    prev=[0x361], succ=[]
    =================================
    0x368: v368(0x0) = CONST 
    0x36b: REVERT v368(0x0), v368(0x0)

    Begin block 0x36c
    prev=[0x361], succ=[0xf7ec]
    =================================
    0x36d: v36d(0xf7ec) = CONST 
    0x370: v370(0x4) = CONST 
    0x373: v373 = CALLDATALOAD v370(0x4)
    0x374: v374(0x1) = CONST 
    0x376: v376(0xa0) = CONST 
    0x378: v378(0x2) = CONST 
    0x37a: v37a(0x10000000000000000000000000000000000000000) = EXP v378(0x2), v376(0xa0)
    0x37b: v37b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v37a(0x10000000000000000000000000000000000000000), v374(0x1)
    0x37c: v37c = AND v37b(0xffffffffffffffffffffffffffffffffffffffff), v373
    0x37e: v37e(0x24) = CONST 
    0x381: v381 = CALLDATALOAD v37e(0x24)
    0x384: v384(0x64) = CONST 
    0x387: v387(0x44) = CONST 
    0x389: v389 = CALLDATALOAD v387(0x44)
    0x38c: v38c = ADD v389, v37e(0x24)
    0x38f: v38f = ADD v370(0x4), v389
    0x390: v390 = CALLDATALOAD v38f
    0x392: v392(0x20) = CONST 
    0x394: v394(0x1f) = CONST 
    0x397: v397 = ADD v390, v394(0x1f)
    0x39a: v39a = DIV v397, v392(0x20)
    0x39c: v39c = MUL v392(0x20), v39a
    0x39d: v39d = ADD v39c, v392(0x20)
    0x39e: v39e(0x40) = CONST 
    0x3a0: v3a0 = MLOAD v39e(0x40)
    0x3a3: v3a3 = ADD v3a0, v39d
    0x3a4: v3a4(0x40) = CONST 
    0x3a6: MSTORE v3a4(0x40), v3a3
    0x3a9: MSTORE v3a0, v390
    0x3ad: v3ad(0x20) = CONST 
    0x3b0: v3b0 = ADD v3a0, v3ad(0x20)
    0x3b6: CALLDATACOPY v3b0, v38c, v390
    0x3bb: v3bb(0x9a8) = CONST 
    0x3c5: CALLPRIVATE v3bb(0x9a8), v3a0, v381, v37c, v36d(0xf7ec)

    Begin block 0xf7ec
    prev=[0x36c], succ=[]
    =================================
    0xf7ed: STOP 

}

function owner()() public {
    Begin block 0x3c6
    prev=[], succ=[0x3cd, 0x3d1]
    =================================
    0x3c7: v3c7 = CALLVALUE 
    0x3c8: v3c8 = ISZERO v3c7
    0x3c9: v3c9(0x3d1) = CONST 
    0x3cc: JUMPI v3c9(0x3d1), v3c8

    Begin block 0x3cd
    prev=[0x3c6], succ=[]
    =================================
    0x3cd: v3cd(0x0) = CONST 
    0x3d0: REVERT v3cd(0x0), v3cd(0x0)

    Begin block 0x3d1
    prev=[0x3c6], succ=[0xa4f]
    =================================
    0x3d2: v3d2(0x3d9) = CONST 
    0x3d5: v3d5(0xa4f) = CONST 
    0x3d8: JUMP v3d5(0xa4f)

    Begin block 0xa4f
    prev=[0x3d1], succ=[0x3d9]
    =================================
    0xa50: va50(0x0) = CONST 
    0xa52: va52 = SLOAD va50(0x0)
    0xa53: va53(0x1) = CONST 
    0xa55: va55(0xa0) = CONST 
    0xa57: va57(0x2) = CONST 
    0xa59: va59(0x10000000000000000000000000000000000000000) = EXP va57(0x2), va55(0xa0)
    0xa5a: va5a(0xffffffffffffffffffffffffffffffffffffffff) = SUB va59(0x10000000000000000000000000000000000000000), va53(0x1)
    0xa5b: va5b = AND va5a(0xffffffffffffffffffffffffffffffffffffffff), va52
    0xa5d: JUMP v3d2(0x3d9)

    Begin block 0x3d9
    prev=[0xa4f], succ=[]
    =================================
    0x3da: v3da(0x40) = CONST 
    0x3dc: v3dc = MLOAD v3da(0x40)
    0x3dd: v3dd(0x1) = CONST 
    0x3df: v3df(0xa0) = CONST 
    0x3e1: v3e1(0x2) = CONST 
    0x3e3: v3e3(0x10000000000000000000000000000000000000000) = EXP v3e1(0x2), v3df(0xa0)
    0x3e4: v3e4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3e3(0x10000000000000000000000000000000000000000), v3dd(0x1)
    0x3e7: v3e7 = AND va5b, v3e4(0xffffffffffffffffffffffffffffffffffffffff)
    0x3e9: MSTORE v3dc, v3e7
    0x3ea: v3ea(0x20) = CONST 
    0x3ec: v3ec = ADD v3ea(0x20), v3dc
    0x3ed: v3ed(0x40) = CONST 
    0x3ef: v3ef = MLOAD v3ed(0x40)
    0x3f2: v3f2 = SUB v3ec, v3ef
    0x3f4: RETURN v3ef, v3f2

}

function symbol()() public {
    Begin block 0x3f5
    prev=[], succ=[0x3fc, 0x400]
    =================================
    0x3f6: v3f6 = CALLVALUE 
    0x3f7: v3f7 = ISZERO v3f6
    0x3f8: v3f8(0x400) = CONST 
    0x3fb: JUMPI v3f8(0x400), v3f7

    Begin block 0x3fc
    prev=[0x3f5], succ=[]
    =================================
    0x3fc: v3fc(0x0) = CONST 
    0x3ff: REVERT v3fc(0x0), v3fc(0x0)

    Begin block 0x400
    prev=[0x3f5], succ=[0xf80d]
    =================================
    0x401: v401(0xf80d) = CONST 
    0x404: v404(0xa5e) = CONST 
    0x407: v407_0, v407_1 = CALLPRIVATE v404(0xa5e), v401(0xf80d)

    Begin block 0xf80d
    prev=[0x400], succ=[0x1ae0x3f5]
    =================================
    0xf80e: vf80e(0x40) = CONST 
    0xf810: vf810 = MLOAD vf80e(0x40)
    0xf811: vf811(0x20) = CONST 
    0xf815: MSTORE vf810, vf811(0x20)
    0xf819: vf819 = ADD vf810, vf811(0x20)
    0xf81d: vf81d = MLOAD v407_0
    0xf81f: MSTORE vf819, vf81d
    0xf820: vf820(0x20) = CONST 
    0xf822: vf822 = ADD vf820(0x20), vf819
    0xf826: vf826 = MLOAD v407_0
    0xf828: vf828(0x20) = CONST 
    0xf82a: vf82a = ADD vf828(0x20), v407_0
    0xf82f: vf82f(0x0) = CONST 
    0x1137f: v1137f(0x1ae) = CONST 
    0x1139f: JUMP v1137f(0x1ae)

    Begin block 0x1ae0x3f5
    prev=[0xf80d, 0x1b70x3f5], succ=[0x1c60x3f5, 0x1b70x3f5]
    =================================
    0x1ae0x3f5_0x0: v1ae3f5_0 = PHI vf82f(0x0), v3f51c1
    0x1b10x3f5: v3f51b1 = LT v1ae3f5_0, vf826
    0x1b20x3f5: v3f51b2 = ISZERO v3f51b1
    0x1b30x3f5: v3f51b3(0x1c6) = CONST 
    0x1b60x3f5: JUMPI v3f51b3(0x1c6), v3f51b2

    Begin block 0x1c60x3f5
    prev=[0x1ae0x3f5], succ=[0x1f30x3f5, 0x1da0x3f5]
    =================================
    0x1cf0x3f5: v3f51cf = ADD vf826, vf822
    0x1d10x3f5: v3f51d1(0x1f) = CONST 
    0x1d30x3f5: v3f51d3 = AND v3f51d1(0x1f), vf826
    0x1d50x3f5: v3f51d5 = ISZERO v3f51d3
    0x1d60x3f5: v3f51d6(0x1f3) = CONST 
    0x1d90x3f5: JUMPI v3f51d6(0x1f3), v3f51d5

    Begin block 0x1f30x3f5
    prev=[0x1c60x3f5, 0x1da0x3f5], succ=[]
    =================================
    0x1f30x3f5_0x1: v1f33f5_1 = PHI v3f51f0, v3f51cf
    0x1f90x3f5: v3f51f9(0x40) = CONST 
    0x1fb0x3f5: v3f51fb = MLOAD v3f51f9(0x40)
    0x1fe0x3f5: v3f51fe = SUB v1f33f5_1, v3f51fb
    0x2000x3f5: RETURN v3f51fb, v3f51fe

    Begin block 0x1da0x3f5
    prev=[0x1c60x3f5], succ=[0x1f30x3f5]
    =================================
    0x1dc0x3f5: v3f51dc = SUB v3f51cf, v3f51d3
    0x1de0x3f5: v3f51de = MLOAD v3f51dc
    0x1df0x3f5: v3f51df(0x1) = CONST 
    0x1e20x3f5: v3f51e2(0x20) = CONST 
    0x1e40x3f5: v3f51e4 = SUB v3f51e2(0x20), v3f51d3
    0x1e50x3f5: v3f51e5(0x100) = CONST 
    0x1e80x3f5: v3f51e8 = EXP v3f51e5(0x100), v3f51e4
    0x1e90x3f5: v3f51e9 = SUB v3f51e8, v3f51df(0x1)
    0x1ea0x3f5: v3f51ea = NOT v3f51e9
    0x1eb0x3f5: v3f51eb = AND v3f51ea, v3f51de
    0x1ed0x3f5: MSTORE v3f51dc, v3f51eb
    0x1ee0x3f5: v3f51ee(0x20) = CONST 
    0x1f00x3f5: v3f51f0 = ADD v3f51ee(0x20), v3f51dc
    0x26fc0x3f5: v3f526fc(0x1f3) = CONST 
    0x271c0x3f5: JUMP v3f526fc(0x1f3)

    Begin block 0x1b70x3f5
    prev=[0x1ae0x3f5], succ=[0x1ae0x3f5]
    =================================
    0x1b70x3f5_0x0: v1b73f5_0 = PHI vf82f(0x0), v3f51c1
    0x1b90x3f5: v3f51b9 = ADD vf82a, v1b73f5_0
    0x1ba0x3f5: v3f51ba = MLOAD v3f51b9
    0x1bd0x3f5: v3f51bd = ADD v1b73f5_0, vf822
    0x1be0x3f5: MSTORE v3f51bd, v3f51ba
    0x1bf0x3f5: v3f51bf(0x20) = CONST 
    0x1c10x3f5: v3f51c1 = ADD v3f51bf(0x20), v1b73f5_0
    0x1c20x3f5: v3f51c2(0x1ae) = CONST 
    0x1c50x3f5: JUMP v3f51c2(0x1ae)

}

function etherTransfer(address,uint256)() public {
    Begin block 0x408
    prev=[], succ=[0x40f, 0x413]
    =================================
    0x409: v409 = CALLVALUE 
    0x40a: v40a = ISZERO v409
    0x40b: v40b(0x413) = CONST 
    0x40e: JUMPI v40b(0x413), v40a

    Begin block 0x40f
    prev=[0x408], succ=[]
    =================================
    0x40f: v40f(0x0) = CONST 
    0x412: REVERT v40f(0x0), v40f(0x0)

    Begin block 0x413
    prev=[0x408], succ=[0x113bf]
    =================================
    0x414: v414(0x113bf) = CONST 
    0x417: v417(0x1) = CONST 
    0x419: v419(0xa0) = CONST 
    0x41b: v41b(0x2) = CONST 
    0x41d: v41d(0x10000000000000000000000000000000000000000) = EXP v41b(0x2), v419(0xa0)
    0x41e: v41e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v41d(0x10000000000000000000000000000000000000000), v417(0x1)
    0x41f: v41f(0x4) = CONST 
    0x421: v421 = CALLDATALOAD v41f(0x4)
    0x422: v422 = AND v421, v41e(0xffffffffffffffffffffffffffffffffffffffff)
    0x423: v423(0x24) = CONST 
    0x425: v425 = CALLDATALOAD v423(0x24)
    0x426: v426(0xac9) = CONST 
    0x429: CALLPRIVATE v426(0xac9), v425, v422, v414(0x113bf)

    Begin block 0x113bf
    prev=[0x413], succ=[]
    =================================
    0x113c0: STOP 

}

function buy()() public {
    Begin block 0x42a
    prev=[], succ=[0x113e0]
    =================================
    0x42b: v42b(0x113e0) = CONST 
    0x42e: v42e(0xb15) = CONST 
    0x431: CALLPRIVATE v42e(0xb15), v42b(0x113e0)

    Begin block 0x113e0
    prev=[0x42a], succ=[]
    =================================
    0x113e1: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x432
    prev=[], succ=[0x439, 0x43d]
    =================================
    0x433: v433 = CALLVALUE 
    0x434: v434 = ISZERO v433
    0x435: v435(0x43d) = CONST 
    0x438: JUMPI v435(0x43d), v434

    Begin block 0x439
    prev=[0x432], succ=[]
    =================================
    0x439: v439(0x0) = CONST 
    0x43c: REVERT v439(0x0), v439(0x0)

    Begin block 0x43d
    prev=[0x432], succ=[0x11401]
    =================================
    0x43e: v43e(0x11401) = CONST 
    0x441: v441(0x1) = CONST 
    0x443: v443(0xa0) = CONST 
    0x445: v445(0x2) = CONST 
    0x447: v447(0x10000000000000000000000000000000000000000) = EXP v445(0x2), v443(0xa0)
    0x448: v448(0xffffffffffffffffffffffffffffffffffffffff) = SUB v447(0x10000000000000000000000000000000000000000), v441(0x1)
    0x449: v449(0x4) = CONST 
    0x44b: v44b = CALLDATALOAD v449(0x4)
    0x44c: v44c = AND v44b, v448(0xffffffffffffffffffffffffffffffffffffffff)
    0x44d: v44d(0x24) = CONST 
    0x44f: v44f = CALLDATALOAD v44d(0x24)
    0x450: v450(0xb49) = CONST 
    0x453: CALLPRIVATE v450(0xb49), v44f, v44c, v43e(0x11401)

    Begin block 0x11401
    prev=[0x43d], succ=[]
    =================================
    0x11402: STOP 

}

function frozenAccount(address)() public {
    Begin block 0x454
    prev=[], succ=[0x45b, 0x45f]
    =================================
    0x455: v455 = CALLVALUE 
    0x456: v456 = ISZERO v455
    0x457: v457(0x45f) = CONST 
    0x45a: JUMPI v457(0x45f), v456

    Begin block 0x45b
    prev=[0x454], succ=[]
    =================================
    0x45b: v45b(0x0) = CONST 
    0x45e: REVERT v45b(0x0), v45b(0x0)

    Begin block 0x45f
    prev=[0x454], succ=[0xb54]
    =================================
    0x460: v460(0x11422) = CONST 
    0x463: v463(0x1) = CONST 
    0x465: v465(0xa0) = CONST 
    0x467: v467(0x2) = CONST 
    0x469: v469(0x10000000000000000000000000000000000000000) = EXP v467(0x2), v465(0xa0)
    0x46a: v46a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v469(0x10000000000000000000000000000000000000000), v463(0x1)
    0x46b: v46b(0x4) = CONST 
    0x46d: v46d = CALLDATALOAD v46b(0x4)
    0x46e: v46e = AND v46d, v46a(0xffffffffffffffffffffffffffffffffffffffff)
    0x46f: v46f(0xb54) = CONST 
    0x472: JUMP v46f(0xb54)

    Begin block 0xb54
    prev=[0x45f], succ=[0x11422]
    =================================
    0xb55: vb55(0xb) = CONST 
    0xb57: vb57(0x20) = CONST 
    0xb59: MSTORE vb57(0x20), vb55(0xb)
    0xb5a: vb5a(0x0) = CONST 
    0xb5e: MSTORE vb5a(0x0), v46e
    0xb5f: vb5f(0x40) = CONST 
    0xb62: vb62 = SHA3 vb5a(0x0), vb5f(0x40)
    0xb63: vb63 = SLOAD vb62
    0xb64: vb64(0xff) = CONST 
    0xb66: vb66 = AND vb64(0xff), vb63
    0xb68: JUMP v460(0x11422)

    Begin block 0x11422
    prev=[0xb54], succ=[]
    =================================
    0x11423: v11423(0x40) = CONST 
    0x11425: v11425 = MLOAD v11423(0x40)
    0x11427: v11427 = ISZERO vb66
    0x11428: v11428 = ISZERO v11427
    0x1142a: MSTORE v11425, v11428
    0x1142b: v1142b(0x20) = CONST 
    0x1142d: v1142d = ADD v1142b(0x20), v11425
    0x1142e: v1142e(0x40) = CONST 
    0x11430: v11430 = MLOAD v1142e(0x40)
    0x11433: v11433 = SUB v1142d, v11430
    0x11435: RETURN v11430, v11433

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x473
    prev=[], succ=[0x47a, 0x47e]
    =================================
    0x474: v474 = CALLVALUE 
    0x475: v475 = ISZERO v474
    0x476: v476(0x47e) = CONST 
    0x479: JUMPI v476(0x47e), v475

    Begin block 0x47a
    prev=[0x473], succ=[]
    =================================
    0x47a: v47a(0x0) = CONST 
    0x47d: REVERT v47a(0x0), v47a(0x0)

    Begin block 0x47e
    prev=[0x473], succ=[0x11455]
    =================================
    0x47f: v47f(0x11455) = CONST 
    0x482: v482(0x4) = CONST 
    0x485: v485 = CALLDATALOAD v482(0x4)
    0x486: v486(0x1) = CONST 
    0x488: v488(0xa0) = CONST 
    0x48a: v48a(0x2) = CONST 
    0x48c: v48c(0x10000000000000000000000000000000000000000) = EXP v48a(0x2), v488(0xa0)
    0x48d: v48d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v48c(0x10000000000000000000000000000000000000000), v486(0x1)
    0x48e: v48e = AND v48d(0xffffffffffffffffffffffffffffffffffffffff), v485
    0x490: v490(0x24) = CONST 
    0x493: v493 = CALLDATALOAD v490(0x24)
    0x496: v496(0x64) = CONST 
    0x499: v499(0x44) = CONST 
    0x49b: v49b = CALLDATALOAD v499(0x44)
    0x49e: v49e = ADD v49b, v490(0x24)
    0x4a1: v4a1 = ADD v482(0x4), v49b
    0x4a2: v4a2 = CALLDATALOAD v4a1
    0x4a4: v4a4(0x20) = CONST 
    0x4a6: v4a6(0x1f) = CONST 
    0x4a9: v4a9 = ADD v4a2, v4a6(0x1f)
    0x4ac: v4ac = DIV v4a9, v4a4(0x20)
    0x4ae: v4ae = MUL v4a4(0x20), v4ac
    0x4af: v4af = ADD v4ae, v4a4(0x20)
    0x4b0: v4b0(0x40) = CONST 
    0x4b2: v4b2 = MLOAD v4b0(0x40)
    0x4b5: v4b5 = ADD v4b2, v4af
    0x4b6: v4b6(0x40) = CONST 
    0x4b8: MSTORE v4b6(0x40), v4b5
    0x4bb: MSTORE v4b2, v4a2
    0x4bf: v4bf(0x20) = CONST 
    0x4c2: v4c2 = ADD v4b2, v4bf(0x20)
    0x4c8: CALLDATACOPY v4c2, v49e, v4a2
    0x4cd: v4cd(0xb69) = CONST 
    0x4d7: v4d7_0 = CALLPRIVATE v4cd(0xb69), v4b2, v493, v48e, v47f(0x11455)

    Begin block 0x11455
    prev=[0x47e], succ=[]
    =================================
    0x11456: v11456(0x40) = CONST 
    0x11458: v11458 = MLOAD v11456(0x40)
    0x1145a: v1145a = ISZERO v4d7_0
    0x1145b: v1145b = ISZERO v1145a
    0x1145d: MSTORE v11458, v1145b
    0x1145e: v1145e(0x20) = CONST 
    0x11460: v11460 = ADD v1145e(0x20), v11458
    0x11461: v11461(0x40) = CONST 
    0x11463: v11463 = MLOAD v11461(0x40)
    0x11466: v11466 = SUB v11460, v11463
    0x11468: RETURN v11463, v11466

}

function setPrices(uint256,uint256,uint256,uint256)() public {
    Begin block 0x4d8
    prev=[], succ=[0x4df, 0x4e3]
    =================================
    0x4d9: v4d9 = CALLVALUE 
    0x4da: v4da = ISZERO v4d9
    0x4db: v4db(0x4e3) = CONST 
    0x4de: JUMPI v4db(0x4e3), v4da

    Begin block 0x4df
    prev=[0x4d8], succ=[]
    =================================
    0x4df: v4df(0x0) = CONST 
    0x4e2: REVERT v4df(0x0), v4df(0x0)

    Begin block 0x4e3
    prev=[0x4d8], succ=[0xc9b]
    =================================
    0x4e4: v4e4(0x11488) = CONST 
    0x4e7: v4e7(0x4) = CONST 
    0x4e9: v4e9 = CALLDATALOAD v4e7(0x4)
    0x4ea: v4ea(0x24) = CONST 
    0x4ec: v4ec = CALLDATALOAD v4ea(0x24)
    0x4ed: v4ed(0x44) = CONST 
    0x4ef: v4ef = CALLDATALOAD v4ed(0x44)
    0x4f0: v4f0(0x64) = CONST 
    0x4f2: v4f2 = CALLDATALOAD v4f0(0x64)
    0x4f3: v4f3(0xc9b) = CONST 
    0x4f6: JUMP v4f3(0xc9b)

    Begin block 0xc9b
    prev=[0x4e3], succ=[0xcb2, 0xcb6]
    =================================
    0xc9c: vc9c(0x0) = CONST 
    0xc9e: vc9e = SLOAD vc9c(0x0)
    0xc9f: vc9f = CALLER 
    0xca0: vca0(0x1) = CONST 
    0xca2: vca2(0xa0) = CONST 
    0xca4: vca4(0x2) = CONST 
    0xca6: vca6(0x10000000000000000000000000000000000000000) = EXP vca4(0x2), vca2(0xa0)
    0xca7: vca7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vca6(0x10000000000000000000000000000000000000000), vca0(0x1)
    0xcaa: vcaa = AND vca7(0xffffffffffffffffffffffffffffffffffffffff), vc9f
    0xcac: vcac = AND vc9e, vca7(0xffffffffffffffffffffffffffffffffffffffff)
    0xcad: vcad = EQ vcac, vcaa
    0xcae: vcae(0xcb6) = CONST 
    0xcb1: JUMPI vcae(0xcb6), vcad

    Begin block 0xcb2
    prev=[0xc9b], succ=[]
    =================================
    0xcb2: vcb2(0x0) = CONST 
    0xcb5: REVERT vcb2(0x0), vcb2(0x0)

    Begin block 0xcb6
    prev=[0xc9b], succ=[0x11488]
    =================================
    0xcb7: vcb7(0x7) = CONST 
    0xcbc: SSTORE vcb7(0x7), v4e9
    0xcbd: vcbd(0x8) = CONST 
    0xcc2: SSTORE vcbd(0x8), v4ec
    0xcc3: vcc3(0x9) = CONST 
    0xcc5: SSTORE vcc3(0x9), v4ef
    0xcc6: vcc6(0xa) = CONST 
    0xcc8: SSTORE vcc6(0xa), v4f2
    0xcc9: JUMP v4e4(0x11488)

    Begin block 0x11488
    prev=[0xcb6], succ=[]
    =================================
    0x11489: STOP 

}

function allowance(address,address)() public {
    Begin block 0x4f7
    prev=[], succ=[0x4fe, 0x502]
    =================================
    0x4f8: v4f8 = CALLVALUE 
    0x4f9: v4f9 = ISZERO v4f8
    0x4fa: v4fa(0x502) = CONST 
    0x4fd: JUMPI v4fa(0x502), v4f9

    Begin block 0x4fe
    prev=[0x4f7], succ=[]
    =================================
    0x4fe: v4fe(0x0) = CONST 
    0x501: REVERT v4fe(0x0), v4fe(0x0)

    Begin block 0x502
    prev=[0x4f7], succ=[0xcca]
    =================================
    0x503: v503(0x114a9) = CONST 
    0x506: v506(0x1) = CONST 
    0x508: v508(0xa0) = CONST 
    0x50a: v50a(0x2) = CONST 
    0x50c: v50c(0x10000000000000000000000000000000000000000) = EXP v50a(0x2), v508(0xa0)
    0x50d: v50d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v50c(0x10000000000000000000000000000000000000000), v506(0x1)
    0x50e: v50e(0x4) = CONST 
    0x510: v510 = CALLDATALOAD v50e(0x4)
    0x512: v512 = AND v50d(0xffffffffffffffffffffffffffffffffffffffff), v510
    0x514: v514(0x24) = CONST 
    0x516: v516 = CALLDATALOAD v514(0x24)
    0x517: v517 = AND v516, v50d(0xffffffffffffffffffffffffffffffffffffffff)
    0x518: v518(0xcca) = CONST 
    0x51b: JUMP v518(0xcca)

    Begin block 0xcca
    prev=[0x502], succ=[0x114a9]
    =================================
    0xccb: vccb(0x6) = CONST 
    0xccd: vccd(0x20) = CONST 
    0xcd1: MSTORE vccd(0x20), vccb(0x6)
    0xcd2: vcd2(0x0) = CONST 
    0xcd6: MSTORE vcd2(0x0), v512
    0xcd7: vcd7(0x40) = CONST 
    0xcdb: vcdb = SHA3 vcd2(0x0), vcd7(0x40)
    0xcde: MSTORE vccd(0x20), vcdb
    0xce1: MSTORE vcd2(0x0), v517
    0xce3: vce3 = SHA3 vcd2(0x0), vcd7(0x40)
    0xce4: vce4 = SLOAD vce3
    0xce6: JUMP v503(0x114a9)

    Begin block 0x114a9
    prev=[0xcca], succ=[]
    =================================
    0x114aa: v114aa(0x40) = CONST 
    0x114ac: v114ac = MLOAD v114aa(0x40)
    0x114af: MSTORE v114ac, vce4
    0x114b0: v114b0(0x20) = CONST 
    0x114b2: v114b2 = ADD v114b0(0x20), v114ac
    0x114b3: v114b3(0x40) = CONST 
    0x114b5: v114b5 = MLOAD v114b3(0x40)
    0x114b8: v114b8 = SUB v114b2, v114b5
    0x114ba: RETURN v114b5, v114b8

}

function sell(uint256)() public {
    Begin block 0x51c
    prev=[], succ=[0x523, 0x527]
    =================================
    0x51d: v51d = CALLVALUE 
    0x51e: v51e = ISZERO v51d
    0x51f: v51f(0x527) = CONST 
    0x522: JUMPI v51f(0x527), v51e

    Begin block 0x523
    prev=[0x51c], succ=[]
    =================================
    0x523: v523(0x0) = CONST 
    0x526: REVERT v523(0x0), v523(0x0)

    Begin block 0x527
    prev=[0x51c], succ=[0x114da]
    =================================
    0x528: v528(0x114da) = CONST 
    0x52b: v52b(0x4) = CONST 
    0x52d: v52d = CALLDATALOAD v52b(0x4)
    0x52e: v52e(0xce7) = CONST 
    0x531: CALLPRIVATE v52e(0xce7), v52d, v528(0x114da)

    Begin block 0x114da
    prev=[0x527], succ=[]
    =================================
    0x114db: STOP 

}

function freezeAccount(address,bool)() public {
    Begin block 0x532
    prev=[], succ=[0x539, 0x53d]
    =================================
    0x533: v533 = CALLVALUE 
    0x534: v534 = ISZERO v533
    0x535: v535(0x53d) = CONST 
    0x538: JUMPI v535(0x53d), v534

    Begin block 0x539
    prev=[0x532], succ=[]
    =================================
    0x539: v539(0x0) = CONST 
    0x53c: REVERT v539(0x0), v539(0x0)

    Begin block 0x53d
    prev=[0x532], succ=[0xd6e]
    =================================
    0x53e: v53e(0x114fb) = CONST 
    0x541: v541(0x1) = CONST 
    0x543: v543(0xa0) = CONST 
    0x545: v545(0x2) = CONST 
    0x547: v547(0x10000000000000000000000000000000000000000) = EXP v545(0x2), v543(0xa0)
    0x548: v548(0xffffffffffffffffffffffffffffffffffffffff) = SUB v547(0x10000000000000000000000000000000000000000), v541(0x1)
    0x549: v549(0x4) = CONST 
    0x54b: v54b = CALLDATALOAD v549(0x4)
    0x54c: v54c = AND v54b, v548(0xffffffffffffffffffffffffffffffffffffffff)
    0x54d: v54d(0x24) = CONST 
    0x54f: v54f = CALLDATALOAD v54d(0x24)
    0x550: v550 = ISZERO v54f
    0x551: v551 = ISZERO v550
    0x552: v552(0xd6e) = CONST 
    0x555: JUMP v552(0xd6e)

    Begin block 0xd6e
    prev=[0x53d], succ=[0xd85, 0xd89]
    =================================
    0xd6f: vd6f(0x0) = CONST 
    0xd71: vd71 = SLOAD vd6f(0x0)
    0xd72: vd72 = CALLER 
    0xd73: vd73(0x1) = CONST 
    0xd75: vd75(0xa0) = CONST 
    0xd77: vd77(0x2) = CONST 
    0xd79: vd79(0x10000000000000000000000000000000000000000) = EXP vd77(0x2), vd75(0xa0)
    0xd7a: vd7a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd79(0x10000000000000000000000000000000000000000), vd73(0x1)
    0xd7d: vd7d = AND vd7a(0xffffffffffffffffffffffffffffffffffffffff), vd72
    0xd7f: vd7f = AND vd71, vd7a(0xffffffffffffffffffffffffffffffffffffffff)
    0xd80: vd80 = EQ vd7f, vd7d
    0xd81: vd81(0xd89) = CONST 
    0xd84: JUMPI vd81(0xd89), vd80

    Begin block 0xd85
    prev=[0xd6e], succ=[]
    =================================
    0xd85: vd85(0x0) = CONST 
    0xd88: REVERT vd85(0x0), vd85(0x0)

    Begin block 0xd89
    prev=[0xd6e], succ=[0x114fb]
    =================================
    0xd8a: vd8a(0x1) = CONST 
    0xd8c: vd8c(0xa0) = CONST 
    0xd8e: vd8e(0x2) = CONST 
    0xd90: vd90(0x10000000000000000000000000000000000000000) = EXP vd8e(0x2), vd8c(0xa0)
    0xd91: vd91(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd90(0x10000000000000000000000000000000000000000), vd8a(0x1)
    0xd93: vd93 = AND v54c, vd91(0xffffffffffffffffffffffffffffffffffffffff)
    0xd94: vd94(0x0) = CONST 
    0xd98: MSTORE vd94(0x0), vd93
    0xd99: vd99(0xb) = CONST 
    0xd9b: vd9b(0x20) = CONST 
    0xd9d: MSTORE vd9b(0x20), vd99(0xb)
    0xd9e: vd9e(0x40) = CONST 
    0xda3: vda3 = SHA3 vd94(0x0), vd9e(0x40)
    0xda5: vda5 = SLOAD vda3
    0xda6: vda6(0xff) = CONST 
    0xda8: vda8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vda6(0xff)
    0xda9: vda9 = AND vda8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vda5
    0xdab: vdab = ISZERO v551
    0xdac: vdac = ISZERO vdab
    0xdad: vdad = OR vdac, vda9
    0xdaf: SSTORE vda3, vdad
    0xdb0: vdb0(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5) = CONST 
    0xdd6: vdd6 = MLOAD vd9e(0x40)
    0xdd7: vdd7(0x1) = CONST 
    0xdd9: vdd9(0xa0) = CONST 
    0xddb: vddb(0x2) = CONST 
    0xddd: vddd(0x10000000000000000000000000000000000000000) = EXP vddb(0x2), vdd9(0xa0)
    0xdde: vdde(0xffffffffffffffffffffffffffffffffffffffff) = SUB vddd(0x10000000000000000000000000000000000000000), vdd7(0x1)
    0xde1: vde1 = AND v54c, vdde(0xffffffffffffffffffffffffffffffffffffffff)
    0xde3: MSTORE vdd6, vde1
    0xde4: vde4 = ISZERO v551
    0xde5: vde5 = ISZERO vde4
    0xde6: vde6(0x20) = CONST 
    0xde9: vde9 = ADD vdd6, vde6(0x20)
    0xdea: MSTORE vde9, vde5
    0xdeb: vdeb(0x40) = CONST 
    0xdef: vdef = ADD vdeb(0x40), vdd6
    0xdf1: vdf1 = MLOAD vdeb(0x40)
    0xdf4: vdf4 = SUB vdef, vdf1
    0xdf6: LOG1 vdf1, vdf4, vdb0(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5)
    0xdf9: JUMP v53e(0x114fb)

    Begin block 0x114fb
    prev=[0xd89], succ=[]
    =================================
    0x114fc: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x556
    prev=[], succ=[0x55d, 0x561]
    =================================
    0x557: v557 = CALLVALUE 
    0x558: v558 = ISZERO v557
    0x559: v559(0x561) = CONST 
    0x55c: JUMPI v559(0x561), v558

    Begin block 0x55d
    prev=[0x556], succ=[]
    =================================
    0x55d: v55d(0x0) = CONST 
    0x560: REVERT v55d(0x0), v55d(0x0)

    Begin block 0x561
    prev=[0x556], succ=[0xdfa]
    =================================
    0x562: v562(0x1151c) = CONST 
    0x565: v565(0x1) = CONST 
    0x567: v567(0xa0) = CONST 
    0x569: v569(0x2) = CONST 
    0x56b: v56b(0x10000000000000000000000000000000000000000) = EXP v569(0x2), v567(0xa0)
    0x56c: v56c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v56b(0x10000000000000000000000000000000000000000), v565(0x1)
    0x56d: v56d(0x4) = CONST 
    0x56f: v56f = CALLDATALOAD v56d(0x4)
    0x570: v570 = AND v56f, v56c(0xffffffffffffffffffffffffffffffffffffffff)
    0x571: v571(0xdfa) = CONST 
    0x574: JUMP v571(0xdfa)

    Begin block 0xdfa
    prev=[0x561], succ=[0xe11, 0xe15]
    =================================
    0xdfb: vdfb(0x0) = CONST 
    0xdfd: vdfd = SLOAD vdfb(0x0)
    0xdfe: vdfe = CALLER 
    0xdff: vdff(0x1) = CONST 
    0xe01: ve01(0xa0) = CONST 
    0xe03: ve03(0x2) = CONST 
    0xe05: ve05(0x10000000000000000000000000000000000000000) = EXP ve03(0x2), ve01(0xa0)
    0xe06: ve06(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve05(0x10000000000000000000000000000000000000000), vdff(0x1)
    0xe09: ve09 = AND ve06(0xffffffffffffffffffffffffffffffffffffffff), vdfe
    0xe0b: ve0b = AND vdfd, ve06(0xffffffffffffffffffffffffffffffffffffffff)
    0xe0c: ve0c = EQ ve0b, ve09
    0xe0d: ve0d(0xe15) = CONST 
    0xe10: JUMPI ve0d(0xe15), ve0c

    Begin block 0xe11
    prev=[0xdfa], succ=[]
    =================================
    0xe11: ve11(0x0) = CONST 
    0xe14: REVERT ve11(0x0), ve11(0x0)

    Begin block 0xe15
    prev=[0xdfa], succ=[0x1151c]
    =================================
    0xe16: ve16(0x0) = CONST 
    0xe19: ve19 = SLOAD ve16(0x0)
    0xe1a: ve1a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe2f: ve2f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT ve1a(0xffffffffffffffffffffffffffffffffffffffff)
    0xe30: ve30 = AND ve2f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), ve19
    0xe31: ve31(0x1) = CONST 
    0xe33: ve33(0xa0) = CONST 
    0xe35: ve35(0x2) = CONST 
    0xe37: ve37(0x10000000000000000000000000000000000000000) = EXP ve35(0x2), ve33(0xa0)
    0xe38: ve38(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve37(0x10000000000000000000000000000000000000000), ve31(0x1)
    0xe3c: ve3c = AND ve38(0xffffffffffffffffffffffffffffffffffffffff), v570
    0xe40: ve40 = OR ve3c, ve30
    0xe42: SSTORE ve16(0x0), ve40
    0xe43: JUMP v562(0x1151c)

    Begin block 0x1151c
    prev=[0xe15], succ=[]
    =================================
    0x1151d: STOP 

}

function sellMultiplier()() public {
    Begin block 0x575
    prev=[], succ=[0x57c, 0x580]
    =================================
    0x576: v576 = CALLVALUE 
    0x577: v577 = ISZERO v576
    0x578: v578(0x580) = CONST 
    0x57b: JUMPI v578(0x580), v577

    Begin block 0x57c
    prev=[0x575], succ=[]
    =================================
    0x57c: v57c(0x0) = CONST 
    0x57f: REVERT v57c(0x0), v57c(0x0)

    Begin block 0x580
    prev=[0x575], succ=[0xe44]
    =================================
    0x581: v581(0x1153d) = CONST 
    0x584: v584(0xe44) = CONST 
    0x587: JUMP v584(0xe44)

    Begin block 0xe44
    prev=[0x580], succ=[0x1153d]
    =================================
    0xe45: ve45(0x8) = CONST 
    0xe47: ve47 = SLOAD ve45(0x8)
    0xe49: JUMP v581(0x1153d)

    Begin block 0x1153d
    prev=[0xe44], succ=[]
    =================================
    0x1153e: v1153e(0x40) = CONST 
    0x11540: v11540 = MLOAD v1153e(0x40)
    0x11543: MSTORE v11540, ve47
    0x11544: v11544(0x20) = CONST 
    0x11546: v11546 = ADD v11544(0x20), v11540
    0x11547: v11547(0x40) = CONST 
    0x11549: v11549 = MLOAD v11547(0x40)
    0x1154c: v1154c = SUB v11546, v11549
    0x1154e: RETURN v11549, v1154c

}

function 0x588(v588arg0, v588arg1, v588arg2, v588arg3) private {
    Begin block 0x588
    prev=[], succ=[0x599, 0x59d]
    =================================
    0x589: v589(0x1) = CONST 
    0x58b: v58b(0xa0) = CONST 
    0x58d: v58d(0x2) = CONST 
    0x58f: v58f(0x10000000000000000000000000000000000000000) = EXP v58d(0x2), v58b(0xa0)
    0x590: v590(0xffffffffffffffffffffffffffffffffffffffff) = SUB v58f(0x10000000000000000000000000000000000000000), v589(0x1)
    0x592: v592 = AND v588arg1, v590(0xffffffffffffffffffffffffffffffffffffffff)
    0x593: v593 = ISZERO v592
    0x594: v594 = ISZERO v593
    0x595: v595(0x59d) = CONST 
    0x598: JUMPI v595(0x59d), v594

    Begin block 0x599
    prev=[0x588], succ=[]
    =================================
    0x599: v599(0x0) = CONST 
    0x59c: REVERT v599(0x0), v599(0x0)

    Begin block 0x59d
    prev=[0x588], succ=[0x5bf, 0x5c3]
    =================================
    0x59e: v59e(0x1) = CONST 
    0x5a0: v5a0(0xa0) = CONST 
    0x5a2: v5a2(0x2) = CONST 
    0x5a4: v5a4(0x10000000000000000000000000000000000000000) = EXP v5a2(0x2), v5a0(0xa0)
    0x5a5: v5a5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5a4(0x10000000000000000000000000000000000000000), v59e(0x1)
    0x5a7: v5a7 = AND v588arg2, v5a5(0xffffffffffffffffffffffffffffffffffffffff)
    0x5a8: v5a8(0x0) = CONST 
    0x5ac: MSTORE v5a8(0x0), v5a7
    0x5ad: v5ad(0x5) = CONST 
    0x5af: v5af(0x20) = CONST 
    0x5b1: MSTORE v5af(0x20), v5ad(0x5)
    0x5b2: v5b2(0x40) = CONST 
    0x5b5: v5b5 = SHA3 v5a8(0x0), v5b2(0x40)
    0x5b6: v5b6 = SLOAD v5b5
    0x5b9: v5b9 = LT v5b6, v588arg0
    0x5ba: v5ba = ISZERO v5b9
    0x5bb: v5bb(0x5c3) = CONST 
    0x5be: JUMPI v5bb(0x5c3), v5ba

    Begin block 0x5bf
    prev=[0x59d], succ=[]
    =================================
    0x5bf: v5bf(0x0) = CONST 
    0x5c2: REVERT v5bf(0x0), v5bf(0x0)

    Begin block 0x5c3
    prev=[0x59d], succ=[0x5e5, 0x5e9]
    =================================
    0x5c4: v5c4(0x1) = CONST 
    0x5c6: v5c6(0xa0) = CONST 
    0x5c8: v5c8(0x2) = CONST 
    0x5ca: v5ca(0x10000000000000000000000000000000000000000) = EXP v5c8(0x2), v5c6(0xa0)
    0x5cb: v5cb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ca(0x10000000000000000000000000000000000000000), v5c4(0x1)
    0x5cd: v5cd = AND v588arg1, v5cb(0xffffffffffffffffffffffffffffffffffffffff)
    0x5ce: v5ce(0x0) = CONST 
    0x5d2: MSTORE v5ce(0x0), v5cd
    0x5d3: v5d3(0x5) = CONST 
    0x5d5: v5d5(0x20) = CONST 
    0x5d7: MSTORE v5d5(0x20), v5d3(0x5)
    0x5d8: v5d8(0x40) = CONST 
    0x5db: v5db = SHA3 v5ce(0x0), v5d8(0x40)
    0x5dc: v5dc = SLOAD v5db
    0x5df: v5df = ADD v5dc, v588arg0
    0x5e0: v5e0 = GT v5df, v5dc
    0x5e1: v5e1(0x5e9) = CONST 
    0x5e4: JUMPI v5e1(0x5e9), v5e0

    Begin block 0x5e5
    prev=[0x5c3], succ=[]
    =================================
    0x5e5: v5e5(0x0) = CONST 
    0x5e8: REVERT v5e5(0x0), v5e5(0x0)

    Begin block 0x5e9
    prev=[0x5c3], succ=[0x60b, 0x60f]
    =================================
    0x5ea: v5ea(0x1) = CONST 
    0x5ec: v5ec(0xa0) = CONST 
    0x5ee: v5ee(0x2) = CONST 
    0x5f0: v5f0(0x10000000000000000000000000000000000000000) = EXP v5ee(0x2), v5ec(0xa0)
    0x5f1: v5f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f0(0x10000000000000000000000000000000000000000), v5ea(0x1)
    0x5f3: v5f3 = AND v588arg2, v5f1(0xffffffffffffffffffffffffffffffffffffffff)
    0x5f4: v5f4(0x0) = CONST 
    0x5f8: MSTORE v5f4(0x0), v5f3
    0x5f9: v5f9(0xb) = CONST 
    0x5fb: v5fb(0x20) = CONST 
    0x5fd: MSTORE v5fb(0x20), v5f9(0xb)
    0x5fe: v5fe(0x40) = CONST 
    0x601: v601 = SHA3 v5f4(0x0), v5fe(0x40)
    0x602: v602 = SLOAD v601
    0x603: v603(0xff) = CONST 
    0x605: v605 = AND v603(0xff), v602
    0x606: v606 = ISZERO v605
    0x607: v607(0x60f) = CONST 
    0x60a: JUMPI v607(0x60f), v606

    Begin block 0x60b
    prev=[0x5e9], succ=[]
    =================================
    0x60b: v60b(0x0) = CONST 
    0x60e: REVERT v60b(0x0), v60b(0x0)

    Begin block 0x60f
    prev=[0x5e9], succ=[0x631, 0x635]
    =================================
    0x610: v610(0x1) = CONST 
    0x612: v612(0xa0) = CONST 
    0x614: v614(0x2) = CONST 
    0x616: v616(0x10000000000000000000000000000000000000000) = EXP v614(0x2), v612(0xa0)
    0x617: v617(0xffffffffffffffffffffffffffffffffffffffff) = SUB v616(0x10000000000000000000000000000000000000000), v610(0x1)
    0x619: v619 = AND v588arg1, v617(0xffffffffffffffffffffffffffffffffffffffff)
    0x61a: v61a(0x0) = CONST 
    0x61e: MSTORE v61a(0x0), v619
    0x61f: v61f(0xb) = CONST 
    0x621: v621(0x20) = CONST 
    0x623: MSTORE v621(0x20), v61f(0xb)
    0x624: v624(0x40) = CONST 
    0x627: v627 = SHA3 v61a(0x0), v624(0x40)
    0x628: v628 = SLOAD v627
    0x629: v629(0xff) = CONST 
    0x62b: v62b = AND v629(0xff), v628
    0x62c: v62c = ISZERO v62b
    0x62d: v62d(0x635) = CONST 
    0x630: JUMPI v62d(0x635), v62c

    Begin block 0x631
    prev=[0x60f], succ=[]
    =================================
    0x631: v631(0x0) = CONST 
    0x634: REVERT v631(0x0), v631(0x0)

    Begin block 0x635
    prev=[0x60f], succ=[]
    =================================
    0x636: v636(0x1) = CONST 
    0x638: v638(0xa0) = CONST 
    0x63a: v63a(0x2) = CONST 
    0x63c: v63c(0x10000000000000000000000000000000000000000) = EXP v63a(0x2), v638(0xa0)
    0x63d: v63d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v63c(0x10000000000000000000000000000000000000000), v636(0x1)
    0x640: v640 = AND v588arg2, v63d(0xffffffffffffffffffffffffffffffffffffffff)
    0x641: v641(0x0) = CONST 
    0x645: MSTORE v641(0x0), v640
    0x646: v646(0x5) = CONST 
    0x648: v648(0x20) = CONST 
    0x64a: MSTORE v648(0x20), v646(0x5)
    0x64b: v64b(0x40) = CONST 
    0x64f: v64f = SHA3 v641(0x0), v64b(0x40)
    0x651: v651 = SLOAD v64f
    0x654: v654 = SUB v651, v588arg0
    0x656: SSTORE v64f, v654
    0x659: v659 = AND v588arg1, v63d(0xffffffffffffffffffffffffffffffffffffffff)
    0x65c: MSTORE v641(0x0), v659
    0x660: v660 = SHA3 v641(0x0), v64b(0x40)
    0x662: v662 = SLOAD v660
    0x664: v664 = ADD v588arg0, v662
    0x666: SSTORE v660, v664
    0x668: v668(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x68c: v68c = MLOAD v64b(0x40)
    0x68f: MSTORE v68c, v588arg0
    0x690: v690(0x20) = CONST 
    0x692: v692 = ADD v690(0x20), v68c
    0x693: v693(0x40) = CONST 
    0x695: v695 = MLOAD v693(0x40)
    0x698: v698 = SUB v692, v695
    0x69a: LOG3 v695, v698, v668(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v640, v659
    0x69e: RETURNPRIVATE v588arg3

}

function 0x69f(v69farg0) private {
    Begin block 0x69f
    prev=[], succ=[0x6ef, 0x1156e]
    =================================
    0x6a0: v6a0(0x1) = CONST 
    0x6a3: v6a3 = SLOAD v6a0(0x1)
    0x6a4: v6a4(0x1) = CONST 
    0x6a7: v6a7(0x1) = CONST 
    0x6a9: v6a9 = AND v6a7(0x1), v6a3
    0x6aa: v6aa = ISZERO v6a9
    0x6ab: v6ab(0x100) = CONST 
    0x6ae: v6ae = MUL v6ab(0x100), v6aa
    0x6af: v6af = SUB v6ae, v6a4(0x1)
    0x6b0: v6b0 = AND v6af, v6a3
    0x6b1: v6b1(0x2) = CONST 
    0x6b4: v6b4 = DIV v6b0, v6b1(0x2)
    0x6b6: v6b6(0x1f) = CONST 
    0x6b8: v6b8 = ADD v6b6(0x1f), v6b4
    0x6b9: v6b9(0x20) = CONST 
    0x6bd: v6bd = DIV v6b8, v6b9(0x20)
    0x6be: v6be = MUL v6bd, v6b9(0x20)
    0x6bf: v6bf(0x20) = CONST 
    0x6c1: v6c1 = ADD v6bf(0x20), v6be
    0x6c2: v6c2(0x40) = CONST 
    0x6c4: v6c4 = MLOAD v6c2(0x40)
    0x6c7: v6c7 = ADD v6c4, v6c1
    0x6c8: v6c8(0x40) = CONST 
    0x6ca: MSTORE v6c8(0x40), v6c7
    0x6d1: MSTORE v6c4, v6b4
    0x6d2: v6d2(0x20) = CONST 
    0x6d4: v6d4 = ADD v6d2(0x20), v6c4
    0x6d7: v6d7 = SLOAD v6a0(0x1)
    0x6d8: v6d8(0x1) = CONST 
    0x6db: v6db(0x1) = CONST 
    0x6dd: v6dd = AND v6db(0x1), v6d7
    0x6de: v6de = ISZERO v6dd
    0x6df: v6df(0x100) = CONST 
    0x6e2: v6e2 = MUL v6df(0x100), v6de
    0x6e3: v6e3 = SUB v6e2, v6d8(0x1)
    0x6e4: v6e4 = AND v6e3, v6d7
    0x6e5: v6e5(0x2) = CONST 
    0x6e8: v6e8 = DIV v6e4, v6e5(0x2)
    0x6ea: v6ea = ISZERO v6e8
    0x6eb: v6eb(0x1156e) = CONST 
    0x6ee: JUMPI v6eb(0x1156e), v6ea

    Begin block 0x6ef
    prev=[0x69f], succ=[0x6f7, 0x70a0x69f]
    =================================
    0x6f0: v6f0(0x1f) = CONST 
    0x6f2: v6f2 = LT v6f0(0x1f), v6e8
    0x6f3: v6f3(0x70a) = CONST 
    0x6f6: JUMPI v6f3(0x70a), v6f2

    Begin block 0x6f7
    prev=[0x6ef], succ=[0x11595]
    =================================
    0x6f7: v6f7(0x100) = CONST 
    0x6fc: v6fc = SLOAD v6a0(0x1)
    0x6fd: v6fd = DIV v6fc, v6f7(0x100)
    0x6fe: v6fe = MUL v6fd, v6f7(0x100)
    0x700: MSTORE v6d4, v6fe
    0x702: v702(0x20) = CONST 
    0x704: v704 = ADD v702(0x20), v6d4
    0x706: v706(0x11595) = CONST 
    0x709: JUMP v706(0x11595)

    Begin block 0x11595
    prev=[0x6f7], succ=[]
    =================================
    0x1159c: RETURNPRIVATE v69farg0, v6c4, v69farg0

    Begin block 0x70a0x69f
    prev=[0x6ef], succ=[0x7180x69f]
    =================================
    0x70c0x69f: v69f70c = ADD v6d4, v6e8
    0x70f0x69f: v69f70f(0x0) = CONST 
    0x7110x69f: MSTORE v69f70f(0x0), v6a0(0x1)
    0x7120x69f: v69f712(0x20) = CONST 
    0x7140x69f: v69f714(0x0) = CONST 
    0x7160x69f: v69f716 = SHA3 v69f714(0x0), v69f712(0x20)
    0x30fc0x69f: v69f30fc(0x718) = CONST 
    0x311c0x69f: JUMP v69f30fc(0x718)

    Begin block 0x7180x69f
    prev=[0x7180x69f, 0x70a0x69f], succ=[0x72c0x69f, 0x7180x69f]
    =================================
    0x7180x69f_0x0: v71869f_0 = PHI v6d4, v69f724
    0x7180x69f_0x1: v71869f_1 = PHI v69f720, v69f716
    0x71a0x69f: v69f71a = SLOAD v71869f_1
    0x71c0x69f: MSTORE v71869f_0, v69f71a
    0x71e0x69f: v69f71e(0x1) = CONST 
    0x7200x69f: v69f720 = ADD v69f71e(0x1), v71869f_1
    0x7220x69f: v69f722(0x20) = CONST 
    0x7240x69f: v69f724 = ADD v69f722(0x20), v71869f_0
    0x7270x69f: v69f727 = GT v69f70c, v69f724
    0x7280x69f: v69f728(0x718) = CONST 
    0x72b0x69f: JUMPI v69f728(0x718), v69f727

    Begin block 0x72c0x69f
    prev=[0x7180x69f], succ=[0x116de0x69f]
    =================================
    0x72e0x69f: v69f72e = SUB v69f724, v69f70c
    0x72f0x69f: v69f72f(0x1f) = CONST 
    0x7310x69f: v69f731 = AND v69f72f(0x1f), v69f72e
    0x7330x69f: v69f733 = ADD v69f70c, v69f731
    0x3afc0x69f: v69f3afc(0x116de) = CONST 
    0x3b1c0x69f: JUMP v69f3afc(0x116de)

    Begin block 0x116de0x69f
    prev=[0x72c0x69f], succ=[]
    =================================
    0x116e50x69f: RETURNPRIVATE v69farg0, v6c4, v69farg0

    Begin block 0x1156e
    prev=[0x69f], succ=[]
    =================================
    0x11575: RETURNPRIVATE v69farg0, v6c4, v69farg0

}

function 0x73d(v73darg0, v73darg1, v73darg2) private {
    Begin block 0x73d
    prev=[], succ=[]
    =================================
    0x73e: v73e(0x1) = CONST 
    0x740: v740(0xa0) = CONST 
    0x742: v742(0x2) = CONST 
    0x744: v744(0x10000000000000000000000000000000000000000) = EXP v742(0x2), v740(0xa0)
    0x745: v745(0xffffffffffffffffffffffffffffffffffffffff) = SUB v744(0x10000000000000000000000000000000000000000), v73e(0x1)
    0x746: v746 = CALLER 
    0x748: v748 = AND v745(0xffffffffffffffffffffffffffffffffffffffff), v746
    0x749: v749(0x0) = CONST 
    0x74d: MSTORE v749(0x0), v748
    0x74e: v74e(0x6) = CONST 
    0x750: v750(0x20) = CONST 
    0x754: MSTORE v750(0x20), v74e(0x6)
    0x755: v755(0x40) = CONST 
    0x759: v759 = SHA3 v749(0x0), v755(0x40)
    0x75c: v75c = AND v73darg1, v745(0xffffffffffffffffffffffffffffffffffffffff)
    0x75e: MSTORE v749(0x0), v75c
    0x761: MSTORE v750(0x20), v759
    0x762: v762 = SHA3 v749(0x0), v755(0x40)
    0x765: SSTORE v762, v73darg0
    0x766: v766(0x1) = CONST 
    0x76c: RETURNPRIVATE v73darg2, v766(0x1)

}

function 0x88a(v88aarg0, v88aarg1, v88aarg2) private {
    Begin block 0x88a
    prev=[], succ=[0x8a1, 0x8a5]
    =================================
    0x88b: v88b(0x0) = CONST 
    0x88d: v88d = SLOAD v88b(0x0)
    0x88e: v88e = CALLER 
    0x88f: v88f(0x1) = CONST 
    0x891: v891(0xa0) = CONST 
    0x893: v893(0x2) = CONST 
    0x895: v895(0x10000000000000000000000000000000000000000) = EXP v893(0x2), v891(0xa0)
    0x896: v896(0xffffffffffffffffffffffffffffffffffffffff) = SUB v895(0x10000000000000000000000000000000000000000), v88f(0x1)
    0x899: v899 = AND v896(0xffffffffffffffffffffffffffffffffffffffff), v88e
    0x89b: v89b = AND v88d, v896(0xffffffffffffffffffffffffffffffffffffffff)
    0x89c: v89c = EQ v89b, v899
    0x89d: v89d(0x8a5) = CONST 
    0x8a0: JUMPI v89d(0x8a5), v89c

    Begin block 0x8a1
    prev=[0x88a], succ=[]
    =================================
    0x8a1: v8a1(0x0) = CONST 
    0x8a4: REVERT v8a1(0x0), v8a1(0x0)

    Begin block 0x8a5
    prev=[0x88a], succ=[0x115bc]
    =================================
    0x8a6: v8a6(0x115bc) = CONST 
    0x8a9: v8a9 = ADDRESS 
    0x8ac: v8ac(0x588) = CONST 
    0x8af: CALLPRIVATE v8ac(0x588), v88aarg0, v88aarg1, v8a9, v8a6(0x115bc)

    Begin block 0x115bc
    prev=[0x8a5], succ=[]
    =================================
    0x115bf: RETURNPRIVATE v88aarg2

}

function 0x9a8(v9a8arg0, v9a8arg1, v9a8arg2, v9a8arg3) private {
    Begin block 0x9a8
    prev=[], succ=[0x9bf, 0x9c3]
    =================================
    0x9a9: v9a9(0x0) = CONST 
    0x9ab: v9ab = SLOAD v9a9(0x0)
    0x9ac: v9ac = CALLER 
    0x9ad: v9ad(0x1) = CONST 
    0x9af: v9af(0xa0) = CONST 
    0x9b1: v9b1(0x2) = CONST 
    0x9b3: v9b3(0x10000000000000000000000000000000000000000) = EXP v9b1(0x2), v9af(0xa0)
    0x9b4: v9b4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9b3(0x10000000000000000000000000000000000000000), v9ad(0x1)
    0x9b7: v9b7 = AND v9b4(0xffffffffffffffffffffffffffffffffffffffff), v9ac
    0x9b9: v9b9 = AND v9ab, v9b4(0xffffffffffffffffffffffffffffffffffffffff)
    0x9ba: v9ba = EQ v9b9, v9b7
    0x9bb: v9bb(0x9c3) = CONST 
    0x9be: JUMPI v9bb(0x9c3), v9ba

    Begin block 0x9bf
    prev=[0x9a8], succ=[]
    =================================
    0x9bf: v9bf(0x0) = CONST 
    0x9c2: REVERT v9bf(0x0), v9bf(0x0)

    Begin block 0x9c3
    prev=[0x9a8], succ=[0x9e1]
    =================================
    0x9c5: v9c5(0x1) = CONST 
    0x9c7: v9c7(0xa0) = CONST 
    0x9c9: v9c9(0x2) = CONST 
    0x9cb: v9cb(0x10000000000000000000000000000000000000000) = EXP v9c9(0x2), v9c7(0xa0)
    0x9cc: v9cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9cb(0x10000000000000000000000000000000000000000), v9c5(0x1)
    0x9cd: v9cd = AND v9cc(0xffffffffffffffffffffffffffffffffffffffff), v9a8arg2
    0x9d0: v9d0(0x40) = CONST 
    0x9d2: v9d2 = MLOAD v9d0(0x40)
    0x9d6: v9d6 = MLOAD v9a8arg0
    0x9d8: v9d8(0x20) = CONST 
    0x9da: v9da = ADD v9d8(0x20), v9a8arg0
    0x9df: v9df(0x0) = CONST 
    0x44fc: v44fc(0x9e1) = CONST 
    0x451c: JUMP v44fc(0x9e1)

    Begin block 0x9e1
    prev=[0x9c3, 0x9ea], succ=[0x9ea, 0x9f9]
    =================================
    0x9e1_0x0: v9e1_0 = PHI v9df(0x0), v9f4
    0x9e4: v9e4 = LT v9e1_0, v9d6
    0x9e5: v9e5 = ISZERO v9e4
    0x9e6: v9e6(0x9f9) = CONST 
    0x9e9: JUMPI v9e6(0x9f9), v9e5

    Begin block 0x9ea
    prev=[0x9e1], succ=[0x9e1]
    =================================
    0x9ea_0x0: v9ea_0 = PHI v9df(0x0), v9f4
    0x9ec: v9ec = ADD v9da, v9ea_0
    0x9ed: v9ed = MLOAD v9ec
    0x9f0: v9f0 = ADD v9ea_0, v9d2
    0x9f1: MSTORE v9f0, v9ed
    0x9f2: v9f2(0x20) = CONST 
    0x9f4: v9f4 = ADD v9f2(0x20), v9ea_0
    0x9f5: v9f5(0x9e1) = CONST 
    0x9f8: JUMP v9f5(0x9e1)

    Begin block 0x9f9
    prev=[0x9e1], succ=[0xa0d, 0xa26]
    =================================
    0xa02: va02 = ADD v9d6, v9d2
    0xa04: va04(0x1f) = CONST 
    0xa06: va06 = AND va04(0x1f), v9d6
    0xa08: va08 = ISZERO va06
    0xa09: va09(0xa26) = CONST 
    0xa0c: JUMPI va09(0xa26), va08

    Begin block 0xa0d
    prev=[0x9f9], succ=[0xa26]
    =================================
    0xa0f: va0f = SUB va02, va06
    0xa11: va11 = MLOAD va0f
    0xa12: va12(0x1) = CONST 
    0xa15: va15(0x20) = CONST 
    0xa17: va17 = SUB va15(0x20), va06
    0xa18: va18(0x100) = CONST 
    0xa1b: va1b = EXP va18(0x100), va17
    0xa1c: va1c = SUB va1b, va12(0x1)
    0xa1d: va1d = NOT va1c
    0xa1e: va1e = AND va1d, va11
    0xa20: MSTORE va0f, va1e
    0xa21: va21(0x20) = CONST 
    0xa23: va23 = ADD va21(0x20), va0f
    0x4efc: v4efc(0xa26) = CONST 
    0x4f1c: JUMP v4efc(0xa26)

    Begin block 0xa26
    prev=[0x9f9, 0xa0d], succ=[0xa46, 0xa4a]
    =================================
    0xa26_0x1: va26_1 = PHI va02, va23
    0xa2b: va2b(0x0) = CONST 
    0xa2d: va2d(0x40) = CONST 
    0xa2f: va2f = MLOAD va2d(0x40)
    0xa32: va32 = SUB va26_1, va2f
    0xa36: va36(0x8796) = CONST 
    0xa39: va39 = GAS 
    0xa3a: va3a = SUB va39, va36(0x8796)
    0xa3b: va3b = CALL va3a, v9cd, v9a8arg1, va2f, va32, va2f, va2b(0x0)
    0xa40: va40 = ISZERO va3b
    0xa41: va41 = ISZERO va40
    0xa42: va42(0xa4a) = CONST 
    0xa45: JUMPI va42(0xa4a), va41

    Begin block 0xa46
    prev=[0xa26], succ=[]
    =================================
    0xa46: va46(0x0) = CONST 
    0xa49: REVERT va46(0x0), va46(0x0)

    Begin block 0xa4a
    prev=[0xa26], succ=[]
    =================================
    0xa4e: RETURNPRIVATE v9a8arg3

}

function 0xa5e(va5earg0) private {
    Begin block 0xa5e
    prev=[], succ=[0xaae, 0x115df]
    =================================
    0xa5f: va5f(0x2) = CONST 
    0xa62: va62 = SLOAD va5f(0x2)
    0xa63: va63(0x1) = CONST 
    0xa66: va66(0x1) = CONST 
    0xa68: va68 = AND va66(0x1), va62
    0xa69: va69 = ISZERO va68
    0xa6a: va6a(0x100) = CONST 
    0xa6d: va6d = MUL va6a(0x100), va69
    0xa6e: va6e = SUB va6d, va63(0x1)
    0xa6f: va6f = AND va6e, va62
    0xa70: va70(0x2) = CONST 
    0xa73: va73 = DIV va6f, va70(0x2)
    0xa75: va75(0x1f) = CONST 
    0xa77: va77 = ADD va75(0x1f), va73
    0xa78: va78(0x20) = CONST 
    0xa7c: va7c = DIV va77, va78(0x20)
    0xa7d: va7d = MUL va7c, va78(0x20)
    0xa7e: va7e(0x20) = CONST 
    0xa80: va80 = ADD va7e(0x20), va7d
    0xa81: va81(0x40) = CONST 
    0xa83: va83 = MLOAD va81(0x40)
    0xa86: va86 = ADD va83, va80
    0xa87: va87(0x40) = CONST 
    0xa89: MSTORE va87(0x40), va86
    0xa90: MSTORE va83, va73
    0xa91: va91(0x20) = CONST 
    0xa93: va93 = ADD va91(0x20), va83
    0xa96: va96 = SLOAD va5f(0x2)
    0xa97: va97(0x1) = CONST 
    0xa9a: va9a(0x1) = CONST 
    0xa9c: va9c = AND va9a(0x1), va96
    0xa9d: va9d = ISZERO va9c
    0xa9e: va9e(0x100) = CONST 
    0xaa1: vaa1 = MUL va9e(0x100), va9d
    0xaa2: vaa2 = SUB vaa1, va97(0x1)
    0xaa3: vaa3 = AND vaa2, va96
    0xaa4: vaa4(0x2) = CONST 
    0xaa7: vaa7 = DIV vaa3, vaa4(0x2)
    0xaa9: vaa9 = ISZERO vaa7
    0xaaa: vaaa(0x115df) = CONST 
    0xaad: JUMPI vaaa(0x115df), vaa9

    Begin block 0xaae
    prev=[0xa5e], succ=[0xab6, 0x70a0xa5e]
    =================================
    0xaaf: vaaf(0x1f) = CONST 
    0xab1: vab1 = LT vaaf(0x1f), vaa7
    0xab2: vab2(0x70a) = CONST 
    0xab5: JUMPI vab2(0x70a), vab1

    Begin block 0xab6
    prev=[0xaae], succ=[0x11606]
    =================================
    0xab6: vab6(0x100) = CONST 
    0xabb: vabb = SLOAD va5f(0x2)
    0xabc: vabc = DIV vabb, vab6(0x100)
    0xabd: vabd = MUL vabc, vab6(0x100)
    0xabf: MSTORE va93, vabd
    0xac1: vac1(0x20) = CONST 
    0xac3: vac3 = ADD vac1(0x20), va93
    0xac5: vac5(0x11606) = CONST 
    0xac8: JUMP vac5(0x11606)

    Begin block 0x11606
    prev=[0xab6], succ=[]
    =================================
    0x1160d: RETURNPRIVATE va5earg0, va83, va5earg0

    Begin block 0x70a0xa5e
    prev=[0xaae], succ=[0x7180xa5e]
    =================================
    0x70c0xa5e: va5e70c = ADD va93, vaa7
    0x70f0xa5e: va5e70f(0x0) = CONST 
    0x7110xa5e: MSTORE va5e70f(0x0), va5f(0x2)
    0x7120xa5e: va5e712(0x20) = CONST 
    0x7140xa5e: va5e714(0x0) = CONST 
    0x7160xa5e: va5e716 = SHA3 va5e714(0x0), va5e712(0x20)
    0x30fc0xa5e: va5e30fc(0x718) = CONST 
    0x311c0xa5e: JUMP va5e30fc(0x718)

    Begin block 0x7180xa5e
    prev=[0x7180xa5e, 0x70a0xa5e], succ=[0x7180xa5e, 0x72c0xa5e]
    =================================
    0x7180xa5e_0x0: v718a5e_0 = PHI va93, va5e724
    0x7180xa5e_0x1: v718a5e_1 = PHI va5e720, va5e716
    0x71a0xa5e: va5e71a = SLOAD v718a5e_1
    0x71c0xa5e: MSTORE v718a5e_0, va5e71a
    0x71e0xa5e: va5e71e(0x1) = CONST 
    0x7200xa5e: va5e720 = ADD va5e71e(0x1), v718a5e_1
    0x7220xa5e: va5e722(0x20) = CONST 
    0x7240xa5e: va5e724 = ADD va5e722(0x20), v718a5e_0
    0x7270xa5e: va5e727 = GT va5e70c, va5e724
    0x7280xa5e: va5e728(0x718) = CONST 
    0x72b0xa5e: JUMPI va5e728(0x718), va5e727

    Begin block 0x72c0xa5e
    prev=[0x7180xa5e], succ=[0x116de0xa5e]
    =================================
    0x72e0xa5e: va5e72e = SUB va5e724, va5e70c
    0x72f0xa5e: va5e72f(0x1f) = CONST 
    0x7310xa5e: va5e731 = AND va5e72f(0x1f), va5e72e
    0x7330xa5e: va5e733 = ADD va5e70c, va5e731
    0x3afc0xa5e: va5e3afc(0x116de) = CONST 
    0x3b1c0xa5e: JUMP va5e3afc(0x116de)

    Begin block 0x116de0xa5e
    prev=[0x72c0xa5e], succ=[]
    =================================
    0x116e50xa5e: RETURNPRIVATE va5earg0, va83, va5earg0

    Begin block 0x115df
    prev=[0xa5e], succ=[]
    =================================
    0x115e6: RETURNPRIVATE va5earg0, va83, va5earg0

}

function 0xac9(vac9arg0, vac9arg1, vac9arg2) private {
    Begin block 0xac9
    prev=[], succ=[0xae0, 0xae4]
    =================================
    0xaca: vaca(0x0) = CONST 
    0xacc: vacc = SLOAD vaca(0x0)
    0xacd: vacd = CALLER 
    0xace: vace(0x1) = CONST 
    0xad0: vad0(0xa0) = CONST 
    0xad2: vad2(0x2) = CONST 
    0xad4: vad4(0x10000000000000000000000000000000000000000) = EXP vad2(0x2), vad0(0xa0)
    0xad5: vad5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vad4(0x10000000000000000000000000000000000000000), vace(0x1)
    0xad8: vad8 = AND vad5(0xffffffffffffffffffffffffffffffffffffffff), vacd
    0xada: vada = AND vacc, vad5(0xffffffffffffffffffffffffffffffffffffffff)
    0xadb: vadb = EQ vada, vad8
    0xadc: vadc(0xae4) = CONST 
    0xadf: JUMPI vadc(0xae4), vadb

    Begin block 0xae0
    prev=[0xac9], succ=[]
    =================================
    0xae0: vae0(0x0) = CONST 
    0xae3: REVERT vae0(0x0), vae0(0x0)

    Begin block 0xae4
    prev=[0xac9], succ=[0xb11, 0x1162d]
    =================================
    0xae5: vae5(0x1) = CONST 
    0xae7: vae7(0xa0) = CONST 
    0xae9: vae9(0x2) = CONST 
    0xaeb: vaeb(0x10000000000000000000000000000000000000000) = EXP vae9(0x2), vae7(0xa0)
    0xaec: vaec(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaeb(0x10000000000000000000000000000000000000000), vae5(0x1)
    0xaee: vaee = AND vac9arg1, vaec(0xffffffffffffffffffffffffffffffffffffffff)
    0xaf0: vaf0 = ISZERO vac9arg0
    0xaf1: vaf1(0x8fc) = CONST 
    0xaf4: vaf4 = MUL vaf1(0x8fc), vaf0
    0xaf6: vaf6(0x40) = CONST 
    0xaf8: vaf8 = MLOAD vaf6(0x40)
    0xaf9: vaf9(0x0) = CONST 
    0xafb: vafb(0x40) = CONST 
    0xafd: vafd = MLOAD vafb(0x40)
    0xb00: vb00 = SUB vaf8, vafd
    0xb05: vb05 = CALL vaf4, vaee, vac9arg0, vafd, vb00, vafd, vaf9(0x0)
    0xb0b: vb0b = ISZERO vb05
    0xb0c: vb0c = ISZERO vb0b
    0xb0d: vb0d(0x1162d) = CONST 
    0xb10: JUMPI vb0d(0x1162d), vb0c

    Begin block 0xb11
    prev=[0xae4], succ=[]
    =================================
    0xb11: vb11(0x0) = CONST 
    0xb14: REVERT vb11(0x0), vb11(0x0)

    Begin block 0x1162d
    prev=[0xae4], succ=[]
    =================================
    0x11630: RETURNPRIVATE vac9arg2

}

function 0xb15(vb15arg0) private {
    Begin block 0xb15
    prev=[], succ=[0xb23, 0xb27]
    =================================
    0xb16: vb16(0x0) = CONST 
    0xb19: vb19(0xa) = CONST 
    0xb1b: vb1b = SLOAD vb19(0xa)
    0xb1c: vb1c = GT vb1b, vb16(0x0)
    0xb1d: vb1d = ISZERO vb1c
    0xb1e: vb1e = ISZERO vb1d
    0xb1f: vb1f(0xb27) = CONST 
    0xb22: JUMPI vb1f(0xb27), vb1e

    Begin block 0xb23
    prev=[0xb15], succ=[]
    =================================
    0xb23: vb23(0x0) = CONST 
    0xb26: REVERT vb23(0x0), vb23(0x0)

    Begin block 0xb27
    prev=[0xb15], succ=[0xb37, 0xb38]
    =================================
    0xb28: vb28(0x9) = CONST 
    0xb2a: vb2a = SLOAD vb28(0x9)
    0xb2b: vb2b(0xa) = CONST 
    0xb2d: vb2d = SLOAD vb2b(0xa)
    0xb2e: vb2e = CALLVALUE 
    0xb2f: vb2f = MUL vb2e, vb2d
    0xb31: vb31 = ISZERO vb2a
    0xb32: vb32 = ISZERO vb31
    0xb33: vb33(0xb38) = CONST 
    0xb36: JUMPI vb33(0xb38), vb32

    Begin block 0xb37
    prev=[0xb27], succ=[]
    =================================
    0xb37: THROW 

    Begin block 0xb38
    prev=[0xb27], succ=[0x11650]
    =================================
    0xb39: vb39 = DIV vb2f, vb2a
    0xb3c: vb3c(0x11650) = CONST 
    0xb3f: vb3f = ADDRESS 
    0xb40: vb40 = CALLER 
    0xb42: vb42(0x588) = CONST 
    0xb45: CALLPRIVATE vb42(0x588), vb39, vb40, vb3f, vb3c(0x11650)

    Begin block 0x11650
    prev=[0xb38], succ=[]
    =================================
    0x11652: RETURNPRIVATE vb15arg0

}

function 0xb49(vb49arg0, vb49arg1, vb49arg2) private {
    Begin block 0xb49
    prev=[], succ=[0x11672]
    =================================
    0xb4a: vb4a(0x11672) = CONST 
    0xb4d: vb4d = CALLER 
    0xb50: vb50(0x588) = CONST 
    0xb53: CALLPRIVATE vb50(0x588), vb49arg0, vb49arg1, vb4d, vb4a(0x11672)

    Begin block 0x11672
    prev=[0xb49], succ=[]
    =================================
    0x11675: RETURNPRIVATE vb49arg2

}

function 0xb69(vb69arg0, vb69arg1, vb69arg2, vb69arg3) private {
    Begin block 0xb69
    prev=[], succ=[0xb76]
    =================================
    0xb6a: vb6a(0x0) = CONST 
    0xb6d: vb6d(0xb76) = CONST 
    0xb72: vb72(0x73d) = CONST 
    0xb75: vb75_0 = CALLPRIVATE vb72(0x73d), vb69arg1, vb69arg2, vb6d(0xb76)

    Begin block 0xb76
    prev=[0xb69], succ=[0xb7c, 0x11695]
    =================================
    0xb77: vb77 = ISZERO vb75_0
    0xb78: vb78(0x11695) = CONST 
    0xb7b: JUMPI vb78(0x11695), vb77

    Begin block 0xb7c
    prev=[0xb76], succ=[0xc14]
    =================================
    0xb7d: vb7d(0x1) = CONST 
    0xb7f: vb7f(0xa0) = CONST 
    0xb81: vb81(0x2) = CONST 
    0xb83: vb83(0x10000000000000000000000000000000000000000) = EXP vb81(0x2), vb7f(0xa0)
    0xb84: vb84(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb83(0x10000000000000000000000000000000000000000), vb7d(0x1)
    0xb85: vb85 = AND vb84(0xffffffffffffffffffffffffffffffffffffffff), vb69arg2
    0xb86: vb86(0x8f4ffcb1) = CONST 
    0xb8b: vb8b = CALLER 
    0xb8d: vb8d = ADDRESS 
    0xb8f: vb8f(0x40) = CONST 
    0xb91: vb91 = MLOAD vb8f(0x40)
    0xb93: vb93(0xffffffff) = CONST 
    0xb98: vb98(0x8f4ffcb1) = AND vb93(0xffffffff), vb86(0x8f4ffcb1)
    0xb99: vb99(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xbb7: vbb7(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL vb99(0x100000000000000000000000000000000000000000000000000000000), vb98(0x8f4ffcb1)
    0xbb9: MSTORE vb91, vbb7(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0xbba: vbba(0x4) = CONST 
    0xbbc: vbbc = ADD vbba(0x4), vb91
    0xbbf: vbbf(0x1) = CONST 
    0xbc1: vbc1(0xa0) = CONST 
    0xbc3: vbc3(0x2) = CONST 
    0xbc5: vbc5(0x10000000000000000000000000000000000000000) = EXP vbc3(0x2), vbc1(0xa0)
    0xbc6: vbc6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbc5(0x10000000000000000000000000000000000000000), vbbf(0x1)
    0xbc7: vbc7 = AND vbc6(0xffffffffffffffffffffffffffffffffffffffff), vb8b
    0xbc8: vbc8(0x1) = CONST 
    0xbca: vbca(0xa0) = CONST 
    0xbcc: vbcc(0x2) = CONST 
    0xbce: vbce(0x10000000000000000000000000000000000000000) = EXP vbcc(0x2), vbca(0xa0)
    0xbcf: vbcf(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbce(0x10000000000000000000000000000000000000000), vbc8(0x1)
    0xbd0: vbd0 = AND vbcf(0xffffffffffffffffffffffffffffffffffffffff), vbc7
    0xbd2: MSTORE vbbc, vbd0
    0xbd3: vbd3(0x20) = CONST 
    0xbd5: vbd5 = ADD vbd3(0x20), vbbc
    0xbd8: MSTORE vbd5, vb69arg1
    0xbd9: vbd9(0x20) = CONST 
    0xbdb: vbdb = ADD vbd9(0x20), vbd5
    0xbdd: vbdd(0x1) = CONST 
    0xbdf: vbdf(0xa0) = CONST 
    0xbe1: vbe1(0x2) = CONST 
    0xbe3: vbe3(0x10000000000000000000000000000000000000000) = EXP vbe1(0x2), vbdf(0xa0)
    0xbe4: vbe4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbe3(0x10000000000000000000000000000000000000000), vbdd(0x1)
    0xbe5: vbe5 = AND vbe4(0xffffffffffffffffffffffffffffffffffffffff), vb8d
    0xbe6: vbe6(0x1) = CONST 
    0xbe8: vbe8(0xa0) = CONST 
    0xbea: vbea(0x2) = CONST 
    0xbec: vbec(0x10000000000000000000000000000000000000000) = EXP vbea(0x2), vbe8(0xa0)
    0xbed: vbed(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbec(0x10000000000000000000000000000000000000000), vbe6(0x1)
    0xbee: vbee = AND vbed(0xffffffffffffffffffffffffffffffffffffffff), vbe5
    0xbf0: MSTORE vbdb, vbee
    0xbf1: vbf1(0x20) = CONST 
    0xbf3: vbf3 = ADD vbf1(0x20), vbdb
    0xbf5: vbf5(0x20) = CONST 
    0xbf7: vbf7 = ADD vbf5(0x20), vbf3
    0xbfa: vbfa = SUB vbf7, vbbc
    0xbfc: MSTORE vbf3, vbfa
    0xc00: vc00 = MLOAD vb69arg0
    0xc02: MSTORE vbf7, vc00
    0xc03: vc03(0x20) = CONST 
    0xc05: vc05 = ADD vc03(0x20), vbf7
    0xc09: vc09 = MLOAD vb69arg0
    0xc0b: vc0b(0x20) = CONST 
    0xc0d: vc0d = ADD vc0b(0x20), vb69arg0
    0xc12: vc12(0x0) = CONST 
    0x58fc: v58fc(0xc14) = CONST 
    0x591c: JUMP v58fc(0xc14)

    Begin block 0xc14
    prev=[0xb7c, 0xc1d], succ=[0xc1d, 0xc2c]
    =================================
    0xc14_0x0: vc14_0 = PHI vc12(0x0), vc27
    0xc17: vc17 = LT vc14_0, vc09
    0xc18: vc18 = ISZERO vc17
    0xc19: vc19(0xc2c) = CONST 
    0xc1c: JUMPI vc19(0xc2c), vc18

    Begin block 0xc1d
    prev=[0xc14], succ=[0xc14]
    =================================
    0xc1d_0x0: vc1d_0 = PHI vc12(0x0), vc27
    0xc1f: vc1f = ADD vc0d, vc1d_0
    0xc20: vc20 = MLOAD vc1f
    0xc23: vc23 = ADD vc1d_0, vc05
    0xc24: MSTORE vc23, vc20
    0xc25: vc25(0x20) = CONST 
    0xc27: vc27 = ADD vc25(0x20), vc1d_0
    0xc28: vc28(0xc14) = CONST 
    0xc2b: JUMP vc28(0xc14)

    Begin block 0xc2c
    prev=[0xc14], succ=[0xc40, 0xc59]
    =================================
    0xc35: vc35 = ADD vc09, vc05
    0xc37: vc37(0x1f) = CONST 
    0xc39: vc39 = AND vc37(0x1f), vc09
    0xc3b: vc3b = ISZERO vc39
    0xc3c: vc3c(0xc59) = CONST 
    0xc3f: JUMPI vc3c(0xc59), vc3b

    Begin block 0xc40
    prev=[0xc2c], succ=[0xc59]
    =================================
    0xc42: vc42 = SUB vc35, vc39
    0xc44: vc44 = MLOAD vc42
    0xc45: vc45(0x1) = CONST 
    0xc48: vc48(0x20) = CONST 
    0xc4a: vc4a = SUB vc48(0x20), vc39
    0xc4b: vc4b(0x100) = CONST 
    0xc4e: vc4e = EXP vc4b(0x100), vc4a
    0xc4f: vc4f = SUB vc4e, vc45(0x1)
    0xc50: vc50 = NOT vc4f
    0xc51: vc51 = AND vc50, vc44
    0xc53: MSTORE vc42, vc51
    0xc54: vc54(0x20) = CONST 
    0xc56: vc56 = ADD vc54(0x20), vc42
    0x62fc: v62fc(0xc59) = CONST 
    0x631c: JUMP v62fc(0xc59)

    Begin block 0xc59
    prev=[0xc2c, 0xc40], succ=[0xc76, 0xc7a]
    =================================
    0xc59_0x1: vc59_1 = PHI vc35, vc56
    0xc62: vc62(0x0) = CONST 
    0xc64: vc64(0x40) = CONST 
    0xc66: vc66 = MLOAD vc64(0x40)
    0xc69: vc69 = SUB vc59_1, vc66
    0xc6b: vc6b(0x0) = CONST 
    0xc6f: vc6f = EXTCODESIZE vb85
    0xc70: vc70 = ISZERO vc6f
    0xc71: vc71 = ISZERO vc70
    0xc72: vc72(0xc7a) = CONST 
    0xc75: JUMPI vc72(0xc7a), vc71

    Begin block 0xc76
    prev=[0xc59], succ=[]
    =================================
    0xc76: vc76(0x0) = CONST 
    0xc79: REVERT vc76(0x0), vc76(0x0)

    Begin block 0xc7a
    prev=[0xc59], succ=[0xc87, 0xc8b]
    =================================
    0xc7b: vc7b(0x2c6) = CONST 
    0xc7e: vc7e = GAS 
    0xc7f: vc7f = SUB vc7e, vc7b(0x2c6)
    0xc80: vc80 = CALL vc7f, vb85, vc6b(0x0), vc66, vc69, vc66, vc62(0x0)
    0xc81: vc81 = ISZERO vc80
    0xc82: vc82 = ISZERO vc81
    0xc83: vc83(0xc8b) = CONST 
    0xc86: JUMPI vc83(0xc8b), vc82

    Begin block 0xc87
    prev=[0xc7a], succ=[]
    =================================
    0xc87: vc87(0x0) = CONST 
    0xc8a: REVERT vc87(0x0), vc87(0x0)

    Begin block 0xc8b
    prev=[0xc7a], succ=[0x11705]
    =================================
    0xc8f: vc8f(0x1) = CONST 
    0x6cfc: v6cfc(0x11705) = CONST 
    0x6d1c: JUMP v6cfc(0x11705)

    Begin block 0x11705
    prev=[0xc8b], succ=[]
    =================================
    0x1170c: RETURNPRIVATE vb69arg3, vc8f(0x1)

    Begin block 0x11695
    prev=[0xb76], succ=[]
    =================================
    0x1169c: RETURNPRIVATE vb69arg3, vb6a(0x0)

}

function 0xce7(vce7arg0, vce7arg1) private {
    Begin block 0xce7
    prev=[], succ=[0xcf3, 0xcf7]
    =================================
    0xce8: vce8(0x8) = CONST 
    0xcea: vcea = SLOAD vce8(0x8)
    0xceb: vceb(0x0) = CONST 
    0xcee: vcee = GT vcea, vceb(0x0)
    0xcef: vcef(0xcf7) = CONST 
    0xcf2: JUMPI vcef(0xcf7), vcee

    Begin block 0xcf3
    prev=[0xce7], succ=[]
    =================================
    0xcf3: vcf3(0x0) = CONST 
    0xcf6: REVERT vcf3(0x0), vcf3(0x0)

    Begin block 0xcf7
    prev=[0xce7], succ=[0xd07, 0xd08]
    =================================
    0xcf8: vcf8(0x8) = CONST 
    0xcfa: vcfa = SLOAD vcf8(0x8)
    0xcfb: vcfb(0x7) = CONST 
    0xcfd: vcfd = SLOAD vcfb(0x7)
    0xcff: vcff = MUL vce7arg0, vcfd
    0xd01: vd01 = ISZERO vcfa
    0xd02: vd02 = ISZERO vd01
    0xd03: vd03(0xd08) = CONST 
    0xd06: JUMPI vd03(0xd08), vd02

    Begin block 0xd07
    prev=[0xcf7], succ=[]
    =================================
    0xd07: THROW 

    Begin block 0xd08
    prev=[0xcf7], succ=[0xd1b, 0xd1f]
    =================================
    0xd09: vd09 = DIV vcff, vcfa
    0xd0a: vd0a(0x1) = CONST 
    0xd0c: vd0c(0xa0) = CONST 
    0xd0e: vd0e(0x2) = CONST 
    0xd10: vd10(0x10000000000000000000000000000000000000000) = EXP vd0e(0x2), vd0c(0xa0)
    0xd11: vd11(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd10(0x10000000000000000000000000000000000000000), vd0a(0x1)
    0xd12: vd12 = ADDRESS 
    0xd13: vd13 = AND vd12, vd11(0xffffffffffffffffffffffffffffffffffffffff)
    0xd14: vd14 = BALANCE vd13
    0xd15: vd15 = LT vd14, vd09
    0xd16: vd16 = ISZERO vd15
    0xd17: vd17(0xd1f) = CONST 
    0xd1a: JUMPI vd17(0xd1f), vd16

    Begin block 0xd1b
    prev=[0xd08], succ=[]
    =================================
    0xd1b: vd1b(0x0) = CONST 
    0xd1e: REVERT vd1b(0x0), vd1b(0x0)

    Begin block 0xd1f
    prev=[0xd08], succ=[0xd2a]
    =================================
    0xd20: vd20(0xd2a) = CONST 
    0xd23: vd23 = CALLER 
    0xd24: vd24 = ADDRESS 
    0xd26: vd26(0x588) = CONST 
    0xd29: CALLPRIVATE vd26(0x588), vce7arg0, vd24, vd23, vd20(0xd2a)

    Begin block 0xd2a
    prev=[0xd1f], succ=[0xd47, 0xd48]
    =================================
    0xd2b: vd2b = CALLER 
    0xd2c: vd2c(0x1) = CONST 
    0xd2e: vd2e(0xa0) = CONST 
    0xd30: vd30(0x2) = CONST 
    0xd32: vd32(0x10000000000000000000000000000000000000000) = EXP vd30(0x2), vd2e(0xa0)
    0xd33: vd33(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd32(0x10000000000000000000000000000000000000000), vd2c(0x1)
    0xd34: vd34 = AND vd33(0xffffffffffffffffffffffffffffffffffffffff), vd2b
    0xd35: vd35(0x8fc) = CONST 
    0xd38: vd38(0x8) = CONST 
    0xd3a: vd3a = SLOAD vd38(0x8)
    0xd3b: vd3b(0x7) = CONST 
    0xd3d: vd3d = SLOAD vd3b(0x7)
    0xd3f: vd3f = MUL vce7arg0, vd3d
    0xd41: vd41 = ISZERO vd3a
    0xd42: vd42 = ISZERO vd41
    0xd43: vd43(0xd48) = CONST 
    0xd46: JUMPI vd43(0xd48), vd42

    Begin block 0xd47
    prev=[0xd2a], succ=[]
    =================================
    0xd47: THROW 

    Begin block 0xd48
    prev=[0xd2a], succ=[0xd6a, 0x116bc]
    =================================
    0xd49: vd49 = DIV vd3f, vd3a
    0xd4c: vd4c = ISZERO vd49
    0xd4d: vd4d = MUL vd4c, vd35(0x8fc)
    0xd4f: vd4f(0x40) = CONST 
    0xd51: vd51 = MLOAD vd4f(0x40)
    0xd52: vd52(0x0) = CONST 
    0xd54: vd54(0x40) = CONST 
    0xd56: vd56 = MLOAD vd54(0x40)
    0xd59: vd59 = SUB vd51, vd56
    0xd5e: vd5e = CALL vd4d, vd34, vd49, vd56, vd59, vd56, vd52(0x0)
    0xd64: vd64 = ISZERO vd5e
    0xd65: vd65 = ISZERO vd64
    0xd66: vd66(0x116bc) = CONST 
    0xd69: JUMPI vd66(0x116bc), vd65

    Begin block 0xd6a
    prev=[0xd48], succ=[]
    =================================
    0xd6a: vd6a(0x0) = CONST 
    0xd6d: REVERT vd6a(0x0), vd6a(0x0)

    Begin block 0x116bc
    prev=[0xd48], succ=[]
    =================================
    0x116be: RETURNPRIVATE vce7arg1

}

