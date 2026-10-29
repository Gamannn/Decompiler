// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1158
// Public functions (29):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   changeTokenInformation(string,string)  [0x6e5320d1]
//   changeUpgradeAgent(address)  [0xa104dcd4]
//   changeUpgradeMaster(address)  [0xea56a44d]
//   decimals()  [0x313ce567]
//   decreaseApproval(address,uint256)  [0x66188463]
//   fallback()  [0x00000000]
//   forceUpgrade(address[])  [0x3c3ad016]
//   freezeTransfer()  [0x875606a1]
//   freezeUpgrade()  [0xb662a73c]
//   increaseApproval(address,uint256)  [0xd73dd623]
//   isTradable()  [0x5074449d]
//   isUpgradable()  [0x5479d940]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   totalUpgraded()  [0xc752ff62]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   transferToContract(address,uint256)  [0x80cecea9]
//   unfreezeTransfer()  [0xd445cc78]
//   unfreezeUpgrade()  [0xf950db2b]
//   upgrade()  [0xd55ec697]
//   upgradeAgent()  [0x5de4ccb0]
//   upgradeMaster()  [0x600440cb]
// Storage (12 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
//   slot 0x8, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x8_20_20]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xa_0_0]
// Access-guarded functions (8):
//   changeTokenInformation(string,string) guarded by stor0x0_0_19 [owner/access-guarded]
//   changeUpgradeAgent(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   changeUpgradeMaster(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   freezeTransfer() guarded by stor0x0_0_19 [owner/access-guarded]
//   freezeUpgrade() guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   unfreezeTransfer() guarded by stor0x0_0_19 [owner/access-guarded]
//   unfreezeUpgrade() guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x439cc]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x317cc: v317cc(0x439cc) = CONST 
    0x317ec: JUMPI v317cc(0x439cc), v8

    Begin block 0xd
    prev=[0x0], succ=[0x27, 0x443cc]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0xe0) = CONST 
    0x14: v14(0x2) = CONST 
    0x16: v16(0x100000000000000000000000000000000000000000000000000000000) = EXP v14(0x2), v12(0xe0)
    0x17: v17(0x0) = CONST 
    0x19: v19 = CALLDATALOAD v17(0x0)
    0x1a: v1a = DIV v19, v16(0x100000000000000000000000000000000000000000000000000000000)
    0x1b: v1b = AND v1a, vd(0xffffffff)
    0x1c: v1c(0x6fdde03) = CONST 
    0x22: v22 = EQ v1b, v1c(0x6fdde03)
    0x321cc: v321cc(0x443cc) = CONST 
    0x321ec: JUMPI v321cc(0x443cc), v22

    Begin block 0x27
    prev=[0xd], succ=[0x32, 0x44dcc]
    =================================
    0x28: v28(0x95ea7b3) = CONST 
    0x2d: v2d = EQ v28(0x95ea7b3), v1b
    0x32bcc: v32bcc(0x44dcc) = CONST 
    0x32bec: JUMPI v32bcc(0x44dcc), v2d

    Begin block 0x32
    prev=[0x27], succ=[0x3d, 0x457cc]
    =================================
    0x33: v33(0x18160ddd) = CONST 
    0x38: v38 = EQ v33(0x18160ddd), v1b
    0x335cc: v335cc(0x457cc) = CONST 
    0x335ec: JUMPI v335cc(0x457cc), v38

    Begin block 0x3d
    prev=[0x32], succ=[0x48, 0x461cc]
    =================================
    0x3e: v3e(0x23b872dd) = CONST 
    0x43: v43 = EQ v3e(0x23b872dd), v1b
    0x33fcc: v33fcc(0x461cc) = CONST 
    0x33fec: JUMPI v33fcc(0x461cc), v43

    Begin block 0x48
    prev=[0x3d], succ=[0x53, 0x46bcc]
    =================================
    0x49: v49(0x313ce567) = CONST 
    0x4e: v4e = EQ v49(0x313ce567), v1b
    0x349cc: v349cc(0x46bcc) = CONST 
    0x349ec: JUMPI v349cc(0x46bcc), v4e

    Begin block 0x53
    prev=[0x48], succ=[0x5e, 0x475cc]
    =================================
    0x54: v54(0x3c3ad016) = CONST 
    0x59: v59 = EQ v54(0x3c3ad016), v1b
    0x353cc: v353cc(0x475cc) = CONST 
    0x353ec: JUMPI v353cc(0x475cc), v59

    Begin block 0x5e
    prev=[0x53], succ=[0x69, 0x47fcc]
    =================================
    0x5f: v5f(0x5074449d) = CONST 
    0x64: v64 = EQ v5f(0x5074449d), v1b
    0x35dcc: v35dcc(0x47fcc) = CONST 
    0x35dec: JUMPI v35dcc(0x47fcc), v64

    Begin block 0x69
    prev=[0x5e], succ=[0x74, 0x489cc]
    =================================
    0x6a: v6a(0x5479d940) = CONST 
    0x6f: v6f = EQ v6a(0x5479d940), v1b
    0x367cc: v367cc(0x489cc) = CONST 
    0x367ec: JUMPI v367cc(0x489cc), v6f

    Begin block 0x74
    prev=[0x69], succ=[0x7f, 0x493cc]
    =================================
    0x75: v75(0x5de4ccb0) = CONST 
    0x7a: v7a = EQ v75(0x5de4ccb0), v1b
    0x371cc: v371cc(0x493cc) = CONST 
    0x371ec: JUMPI v371cc(0x493cc), v7a

    Begin block 0x7f
    prev=[0x74], succ=[0x8a, 0x49dcc]
    =================================
    0x80: v80(0x600440cb) = CONST 
    0x85: v85 = EQ v80(0x600440cb), v1b
    0x37bcc: v37bcc(0x49dcc) = CONST 
    0x37bec: JUMPI v37bcc(0x49dcc), v85

    Begin block 0x8a
    prev=[0x7f], succ=[0x95, 0x4a7cc]
    =================================
    0x8b: v8b(0x66188463) = CONST 
    0x90: v90 = EQ v8b(0x66188463), v1b
    0x385cc: v385cc(0x4a7cc) = CONST 
    0x385ec: JUMPI v385cc(0x4a7cc), v90

    Begin block 0x95
    prev=[0x8a], succ=[0xa0, 0x4b1cc]
    =================================
    0x96: v96(0x6e5320d1) = CONST 
    0x9b: v9b = EQ v96(0x6e5320d1), v1b
    0x38fcc: v38fcc(0x4b1cc) = CONST 
    0x38fec: JUMPI v38fcc(0x4b1cc), v9b

    Begin block 0xa0
    prev=[0x95], succ=[0xab, 0x4bbcc]
    =================================
    0xa1: va1(0x70a08231) = CONST 
    0xa6: va6 = EQ va1(0x70a08231), v1b
    0x399cc: v399cc(0x4bbcc) = CONST 
    0x399ec: JUMPI v399cc(0x4bbcc), va6

    Begin block 0xab
    prev=[0xa0], succ=[0xb6, 0x4c5cc]
    =================================
    0xac: vac(0x80cecea9) = CONST 
    0xb1: vb1 = EQ vac(0x80cecea9), v1b
    0x3a3cc: v3a3cc(0x4c5cc) = CONST 
    0x3a3ec: JUMPI v3a3cc(0x4c5cc), vb1

    Begin block 0xb6
    prev=[0xab], succ=[0xc1, 0x4cfcc]
    =================================
    0xb7: vb7(0x875606a1) = CONST 
    0xbc: vbc = EQ vb7(0x875606a1), v1b
    0x3adcc: v3adcc(0x4cfcc) = CONST 
    0x3adec: JUMPI v3adcc(0x4cfcc), vbc

    Begin block 0xc1
    prev=[0xb6], succ=[0xcc, 0x4d9cc]
    =================================
    0xc2: vc2(0x8da5cb5b) = CONST 
    0xc7: vc7 = EQ vc2(0x8da5cb5b), v1b
    0x3b7cc: v3b7cc(0x4d9cc) = CONST 
    0x3b7ec: JUMPI v3b7cc(0x4d9cc), vc7

    Begin block 0xcc
    prev=[0xc1], succ=[0xd7, 0x4e3cc]
    =================================
    0xcd: vcd(0x95d89b41) = CONST 
    0xd2: vd2 = EQ vcd(0x95d89b41), v1b
    0x3c1cc: v3c1cc(0x4e3cc) = CONST 
    0x3c1ec: JUMPI v3c1cc(0x4e3cc), vd2

    Begin block 0xd7
    prev=[0xcc], succ=[0xe2, 0x4edcc]
    =================================
    0xd8: vd8(0xa104dcd4) = CONST 
    0xdd: vdd = EQ vd8(0xa104dcd4), v1b
    0x3cbcc: v3cbcc(0x4edcc) = CONST 
    0x3cbec: JUMPI v3cbcc(0x4edcc), vdd

    Begin block 0xe2
    prev=[0xd7], succ=[0xed, 0x4f7cc]
    =================================
    0xe3: ve3(0xa9059cbb) = CONST 
    0xe8: ve8 = EQ ve3(0xa9059cbb), v1b
    0x3d5cc: v3d5cc(0x4f7cc) = CONST 
    0x3d5ec: JUMPI v3d5cc(0x4f7cc), ve8

    Begin block 0xed
    prev=[0xe2], succ=[0xf8, 0x501cc]
    =================================
    0xee: vee(0xb662a73c) = CONST 
    0xf3: vf3 = EQ vee(0xb662a73c), v1b
    0x3dfcc: v3dfcc(0x501cc) = CONST 
    0x3dfec: JUMPI v3dfcc(0x501cc), vf3

    Begin block 0xf8
    prev=[0xed], succ=[0x103, 0x50bcc]
    =================================
    0xf9: vf9(0xc752ff62) = CONST 
    0xfe: vfe = EQ vf9(0xc752ff62), v1b
    0x3e9cc: v3e9cc(0x50bcc) = CONST 
    0x3e9ec: JUMPI v3e9cc(0x50bcc), vfe

    Begin block 0x103
    prev=[0xf8], succ=[0x10e, 0x515cc]
    =================================
    0x104: v104(0xd445cc78) = CONST 
    0x109: v109 = EQ v104(0xd445cc78), v1b
    0x3f3cc: v3f3cc(0x515cc) = CONST 
    0x3f3ec: JUMPI v3f3cc(0x515cc), v109

    Begin block 0x10e
    prev=[0x103], succ=[0x119, 0x51fcc]
    =================================
    0x10f: v10f(0xd55ec697) = CONST 
    0x114: v114 = EQ v10f(0xd55ec697), v1b
    0x3fdcc: v3fdcc(0x51fcc) = CONST 
    0x3fdec: JUMPI v3fdcc(0x51fcc), v114

    Begin block 0x119
    prev=[0x10e], succ=[0x124, 0x529cc]
    =================================
    0x11a: v11a(0xd73dd623) = CONST 
    0x11f: v11f = EQ v11a(0xd73dd623), v1b
    0x407cc: v407cc(0x529cc) = CONST 
    0x407ec: JUMPI v407cc(0x529cc), v11f

    Begin block 0x124
    prev=[0x119], succ=[0x12f, 0x533cc]
    =================================
    0x125: v125(0xdd62ed3e) = CONST 
    0x12a: v12a = EQ v125(0xdd62ed3e), v1b
    0x411cc: v411cc(0x533cc) = CONST 
    0x411ec: JUMPI v411cc(0x533cc), v12a

    Begin block 0x12f
    prev=[0x124], succ=[0x13a, 0x53dcc]
    =================================
    0x130: v130(0xea56a44d) = CONST 
    0x135: v135 = EQ v130(0xea56a44d), v1b
    0x41bcc: v41bcc(0x53dcc) = CONST 
    0x41bec: JUMPI v41bcc(0x53dcc), v135

    Begin block 0x13a
    prev=[0x12f], succ=[0x145, 0x547cc]
    =================================
    0x13b: v13b(0xf2fde38b) = CONST 
    0x140: v140 = EQ v13b(0xf2fde38b), v1b
    0x425cc: v425cc(0x547cc) = CONST 
    0x425ec: JUMPI v425cc(0x547cc), v140

    Begin block 0x145
    prev=[0x13a], succ=[0x439cc, 0x551cc]
    =================================
    0x146: v146(0xf950db2b) = CONST 
    0x14b: v14b = EQ v146(0xf950db2b), v1b
    0x42fcc: v42fcc(0x551cc) = CONST 
    0x42fec: JUMPI v42fcc(0x551cc), v14b

    Begin block 0x439cc
    prev=[0x0, 0x145], succ=[]
    =================================
    0x439ec: v439ec(0x150) = CONST 
    0x43a0c: CALLPRIVATE v439ec(0x150)

    Begin block 0x551cc
    prev=[0x145], succ=[]
    =================================
    0x551ec: v551ec(0x585) = CONST 
    0x5520c: CALLPRIVATE v551ec(0x585)

    Begin block 0x547cc
    prev=[0x13a], succ=[]
    =================================
    0x547ec: v547ec(0x566) = CONST 
    0x5480c: CALLPRIVATE v547ec(0x566)

    Begin block 0x53dcc
    prev=[0x12f], succ=[]
    =================================
    0x53dec: v53dec(0x547) = CONST 
    0x53e0c: CALLPRIVATE v53dec(0x547)

    Begin block 0x533cc
    prev=[0x124], succ=[]
    =================================
    0x533ec: v533ec(0x522) = CONST 
    0x5340c: CALLPRIVATE v533ec(0x522)

    Begin block 0x529cc
    prev=[0x119], succ=[]
    =================================
    0x529ec: v529ec(0x500) = CONST 
    0x52a0c: CALLPRIVATE v529ec(0x500)

    Begin block 0x51fcc
    prev=[0x10e], succ=[]
    =================================
    0x51fec: v51fec(0x4ed) = CONST 
    0x5200c: CALLPRIVATE v51fec(0x4ed)

    Begin block 0x515cc
    prev=[0x103], succ=[]
    =================================
    0x515ec: v515ec(0x4da) = CONST 
    0x5160c: CALLPRIVATE v515ec(0x4da)

    Begin block 0x50bcc
    prev=[0xf8], succ=[]
    =================================
    0x50bec: v50bec(0x4c7) = CONST 
    0x50c0c: CALLPRIVATE v50bec(0x4c7)

    Begin block 0x501cc
    prev=[0xed], succ=[]
    =================================
    0x501ec: v501ec(0x4b4) = CONST 
    0x5020c: CALLPRIVATE v501ec(0x4b4)

    Begin block 0x4f7cc
    prev=[0xe2], succ=[]
    =================================
    0x4f7ec: v4f7ec(0x492) = CONST 
    0x4f80c: CALLPRIVATE v4f7ec(0x492)

    Begin block 0x4edcc
    prev=[0xd7], succ=[]
    =================================
    0x4edec: v4edec(0x473) = CONST 
    0x4ee0c: CALLPRIVATE v4edec(0x473)

    Begin block 0x4e3cc
    prev=[0xcc], succ=[]
    =================================
    0x4e3ec: v4e3ec(0x460) = CONST 
    0x4e40c: CALLPRIVATE v4e3ec(0x460)

    Begin block 0x4d9cc
    prev=[0xc1], succ=[]
    =================================
    0x4d9ec: v4d9ec(0x44d) = CONST 
    0x4da0c: CALLPRIVATE v4d9ec(0x44d)

    Begin block 0x4cfcc
    prev=[0xb6], succ=[]
    =================================
    0x4cfec: v4cfec(0x43a) = CONST 
    0x4d00c: CALLPRIVATE v4cfec(0x43a)

    Begin block 0x4c5cc
    prev=[0xab], succ=[]
    =================================
    0x4c5ec: v4c5ec(0x418) = CONST 
    0x4c60c: CALLPRIVATE v4c5ec(0x418)

    Begin block 0x4bbcc
    prev=[0xa0], succ=[]
    =================================
    0x4bbec: v4bbec(0x3f9) = CONST 
    0x4bc0c: CALLPRIVATE v4bbec(0x3f9)

    Begin block 0x4b1cc
    prev=[0x95], succ=[]
    =================================
    0x4b1ec: v4b1ec(0x366) = CONST 
    0x4b20c: CALLPRIVATE v4b1ec(0x366)

    Begin block 0x4a7cc
    prev=[0x8a], succ=[]
    =================================
    0x4a7ec: v4a7ec(0x344) = CONST 
    0x4a80c: CALLPRIVATE v4a7ec(0x344)

    Begin block 0x49dcc
    prev=[0x7f], succ=[]
    =================================
    0x49dec: v49dec(0x331) = CONST 
    0x49e0c: CALLPRIVATE v49dec(0x331)

    Begin block 0x493cc
    prev=[0x74], succ=[]
    =================================
    0x493ec: v493ec(0x302) = CONST 
    0x4940c: CALLPRIVATE v493ec(0x302)

    Begin block 0x489cc
    prev=[0x69], succ=[]
    =================================
    0x489ec: v489ec(0x2ef) = CONST 
    0x48a0c: CALLPRIVATE v489ec(0x2ef)

    Begin block 0x47fcc
    prev=[0x5e], succ=[]
    =================================
    0x47fec: v47fec(0x2dc) = CONST 
    0x4800c: CALLPRIVATE v47fec(0x2dc)

    Begin block 0x475cc
    prev=[0x53], succ=[]
    =================================
    0x475ec: v475ec(0x28b) = CONST 
    0x4760c: CALLPRIVATE v475ec(0x28b)

    Begin block 0x46bcc
    prev=[0x48], succ=[]
    =================================
    0x46bec: v46bec(0x262) = CONST 
    0x46c0c: CALLPRIVATE v46bec(0x262)

    Begin block 0x461cc
    prev=[0x3d], succ=[]
    =================================
    0x461ec: v461ec(0x23a) = CONST 
    0x4620c: CALLPRIVATE v461ec(0x23a)

    Begin block 0x457cc
    prev=[0x32], succ=[]
    =================================
    0x457ec: v457ec(0x215) = CONST 
    0x4580c: CALLPRIVATE v457ec(0x215)

    Begin block 0x44dcc
    prev=[0x27], succ=[]
    =================================
    0x44dec: v44dec(0x1df) = CONST 
    0x44e0c: CALLPRIVATE v44dec(0x1df)

    Begin block 0x443cc
    prev=[0xd], succ=[]
    =================================
    0x443ec: v443ec(0x155) = CONST 
    0x4440c: CALLPRIVATE v443ec(0x155)

}

function 0x12f1(v12f1arg0, v12f1arg1, v12f1arg2) private {
    Begin block 0x12f1
    prev=[], succ=[0x12fc, 0x12fd]
    =================================
    0x12f2: v12f2(0x0) = CONST 
    0x12f6: v12f6 = GT v12f1arg0, v12f1arg1
    0x12f7: v12f7 = ISZERO v12f6
    0x12f8: v12f8(0x12fd) = CONST 
    0x12fb: JUMPI v12f8(0x12fd), v12f7

    Begin block 0x12fc
    prev=[0x12f1], succ=[]
    =================================
    0x12fc: THROW 

    Begin block 0x12fd
    prev=[0x12f1], succ=[]
    =================================
    0x1300: v1300 = SUB v12f1arg1, v12f1arg0
    0x1302: RETURNPRIVATE v12f1arg2, v1300

}

function 0x1303(v1303arg0, v1303arg1, v1303arg2) private {
    Begin block 0x1303
    prev=[], succ=[0x1311, 0x18b63]
    =================================
    0x1304: v1304(0x0) = CONST 
    0x1308: v1308 = ADD v1303arg0, v1303arg1
    0x130b: v130b = LT v1308, v1303arg1
    0x130c: v130c = ISZERO v130b
    0x130d: v130d(0x18b63) = CONST 
    0x1310: JUMPI v130d(0x18b63), v130c

    Begin block 0x1311
    prev=[0x1303], succ=[]
    =================================
    0x1311: THROW 

    Begin block 0x18b63
    prev=[0x1303], succ=[]
    =================================
    0x18b69: RETURNPRIVATE v1303arg2, v1308

}

function 0x14a5(v14a5arg0, v14a5arg1, v14a5arg2, v14a5arg3) private {
    Begin block 0x14a5
    prev=[], succ=[0x14d6, 0x14e6]
    =================================
    0x14a8: v14a8 = SLOAD v14a5arg2
    0x14a9: v14a9(0x1) = CONST 
    0x14ac: v14ac(0x1) = CONST 
    0x14ae: v14ae = AND v14ac(0x1), v14a8
    0x14af: v14af = ISZERO v14ae
    0x14b0: v14b0(0x100) = CONST 
    0x14b3: v14b3 = MUL v14b0(0x100), v14af
    0x14b4: v14b4 = SUB v14b3, v14a9(0x1)
    0x14b5: v14b5 = AND v14b4, v14a8
    0x14b6: v14b6(0x2) = CONST 
    0x14b9: v14b9 = DIV v14b5, v14b6(0x2)
    0x14bb: v14bb(0x0) = CONST 
    0x14bd: MSTORE v14bb(0x0), v14a5arg2
    0x14be: v14be(0x20) = CONST 
    0x14c0: v14c0(0x0) = CONST 
    0x14c2: v14c2 = SHA3 v14c0(0x0), v14be(0x20)
    0x14c4: v14c4(0x1f) = CONST 
    0x14c6: v14c6 = ADD v14c4(0x1f), v14b9
    0x14c7: v14c7(0x20) = CONST 
    0x14ca: v14ca = DIV v14c6, v14c7(0x20)
    0x14cc: v14cc = ADD v14c2, v14ca
    0x14cf: v14cf(0x1f) = CONST 
    0x14d1: v14d1 = LT v14cf(0x1f), v14a5arg0
    0x14d2: v14d2(0x14e6) = CONST 
    0x14d5: JUMPI v14d2(0x14e6), v14d1

    Begin block 0x14d6
    prev=[0x14a5], succ=[0x1513]
    =================================
    0x14d7: v14d7 = MLOAD v14a5arg1
    0x14d8: v14d8(0xff) = CONST 
    0x14da: v14da(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v14d8(0xff)
    0x14db: v14db = AND v14da(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v14d7
    0x14de: v14de = ADD v14a5arg0, v14a5arg0
    0x14df: v14df = OR v14de, v14db
    0x14e1: SSTORE v14a5arg2, v14df
    0x14e2: v14e2(0x1513) = CONST 
    0x14e5: JUMP v14e2(0x1513)

    Begin block 0x1513
    prev=[0x14e6, 0x14f8, 0x14d6], succ=[0x18b89]
    =================================
    0x1513_0x1: v1513_1 = PHI v14c2, v150d
    0x1515: v1515(0x18b89) = CONST 
    0x151b: v151b(0x1523) = CONST 
    0x151e: v151e_0 = CALLPRIVATE v151b(0x1523), v1513_1, v14cc, v1515(0x18b89)

    Begin block 0x18b89
    prev=[0x1513], succ=[]
    =================================
    0x18b8c: RETURNPRIVATE v14a5arg3, v14a5arg2

    Begin block 0x14e6
    prev=[0x14a5], succ=[0x14f5, 0x1513]
    =================================
    0x14e9: v14e9 = ADD v14a5arg0, v14a5arg0
    0x14ea: v14ea(0x1) = CONST 
    0x14ec: v14ec = ADD v14ea(0x1), v14e9
    0x14ee: SSTORE v14a5arg2, v14ec
    0x14f0: v14f0 = ISZERO v14a5arg0
    0x14f1: v14f1(0x1513) = CONST 
    0x14f4: JUMPI v14f1(0x1513), v14f0

    Begin block 0x14f5
    prev=[0x14e6], succ=[0x14f8]
    =================================
    0x14f7: v14f7 = ADD v14a5arg1, v14a5arg0
    0x8ef2: v8ef2(0x14f8) = CONST 
    0x8f12: JUMP v8ef2(0x14f8)

    Begin block 0x14f8
    prev=[0x14f5, 0x1501], succ=[0x1501, 0x1513]
    =================================
    0x14f8_0x2: v14f8_2 = PHI v1508, v14a5arg1
    0x14fb: v14fb = GT v14f7, v14f8_2
    0x14fc: v14fc = ISZERO v14fb
    0x14fd: v14fd(0x1513) = CONST 
    0x1500: JUMPI v14fd(0x1513), v14fc

    Begin block 0x1501
    prev=[0x14f8], succ=[0x14f8]
    =================================
    0x1501_0x1: v1501_1 = PHI v14c2, v150d
    0x1501_0x2: v1501_2 = PHI v1508, v14a5arg1
    0x1502: v1502 = MLOAD v1501_2
    0x1504: SSTORE v1501_1, v1502
    0x1506: v1506(0x20) = CONST 
    0x1508: v1508 = ADD v1506(0x20), v1501_2
    0x150b: v150b(0x1) = CONST 
    0x150d: v150d = ADD v150b(0x1), v1501_1
    0x150f: v150f(0x14f8) = CONST 
    0x1512: JUMP v150f(0x14f8)

}

function fallback()() public {
    Begin block 0x150
    prev=[], succ=[]
    =================================
    0x151: v151(0x0) = CONST 
    0x154: REVERT v151(0x0), v151(0x0)

}

function 0x1523(v1523arg0, v1523arg1, v1523arg2) private {
    Begin block 0x1523
    prev=[], succ=[0x153d]
    =================================
    0x1524: v1524(0x153d) = CONST 
    0x98f2: v98f2(0x1529) = CONST 
    0x9912: v9912_0 = CALLPRIVATE v98f2(0x1529), v1523arg0, v1523arg1, v1524(0x153d)

    Begin block 0x153d
    prev=[0x1523], succ=[]
    =================================
    0x153f: RETURNPRIVATE v1523arg2, v9912_0

}

function 0x1529(v1529arg0, v1529arg1, v1529arg2) private {
    Begin block 0x1529
    prev=[0x1532], succ=[0x1532, 0x18bac]
    =================================
    0x1529_0x0: v1529_0 = PHI v1538, v1529arg0
    0x152c: v152c = GT v1529arg1, v1529_0
    0x152d: v152d = ISZERO v152c
    0x152e: v152e(0x18bac) = CONST 
    0x1531: JUMPI v152e(0x18bac), v152d

    Begin block 0x1532
    prev=[0x1529], succ=[0x1529]
    =================================
    0x1532: v1532(0x0) = CONST 
    0x1532_0x0: v1532_0 = PHI v1538, v1529arg0
    0x1535: SSTORE v1532_0, v1532(0x0)
    0x1536: v1536(0x1) = CONST 
    0x1538: v1538 = ADD v1536(0x1), v1532_0
    0x1539: v1539(0x1529) = CONST 
    0x153c: JUMP v1539(0x1529)

    Begin block 0x1529
    prev=[0x1532], succ=[0x1532, 0x18bac]
    =================================
    0x1529_0x0: v1529_0 = PHI v1538, v1529arg0
    0x152c: v152c = GT v1529arg1, v1529_0
    0x152d: v152d = ISZERO v152c
    0x152e: v152e(0x18bac) = CONST 
    0x1531: JUMPI v152e(0x18bac), v152d

    Begin block 0x18bac
    prev=[0x1529], succ=[]
    =================================
    0x18baf: RETURNPRIVATE v1529arg2, v1529arg1

}

function name()() public {
    Begin block 0x155
    prev=[], succ=[0x15c, 0x160]
    =================================
    0x156: v156 = CALLVALUE 
    0x157: v157 = ISZERO v156
    0x158: v158(0x160) = CONST 
    0x15b: JUMPI v158(0x160), v157

    Begin block 0x15c
    prev=[0x155], succ=[]
    =================================
    0x15c: v15c(0x0) = CONST 
    0x15f: REVERT v15c(0x0), v15c(0x0)

    Begin block 0x160
    prev=[0x155], succ=[0x13244]
    =================================
    0x161: v161(0x13244) = CONST 
    0x164: v164(0x598) = CONST 
    0x167: v167_0, v167_1 = CALLPRIVATE v164(0x598), v161(0x13244)

    Begin block 0x13244
    prev=[0x160], succ=[0x18c0x155]
    =================================
    0x13245: v13245(0x40) = CONST 
    0x13247: v13247 = MLOAD v13245(0x40)
    0x13248: v13248(0x20) = CONST 
    0x1324c: MSTORE v13247, v13248(0x20)
    0x13250: v13250 = ADD v13247, v13248(0x20)
    0x13254: v13254 = MLOAD v167_0
    0x13256: MSTORE v13250, v13254
    0x13257: v13257(0x20) = CONST 
    0x13259: v13259 = ADD v13257(0x20), v13250
    0x1325d: v1325d = MLOAD v167_0
    0x1325f: v1325f(0x20) = CONST 
    0x13261: v13261 = ADD v1325f(0x20), v167_0
    0x13266: v13266(0x0) = CONST 
    0x15bce: v15bce(0x18c) = CONST 
    0x15bee: JUMP v15bce(0x18c)

    Begin block 0x18c0x155
    prev=[0x13244, 0x1950x155], succ=[0x1a40x155, 0x1950x155]
    =================================
    0x18c0x155_0x0: v18c155_0 = PHI v13266(0x0), v15519f
    0x18f0x155: v15518f = LT v18c155_0, v1325d
    0x1900x155: v155190 = ISZERO v15518f
    0x1910x155: v155191(0x1a4) = CONST 
    0x1940x155: JUMPI v155191(0x1a4), v155190

    Begin block 0x1a40x155
    prev=[0x18c0x155], succ=[0x1d10x155, 0x1b80x155]
    =================================
    0x1ad0x155: v1551ad = ADD v1325d, v13259
    0x1af0x155: v1551af(0x1f) = CONST 
    0x1b10x155: v1551b1 = AND v1551af(0x1f), v1325d
    0x1b30x155: v1551b3 = ISZERO v1551b1
    0x1b40x155: v1551b4(0x1d1) = CONST 
    0x1b70x155: JUMPI v1551b4(0x1d1), v1551b3

    Begin block 0x1d10x155
    prev=[0x1a40x155, 0x1b80x155], succ=[]
    =================================
    0x1d10x155_0x1: v1d1155_1 = PHI v1551ce, v1551ad
    0x1d70x155: v1551d7(0x40) = CONST 
    0x1d90x155: v1551d9 = MLOAD v1551d7(0x40)
    0x1dc0x155: v1551dc = SUB v1d1155_1, v1551d9
    0x1de0x155: RETURN v1551d9, v1551dc

    Begin block 0x1b80x155
    prev=[0x1a40x155], succ=[0x1d10x155]
    =================================
    0x1ba0x155: v1551ba = SUB v1551ad, v1551b1
    0x1bc0x155: v1551bc = MLOAD v1551ba
    0x1bd0x155: v1551bd(0x1) = CONST 
    0x1c00x155: v1551c0(0x20) = CONST 
    0x1c20x155: v1551c2 = SUB v1551c0(0x20), v1551b1
    0x1c30x155: v1551c3(0x100) = CONST 
    0x1c60x155: v1551c6 = EXP v1551c3(0x100), v1551c2
    0x1c70x155: v1551c7 = SUB v1551c6, v1551bd(0x1)
    0x1c80x155: v1551c8 = NOT v1551c7
    0x1c90x155: v1551c9 = AND v1551c8, v1551bc
    0x1cb0x155: MSTORE v1551ba, v1551c9
    0x1cc0x155: v1551cc(0x20) = CONST 
    0x1ce0x155: v1551ce = ADD v1551cc(0x20), v1551ba
    0x34f20x155: v15534f2(0x1d1) = CONST 
    0x35120x155: JUMP v15534f2(0x1d1)

    Begin block 0x1950x155
    prev=[0x18c0x155], succ=[0x18c0x155]
    =================================
    0x1950x155_0x0: v195155_0 = PHI v13266(0x0), v15519f
    0x1970x155: v155197 = ADD v13261, v195155_0
    0x1980x155: v155198 = MLOAD v155197
    0x19b0x155: v15519b = ADD v195155_0, v13259
    0x19c0x155: MSTORE v15519b, v155198
    0x19d0x155: v15519d(0x20) = CONST 
    0x19f0x155: v15519f = ADD v15519d(0x20), v195155_0
    0x1a00x155: v1551a0(0x18c) = CONST 
    0x1a30x155: JUMP v1551a0(0x18c)

}

function approve(address,uint256)() public {
    Begin block 0x1df
    prev=[], succ=[0x1e6, 0x1ea]
    =================================
    0x1e0: v1e0 = CALLVALUE 
    0x1e1: v1e1 = ISZERO v1e0
    0x1e2: v1e2(0x1ea) = CONST 
    0x1e5: JUMPI v1e2(0x1ea), v1e1

    Begin block 0x1e6
    prev=[0x1df], succ=[]
    =================================
    0x1e6: v1e6(0x0) = CONST 
    0x1e9: REVERT v1e6(0x0), v1e6(0x0)

    Begin block 0x1ea
    prev=[0x1df], succ=[0x15c0e]
    =================================
    0x1eb: v1eb(0x15c0e) = CONST 
    0x1ee: v1ee(0x1) = CONST 
    0x1f0: v1f0(0xa0) = CONST 
    0x1f2: v1f2(0x2) = CONST 
    0x1f4: v1f4(0x10000000000000000000000000000000000000000) = EXP v1f2(0x2), v1f0(0xa0)
    0x1f5: v1f5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f4(0x10000000000000000000000000000000000000000), v1ee(0x1)
    0x1f6: v1f6(0x4) = CONST 
    0x1f8: v1f8 = CALLDATALOAD v1f6(0x4)
    0x1f9: v1f9 = AND v1f8, v1f5(0xffffffffffffffffffffffffffffffffffffffff)
    0x1fa: v1fa(0x24) = CONST 
    0x1fc: v1fc = CALLDATALOAD v1fa(0x24)
    0x1fd: v1fd(0x636) = CONST 
    0x200: v200_0 = CALLPRIVATE v1fd(0x636), v1fc, v1f9, v1eb(0x15c0e)

    Begin block 0x15c0e
    prev=[0x1ea], succ=[]
    =================================
    0x15c0f: v15c0f(0x40) = CONST 
    0x15c11: v15c11 = MLOAD v15c0f(0x40)
    0x15c13: v15c13 = ISZERO v200_0
    0x15c14: v15c14 = ISZERO v15c13
    0x15c16: MSTORE v15c11, v15c14
    0x15c17: v15c17(0x20) = CONST 
    0x15c19: v15c19 = ADD v15c17(0x20), v15c11
    0x15c1a: v15c1a(0x40) = CONST 
    0x15c1c: v15c1c = MLOAD v15c1a(0x40)
    0x15c1f: v15c1f = SUB v15c19, v15c1c
    0x15c21: RETURN v15c1c, v15c1f

}

function totalSupply()() public {
    Begin block 0x215
    prev=[], succ=[0x21c, 0x220]
    =================================
    0x216: v216 = CALLVALUE 
    0x217: v217 = ISZERO v216
    0x218: v218(0x220) = CONST 
    0x21b: JUMPI v218(0x220), v217

    Begin block 0x21c
    prev=[0x215], succ=[]
    =================================
    0x21c: v21c(0x0) = CONST 
    0x21f: REVERT v21c(0x0), v21c(0x0)

    Begin block 0x220
    prev=[0x215], succ=[0x65b]
    =================================
    0x221: v221(0x15c41) = CONST 
    0x224: v224(0x65b) = CONST 
    0x227: JUMP v224(0x65b)

    Begin block 0x65b
    prev=[0x220], succ=[0x15c41]
    =================================
    0x65c: v65c(0x4) = CONST 
    0x65e: v65e = SLOAD v65c(0x4)
    0x660: JUMP v221(0x15c41)

    Begin block 0x15c41
    prev=[0x65b], succ=[]
    =================================
    0x15c42: v15c42(0x40) = CONST 
    0x15c44: v15c44 = MLOAD v15c42(0x40)
    0x15c47: MSTORE v15c44, v65e
    0x15c48: v15c48(0x20) = CONST 
    0x15c4a: v15c4a = ADD v15c48(0x20), v15c44
    0x15c4b: v15c4b(0x40) = CONST 
    0x15c4d: v15c4d = MLOAD v15c4b(0x40)
    0x15c50: v15c50 = SUB v15c4a, v15c4d
    0x15c52: RETURN v15c4d, v15c50

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x23a
    prev=[], succ=[0x241, 0x245]
    =================================
    0x23b: v23b = CALLVALUE 
    0x23c: v23c = ISZERO v23b
    0x23d: v23d(0x245) = CONST 
    0x240: JUMPI v23d(0x245), v23c

    Begin block 0x241
    prev=[0x23a], succ=[]
    =================================
    0x241: v241(0x0) = CONST 
    0x244: REVERT v241(0x0), v241(0x0)

    Begin block 0x245
    prev=[0x23a], succ=[0x15c72]
    =================================
    0x246: v246(0x15c72) = CONST 
    0x249: v249(0x1) = CONST 
    0x24b: v24b(0xa0) = CONST 
    0x24d: v24d(0x2) = CONST 
    0x24f: v24f(0x10000000000000000000000000000000000000000) = EXP v24d(0x2), v24b(0xa0)
    0x250: v250(0xffffffffffffffffffffffffffffffffffffffff) = SUB v24f(0x10000000000000000000000000000000000000000), v249(0x1)
    0x251: v251(0x4) = CONST 
    0x253: v253 = CALLDATALOAD v251(0x4)
    0x255: v255 = AND v250(0xffffffffffffffffffffffffffffffffffffffff), v253
    0x257: v257(0x24) = CONST 
    0x259: v259 = CALLDATALOAD v257(0x24)
    0x25a: v25a = AND v259, v250(0xffffffffffffffffffffffffffffffffffffffff)
    0x25b: v25b(0x44) = CONST 
    0x25d: v25d = CALLDATALOAD v25b(0x44)
    0x25e: v25e(0x661) = CONST 
    0x261: v261_0 = CALLPRIVATE v25e(0x661), v25d, v25a, v255, v246(0x15c72)

    Begin block 0x15c72
    prev=[0x245], succ=[]
    =================================
    0x15c73: v15c73(0x40) = CONST 
    0x15c75: v15c75 = MLOAD v15c73(0x40)
    0x15c77: v15c77 = ISZERO v261_0
    0x15c78: v15c78 = ISZERO v15c77
    0x15c7a: MSTORE v15c75, v15c78
    0x15c7b: v15c7b(0x20) = CONST 
    0x15c7d: v15c7d = ADD v15c7b(0x20), v15c75
    0x15c7e: v15c7e(0x40) = CONST 
    0x15c80: v15c80 = MLOAD v15c7e(0x40)
    0x15c83: v15c83 = SUB v15c7d, v15c80
    0x15c85: RETURN v15c80, v15c83

}

function decimals()() public {
    Begin block 0x262
    prev=[], succ=[0x269, 0x26d]
    =================================
    0x263: v263 = CALLVALUE 
    0x264: v264 = ISZERO v263
    0x265: v265(0x26d) = CONST 
    0x268: JUMPI v265(0x26d), v264

    Begin block 0x269
    prev=[0x262], succ=[]
    =================================
    0x269: v269(0x0) = CONST 
    0x26c: REVERT v269(0x0), v269(0x0)

    Begin block 0x26d
    prev=[0x262], succ=[0x688]
    =================================
    0x26e: v26e(0x275) = CONST 
    0x271: v271(0x688) = CONST 
    0x274: JUMP v271(0x688)

    Begin block 0x688
    prev=[0x26d], succ=[0x275]
    =================================
    0x689: v689(0x3) = CONST 
    0x68b: v68b = SLOAD v689(0x3)
    0x68c: v68c(0xff) = CONST 
    0x68e: v68e = AND v68c(0xff), v68b
    0x690: JUMP v26e(0x275)

    Begin block 0x275
    prev=[0x688], succ=[]
    =================================
    0x276: v276(0x40) = CONST 
    0x278: v278 = MLOAD v276(0x40)
    0x279: v279(0xff) = CONST 
    0x27d: v27d = AND v68e, v279(0xff)
    0x27f: MSTORE v278, v27d
    0x280: v280(0x20) = CONST 
    0x282: v282 = ADD v280(0x20), v278
    0x283: v283(0x40) = CONST 
    0x285: v285 = MLOAD v283(0x40)
    0x288: v288 = SUB v282, v285
    0x28a: RETURN v285, v288

}

function forceUpgrade(address[])() public {
    Begin block 0x28b
    prev=[], succ=[0x292, 0x296]
    =================================
    0x28c: v28c = CALLVALUE 
    0x28d: v28d = ISZERO v28c
    0x28e: v28e(0x296) = CONST 
    0x291: JUMPI v28e(0x296), v28d

    Begin block 0x292
    prev=[0x28b], succ=[]
    =================================
    0x292: v292(0x0) = CONST 
    0x295: REVERT v292(0x0), v292(0x0)

    Begin block 0x296
    prev=[0x28b], succ=[0x15ca5]
    =================================
    0x297: v297(0x15ca5) = CONST 
    0x29a: v29a(0x4) = CONST 
    0x29c: v29c(0x24) = CONST 
    0x29f: v29f = CALLDATALOAD v29a(0x4)
    0x2a2: v2a2 = ADD v29f, v29c(0x24)
    0x2a5: v2a5 = ADD v29a(0x4), v29f
    0x2a6: v2a6 = CALLDATALOAD v2a5
    0x2a8: v2a8(0x20) = CONST 
    0x2ac: v2ac = MUL v2a8(0x20), v2a6
    0x2ad: v2ad = ADD v2ac, v2a8(0x20)
    0x2ae: v2ae(0x40) = CONST 
    0x2b0: v2b0 = MLOAD v2ae(0x40)
    0x2b3: v2b3 = ADD v2b0, v2ad
    0x2b4: v2b4(0x40) = CONST 
    0x2b6: MSTORE v2b4(0x40), v2b3
    0x2be: MSTORE v2b0, v2a6
    0x2bf: v2bf(0x20) = CONST 
    0x2c1: v2c1 = ADD v2bf(0x20), v2b0
    0x2c4: v2c4(0x20) = CONST 
    0x2c6: v2c6 = MUL v2c4(0x20), v2a6
    0x2ca: CALLDATACOPY v2c1, v2a2, v2c6
    0x2cf: v2cf(0x691) = CONST 
    0x2d9: CALLPRIVATE v2cf(0x691), v2b0, v297(0x15ca5)

    Begin block 0x15ca5
    prev=[0x296], succ=[]
    =================================
    0x15ca6: STOP 

}

function isTradable()() public {
    Begin block 0x2dc
    prev=[], succ=[0x2e3, 0x2e7]
    =================================
    0x2dd: v2dd = CALLVALUE 
    0x2de: v2de = ISZERO v2dd
    0x2df: v2df(0x2e7) = CONST 
    0x2e2: JUMPI v2df(0x2e7), v2de

    Begin block 0x2e3
    prev=[0x2dc], succ=[]
    =================================
    0x2e3: v2e3(0x0) = CONST 
    0x2e6: REVERT v2e3(0x0), v2e3(0x0)

    Begin block 0x2e7
    prev=[0x2dc], succ=[0x744]
    =================================
    0x2e8: v2e8(0x15cc6) = CONST 
    0x2eb: v2eb(0x744) = CONST 
    0x2ee: JUMP v2eb(0x744)

    Begin block 0x744
    prev=[0x2e7], succ=[0x15cc6]
    =================================
    0x745: v745(0xa) = CONST 
    0x747: v747 = SLOAD v745(0xa)
    0x748: v748(0xff) = CONST 
    0x74a: v74a = AND v748(0xff), v747
    0x74c: JUMP v2e8(0x15cc6)

    Begin block 0x15cc6
    prev=[0x744], succ=[]
    =================================
    0x15cc7: v15cc7(0x40) = CONST 
    0x15cc9: v15cc9 = MLOAD v15cc7(0x40)
    0x15ccb: v15ccb = ISZERO v74a
    0x15ccc: v15ccc = ISZERO v15ccb
    0x15cce: MSTORE v15cc9, v15ccc
    0x15ccf: v15ccf(0x20) = CONST 
    0x15cd1: v15cd1 = ADD v15ccf(0x20), v15cc9
    0x15cd2: v15cd2(0x40) = CONST 
    0x15cd4: v15cd4 = MLOAD v15cd2(0x40)
    0x15cd7: v15cd7 = SUB v15cd1, v15cd4
    0x15cd9: RETURN v15cd4, v15cd7

}

function isUpgradable()() public {
    Begin block 0x2ef
    prev=[], succ=[0x2f6, 0x2fa]
    =================================
    0x2f0: v2f0 = CALLVALUE 
    0x2f1: v2f1 = ISZERO v2f0
    0x2f2: v2f2(0x2fa) = CONST 
    0x2f5: JUMPI v2f2(0x2fa), v2f1

    Begin block 0x2f6
    prev=[0x2ef], succ=[]
    =================================
    0x2f6: v2f6(0x0) = CONST 
    0x2f9: REVERT v2f6(0x0), v2f6(0x0)

    Begin block 0x2fa
    prev=[0x2ef], succ=[0x74d]
    =================================
    0x2fb: v2fb(0x15cf9) = CONST 
    0x2fe: v2fe(0x74d) = CONST 
    0x301: JUMP v2fe(0x74d)

    Begin block 0x74d
    prev=[0x2fa], succ=[0x15cf9]
    =================================
    0x74e: v74e(0x8) = CONST 
    0x750: v750 = SLOAD v74e(0x8)
    0x751: v751(0xa0) = CONST 
    0x753: v753(0x2) = CONST 
    0x755: v755(0x10000000000000000000000000000000000000000) = EXP v753(0x2), v751(0xa0)
    0x757: v757 = DIV v750, v755(0x10000000000000000000000000000000000000000)
    0x758: v758(0xff) = CONST 
    0x75a: v75a = AND v758(0xff), v757
    0x75c: JUMP v2fb(0x15cf9)

    Begin block 0x15cf9
    prev=[0x74d], succ=[]
    =================================
    0x15cfa: v15cfa(0x40) = CONST 
    0x15cfc: v15cfc = MLOAD v15cfa(0x40)
    0x15cfe: v15cfe = ISZERO v75a
    0x15cff: v15cff = ISZERO v15cfe
    0x15d01: MSTORE v15cfc, v15cff
    0x15d02: v15d02(0x20) = CONST 
    0x15d04: v15d04 = ADD v15d02(0x20), v15cfc
    0x15d05: v15d05(0x40) = CONST 
    0x15d07: v15d07 = MLOAD v15d05(0x40)
    0x15d0a: v15d0a = SUB v15d04, v15d07
    0x15d0c: RETURN v15d07, v15d0a

}

function upgradeAgent()() public {
    Begin block 0x302
    prev=[], succ=[0x309, 0x30d]
    =================================
    0x303: v303 = CALLVALUE 
    0x304: v304 = ISZERO v303
    0x305: v305(0x30d) = CONST 
    0x308: JUMPI v305(0x30d), v304

    Begin block 0x309
    prev=[0x302], succ=[]
    =================================
    0x309: v309(0x0) = CONST 
    0x30c: REVERT v309(0x0), v309(0x0)

    Begin block 0x30d
    prev=[0x302], succ=[0x75d]
    =================================
    0x30e: v30e(0x15d2c) = CONST 
    0x311: v311(0x75d) = CONST 
    0x314: JUMP v311(0x75d)

    Begin block 0x75d
    prev=[0x30d], succ=[0x15d2c]
    =================================
    0x75e: v75e(0x8) = CONST 
    0x760: v760 = SLOAD v75e(0x8)
    0x761: v761(0x1) = CONST 
    0x763: v763(0xa0) = CONST 
    0x765: v765(0x2) = CONST 
    0x767: v767(0x10000000000000000000000000000000000000000) = EXP v765(0x2), v763(0xa0)
    0x768: v768(0xffffffffffffffffffffffffffffffffffffffff) = SUB v767(0x10000000000000000000000000000000000000000), v761(0x1)
    0x769: v769 = AND v768(0xffffffffffffffffffffffffffffffffffffffff), v760
    0x76b: JUMP v30e(0x15d2c)

    Begin block 0x15d2c
    prev=[0x75d], succ=[]
    =================================
    0x15d2d: v15d2d(0x40) = CONST 
    0x15d2f: v15d2f = MLOAD v15d2d(0x40)
    0x15d30: v15d30(0x1) = CONST 
    0x15d32: v15d32(0xa0) = CONST 
    0x15d34: v15d34(0x2) = CONST 
    0x15d36: v15d36(0x10000000000000000000000000000000000000000) = EXP v15d34(0x2), v15d32(0xa0)
    0x15d37: v15d37(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15d36(0x10000000000000000000000000000000000000000), v15d30(0x1)
    0x15d3a: v15d3a = AND v769, v15d37(0xffffffffffffffffffffffffffffffffffffffff)
    0x15d3c: MSTORE v15d2f, v15d3a
    0x15d3d: v15d3d(0x20) = CONST 
    0x15d3f: v15d3f = ADD v15d3d(0x20), v15d2f
    0x15d40: v15d40(0x40) = CONST 
    0x15d42: v15d42 = MLOAD v15d40(0x40)
    0x15d45: v15d45 = SUB v15d3f, v15d42
    0x15d47: RETURN v15d42, v15d45

}

function upgradeMaster()() public {
    Begin block 0x331
    prev=[], succ=[0x338, 0x33c]
    =================================
    0x332: v332 = CALLVALUE 
    0x333: v333 = ISZERO v332
    0x334: v334(0x33c) = CONST 
    0x337: JUMPI v334(0x33c), v333

    Begin block 0x338
    prev=[0x331], succ=[]
    =================================
    0x338: v338(0x0) = CONST 
    0x33b: REVERT v338(0x0), v338(0x0)

    Begin block 0x33c
    prev=[0x331], succ=[0x76c]
    =================================
    0x33d: v33d(0x15d67) = CONST 
    0x340: v340(0x76c) = CONST 
    0x343: JUMP v340(0x76c)

    Begin block 0x76c
    prev=[0x33c], succ=[0x15d67]
    =================================
    0x76d: v76d(0x7) = CONST 
    0x76f: v76f = SLOAD v76d(0x7)
    0x770: v770(0x1) = CONST 
    0x772: v772(0xa0) = CONST 
    0x774: v774(0x2) = CONST 
    0x776: v776(0x10000000000000000000000000000000000000000) = EXP v774(0x2), v772(0xa0)
    0x777: v777(0xffffffffffffffffffffffffffffffffffffffff) = SUB v776(0x10000000000000000000000000000000000000000), v770(0x1)
    0x778: v778 = AND v777(0xffffffffffffffffffffffffffffffffffffffff), v76f
    0x77a: JUMP v33d(0x15d67)

    Begin block 0x15d67
    prev=[0x76c], succ=[]
    =================================
    0x15d68: v15d68(0x40) = CONST 
    0x15d6a: v15d6a = MLOAD v15d68(0x40)
    0x15d6b: v15d6b(0x1) = CONST 
    0x15d6d: v15d6d(0xa0) = CONST 
    0x15d6f: v15d6f(0x2) = CONST 
    0x15d71: v15d71(0x10000000000000000000000000000000000000000) = EXP v15d6f(0x2), v15d6d(0xa0)
    0x15d72: v15d72(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15d71(0x10000000000000000000000000000000000000000), v15d6b(0x1)
    0x15d75: v15d75 = AND v778, v15d72(0xffffffffffffffffffffffffffffffffffffffff)
    0x15d77: MSTORE v15d6a, v15d75
    0x15d78: v15d78(0x20) = CONST 
    0x15d7a: v15d7a = ADD v15d78(0x20), v15d6a
    0x15d7b: v15d7b(0x40) = CONST 
    0x15d7d: v15d7d = MLOAD v15d7b(0x40)
    0x15d80: v15d80 = SUB v15d7a, v15d7d
    0x15d82: RETURN v15d7d, v15d80

}

function decreaseApproval(address,uint256)() public {
    Begin block 0x344
    prev=[], succ=[0x34b, 0x34f]
    =================================
    0x345: v345 = CALLVALUE 
    0x346: v346 = ISZERO v345
    0x347: v347(0x34f) = CONST 
    0x34a: JUMPI v347(0x34f), v346

    Begin block 0x34b
    prev=[0x344], succ=[]
    =================================
    0x34b: v34b(0x0) = CONST 
    0x34e: REVERT v34b(0x0), v34b(0x0)

    Begin block 0x34f
    prev=[0x344], succ=[0x15da2]
    =================================
    0x350: v350(0x15da2) = CONST 
    0x353: v353(0x1) = CONST 
    0x355: v355(0xa0) = CONST 
    0x357: v357(0x2) = CONST 
    0x359: v359(0x10000000000000000000000000000000000000000) = EXP v357(0x2), v355(0xa0)
    0x35a: v35a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v359(0x10000000000000000000000000000000000000000), v353(0x1)
    0x35b: v35b(0x4) = CONST 
    0x35d: v35d = CALLDATALOAD v35b(0x4)
    0x35e: v35e = AND v35d, v35a(0xffffffffffffffffffffffffffffffffffffffff)
    0x35f: v35f(0x24) = CONST 
    0x361: v361 = CALLDATALOAD v35f(0x24)
    0x362: v362(0x77b) = CONST 
    0x365: v365_0 = CALLPRIVATE v362(0x77b), v361, v35e, v350(0x15da2)

    Begin block 0x15da2
    prev=[0x34f], succ=[]
    =================================
    0x15da3: v15da3(0x40) = CONST 
    0x15da5: v15da5 = MLOAD v15da3(0x40)
    0x15da7: v15da7 = ISZERO v365_0
    0x15da8: v15da8 = ISZERO v15da7
    0x15daa: MSTORE v15da5, v15da8
    0x15dab: v15dab(0x20) = CONST 
    0x15dad: v15dad = ADD v15dab(0x20), v15da5
    0x15dae: v15dae(0x40) = CONST 
    0x15db0: v15db0 = MLOAD v15dae(0x40)
    0x15db3: v15db3 = SUB v15dad, v15db0
    0x15db5: RETURN v15db0, v15db3

}

function changeTokenInformation(string,string)() public {
    Begin block 0x366
    prev=[], succ=[0x36d, 0x371]
    =================================
    0x367: v367 = CALLVALUE 
    0x368: v368 = ISZERO v367
    0x369: v369(0x371) = CONST 
    0x36c: JUMPI v369(0x371), v368

    Begin block 0x36d
    prev=[0x366], succ=[]
    =================================
    0x36d: v36d(0x0) = CONST 
    0x370: REVERT v36d(0x0), v36d(0x0)

    Begin block 0x371
    prev=[0x366], succ=[0x799]
    =================================
    0x372: v372(0x15dd5) = CONST 
    0x375: v375(0x4) = CONST 
    0x377: v377(0x24) = CONST 
    0x37a: v37a = CALLDATALOAD v375(0x4)
    0x37d: v37d = ADD v37a, v377(0x24)
    0x380: v380 = ADD v375(0x4), v37a
    0x381: v381 = CALLDATALOAD v380
    0x383: v383(0x20) = CONST 
    0x385: v385(0x1f) = CONST 
    0x388: v388 = ADD v381, v385(0x1f)
    0x38b: v38b = DIV v388, v383(0x20)
    0x38d: v38d = MUL v383(0x20), v38b
    0x38e: v38e = ADD v38d, v383(0x20)
    0x38f: v38f(0x40) = CONST 
    0x391: v391 = MLOAD v38f(0x40)
    0x394: v394 = ADD v391, v38e
    0x395: v395(0x40) = CONST 
    0x397: MSTORE v395(0x40), v394
    0x39a: MSTORE v391, v381
    0x39e: v39e(0x20) = CONST 
    0x3a1: v3a1 = ADD v391, v39e(0x20)
    0x3a7: CALLDATACOPY v3a1, v37d, v381
    0x3a9: v3a9 = ADD v3a1, v381
    0x3b4: v3b4 = CALLDATALOAD v377(0x24)
    0x3b6: v3b6(0x20) = CONST 
    0x3b8: v3b8(0x44) = ADD v3b6(0x20), v377(0x24)
    0x3bb: v3bb = ADD v375(0x4), v3b4
    0x3bd: v3bd = CALLDATALOAD v3bb
    0x3bf: v3bf(0x20) = CONST 
    0x3c1: v3c1 = ADD v3bf(0x20), v3bb
    0x3c5: v3c5(0x1f) = CONST 
    0x3c7: v3c7 = ADD v3c5(0x1f), v3bd
    0x3c8: v3c8(0x20) = CONST 
    0x3cc: v3cc = DIV v3c7, v3c8(0x20)
    0x3cd: v3cd = MUL v3cc, v3c8(0x20)
    0x3ce: v3ce(0x20) = CONST 
    0x3d0: v3d0 = ADD v3ce(0x20), v3cd
    0x3d1: v3d1(0x40) = CONST 
    0x3d3: v3d3 = MLOAD v3d1(0x40)
    0x3d6: v3d6 = ADD v3d3, v3d0
    0x3d7: v3d7(0x40) = CONST 
    0x3d9: MSTORE v3d7(0x40), v3d6
    0x3dc: MSTORE v3d3, v3bd
    0x3e0: v3e0(0x20) = CONST 
    0x3e3: v3e3 = ADD v3d3, v3e0(0x20)
    0x3e9: CALLDATACOPY v3e3, v3c1, v3bd
    0x3ee: v3ee(0x799) = CONST 
    0x3f8: JUMP v3ee(0x799)

    Begin block 0x799
    prev=[0x371], succ=[0x7b0, 0x7b4]
    =================================
    0x79a: v79a(0x0) = CONST 
    0x79c: v79c = SLOAD v79a(0x0)
    0x79d: v79d = CALLER 
    0x79e: v79e(0x1) = CONST 
    0x7a0: v7a0(0xa0) = CONST 
    0x7a2: v7a2(0x2) = CONST 
    0x7a4: v7a4(0x10000000000000000000000000000000000000000) = EXP v7a2(0x2), v7a0(0xa0)
    0x7a5: v7a5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7a4(0x10000000000000000000000000000000000000000), v79e(0x1)
    0x7a8: v7a8 = AND v7a5(0xffffffffffffffffffffffffffffffffffffffff), v79d
    0x7aa: v7aa = AND v79c, v7a5(0xffffffffffffffffffffffffffffffffffffffff)
    0x7ab: v7ab = EQ v7aa, v7a8
    0x7ac: v7ac(0x7b4) = CONST 
    0x7af: JUMPI v7ac(0x7b4), v7ab

    Begin block 0x7b0
    prev=[0x799], succ=[]
    =================================
    0x7b0: v7b0(0x0) = CONST 
    0x7b3: REVERT v7b0(0x0), v7b0(0x0)

    Begin block 0x7b4
    prev=[0x799], succ=[0x7c7]
    =================================
    0x7b5: v7b5(0x1) = CONST 
    0x7b9: v7b9 = MLOAD v391
    0x7ba: v7ba(0x7c7) = CONST 
    0x7bf: v7bf(0x20) = CONST 
    0x7c1: v7c1 = ADD v7bf(0x20), v391
    0x7c3: v7c3(0x14a5) = CONST 
    0x7c6: v7c6_0 = CALLPRIVATE v7c3(0x14a5), v7b9, v7c1, v7b5(0x1), v7ba(0x7c7)

    Begin block 0x7c7
    prev=[0x7b4], succ=[0x7db]
    =================================
    0x7c9: v7c9(0x2) = CONST 
    0x7cd: v7cd = MLOAD v3d3
    0x7ce: v7ce(0x7db) = CONST 
    0x7d3: v7d3(0x20) = CONST 
    0x7d5: v7d5 = ADD v7d3(0x20), v3d3
    0x7d7: v7d7(0x14a5) = CONST 
    0x7da: v7da_0 = CALLPRIVATE v7d7(0x14a5), v7cd, v7d5, v7c9(0x2), v7ce(0x7db)

    Begin block 0x7db
    prev=[0x7c7], succ=[0x828]
    =================================
    0x7dd: v7dd(0xf97bb93f16c08265c9826aa07a56cf41728df50b0093d6ad5d0215621bdbf6d0) = CONST 
    0x800: v800(0x40) = CONST 
    0x802: v802 = MLOAD v800(0x40)
    0x805: v805(0x20) = CONST 
    0x807: v807 = ADD v805(0x20), v802
    0x809: v809(0x20) = CONST 
    0x80b: v80b = ADD v809(0x20), v807
    0x80e: v80e = SUB v80b, v802
    0x810: MSTORE v802, v80e
    0x814: v814 = MLOAD v391
    0x816: MSTORE v80b, v814
    0x817: v817(0x20) = CONST 
    0x819: v819 = ADD v817(0x20), v80b
    0x81d: v81d = MLOAD v391
    0x81f: v81f(0x20) = CONST 
    0x821: v821 = ADD v81f(0x20), v391
    0x826: v826(0x0) = CONST 
    0x5cf2: v5cf2(0x828) = CONST 
    0x5d12: JUMP v5cf2(0x828)

    Begin block 0x828
    prev=[0x7db, 0x831], succ=[0x831, 0x840]
    =================================
    0x828_0x0: v828_0 = PHI v826(0x0), v83b
    0x82b: v82b = LT v828_0, v81d
    0x82c: v82c = ISZERO v82b
    0x82d: v82d(0x840) = CONST 
    0x830: JUMPI v82d(0x840), v82c

    Begin block 0x831
    prev=[0x828], succ=[0x828]
    =================================
    0x831_0x0: v831_0 = PHI v826(0x0), v83b
    0x833: v833 = ADD v821, v831_0
    0x834: v834 = MLOAD v833
    0x837: v837 = ADD v831_0, v819
    0x838: MSTORE v837, v834
    0x839: v839(0x20) = CONST 
    0x83b: v83b = ADD v839(0x20), v831_0
    0x83c: v83c(0x828) = CONST 
    0x83f: JUMP v83c(0x828)

    Begin block 0x840
    prev=[0x828], succ=[0x854, 0x86d]
    =================================
    0x849: v849 = ADD v81d, v819
    0x84b: v84b(0x1f) = CONST 
    0x84d: v84d = AND v84b(0x1f), v81d
    0x84f: v84f = ISZERO v84d
    0x850: v850(0x86d) = CONST 
    0x853: JUMPI v850(0x86d), v84f

    Begin block 0x854
    prev=[0x840], succ=[0x86d]
    =================================
    0x856: v856 = SUB v849, v84d
    0x858: v858 = MLOAD v856
    0x859: v859(0x1) = CONST 
    0x85c: v85c(0x20) = CONST 
    0x85e: v85e = SUB v85c(0x20), v84d
    0x85f: v85f(0x100) = CONST 
    0x862: v862 = EXP v85f(0x100), v85e
    0x863: v863 = SUB v862, v859(0x1)
    0x864: v864 = NOT v863
    0x865: v865 = AND v864, v858
    0x867: MSTORE v856, v865
    0x868: v868(0x20) = CONST 
    0x86a: v86a = ADD v868(0x20), v856
    0x66f2: v66f2(0x86d) = CONST 
    0x6712: JUMP v66f2(0x86d)

    Begin block 0x86d
    prev=[0x840, 0x854], succ=[0x88b]
    =================================
    0x86d_0x1: v86d_1 = PHI v849, v86a
    0x871: v871 = SUB v86d_1, v802
    0x873: MSTORE v807, v871
    0x877: v877 = MLOAD v3d3
    0x879: MSTORE v86d_1, v877
    0x87a: v87a(0x20) = CONST 
    0x87c: v87c = ADD v87a(0x20), v86d_1
    0x880: v880 = MLOAD v3d3
    0x882: v882(0x20) = CONST 
    0x884: v884 = ADD v882(0x20), v3d3
    0x889: v889(0x0) = CONST 
    0x70f2: v70f2(0x88b) = CONST 
    0x7112: JUMP v70f2(0x88b)

    Begin block 0x88b
    prev=[0x86d, 0x894], succ=[0x894, 0x8a3]
    =================================
    0x88b_0x0: v88b_0 = PHI v889(0x0), v89e
    0x88e: v88e = LT v88b_0, v880
    0x88f: v88f = ISZERO v88e
    0x890: v890(0x8a3) = CONST 
    0x893: JUMPI v890(0x8a3), v88f

    Begin block 0x894
    prev=[0x88b], succ=[0x88b]
    =================================
    0x894_0x0: v894_0 = PHI v889(0x0), v89e
    0x896: v896 = ADD v884, v894_0
    0x897: v897 = MLOAD v896
    0x89a: v89a = ADD v894_0, v87c
    0x89b: MSTORE v89a, v897
    0x89c: v89c(0x20) = CONST 
    0x89e: v89e = ADD v89c(0x20), v894_0
    0x89f: v89f(0x88b) = CONST 
    0x8a2: JUMP v89f(0x88b)

    Begin block 0x8a3
    prev=[0x88b], succ=[0x8b7, 0x8d0]
    =================================
    0x8ac: v8ac = ADD v880, v87c
    0x8ae: v8ae(0x1f) = CONST 
    0x8b0: v8b0 = AND v8ae(0x1f), v880
    0x8b2: v8b2 = ISZERO v8b0
    0x8b3: v8b3(0x8d0) = CONST 
    0x8b6: JUMPI v8b3(0x8d0), v8b2

    Begin block 0x8b7
    prev=[0x8a3], succ=[0x8d0]
    =================================
    0x8b9: v8b9 = SUB v8ac, v8b0
    0x8bb: v8bb = MLOAD v8b9
    0x8bc: v8bc(0x1) = CONST 
    0x8bf: v8bf(0x20) = CONST 
    0x8c1: v8c1 = SUB v8bf(0x20), v8b0
    0x8c2: v8c2(0x100) = CONST 
    0x8c5: v8c5 = EXP v8c2(0x100), v8c1
    0x8c6: v8c6 = SUB v8c5, v8bc(0x1)
    0x8c7: v8c7 = NOT v8c6
    0x8c8: v8c8 = AND v8c7, v8bb
    0x8ca: MSTORE v8b9, v8c8
    0x8cb: v8cb(0x20) = CONST 
    0x8cd: v8cd = ADD v8cb(0x20), v8b9
    0x7af2: v7af2(0x8d0) = CONST 
    0x7b12: JUMP v7af2(0x8d0)

    Begin block 0x8d0
    prev=[0x8a3, 0x8b7], succ=[0x15dd5]
    =================================
    0x8d0_0x1: v8d0_1 = PHI v8ac, v8cd
    0x8d8: v8d8(0x40) = CONST 
    0x8da: v8da = MLOAD v8d8(0x40)
    0x8dd: v8dd = SUB v8d0_1, v8da
    0x8df: LOG1 v8da, v8dd, v7dd(0xf97bb93f16c08265c9826aa07a56cf41728df50b0093d6ad5d0215621bdbf6d0)
    0x8e2: JUMP v372(0x15dd5)

    Begin block 0x15dd5
    prev=[0x8d0], succ=[]
    =================================
    0x15dd6: STOP 

}

function balanceOf(address)() public {
    Begin block 0x3f9
    prev=[], succ=[0x400, 0x404]
    =================================
    0x3fa: v3fa = CALLVALUE 
    0x3fb: v3fb = ISZERO v3fa
    0x3fc: v3fc(0x404) = CONST 
    0x3ff: JUMPI v3fc(0x404), v3fb

    Begin block 0x400
    prev=[0x3f9], succ=[]
    =================================
    0x400: v400(0x0) = CONST 
    0x403: REVERT v400(0x0), v400(0x0)

    Begin block 0x404
    prev=[0x3f9], succ=[0x8e3]
    =================================
    0x405: v405(0x15df6) = CONST 
    0x408: v408(0x1) = CONST 
    0x40a: v40a(0xa0) = CONST 
    0x40c: v40c(0x2) = CONST 
    0x40e: v40e(0x10000000000000000000000000000000000000000) = EXP v40c(0x2), v40a(0xa0)
    0x40f: v40f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v40e(0x10000000000000000000000000000000000000000), v408(0x1)
    0x410: v410(0x4) = CONST 
    0x412: v412 = CALLDATALOAD v410(0x4)
    0x413: v413 = AND v412, v40f(0xffffffffffffffffffffffffffffffffffffffff)
    0x414: v414(0x8e3) = CONST 
    0x417: JUMP v414(0x8e3)

    Begin block 0x8e3
    prev=[0x404], succ=[0x15df6]
    =================================
    0x8e4: v8e4(0x5) = CONST 
    0x8e6: v8e6(0x20) = CONST 
    0x8e8: MSTORE v8e6(0x20), v8e4(0x5)
    0x8e9: v8e9(0x0) = CONST 
    0x8ed: MSTORE v8e9(0x0), v413
    0x8ee: v8ee(0x40) = CONST 
    0x8f1: v8f1 = SHA3 v8e9(0x0), v8ee(0x40)
    0x8f2: v8f2 = SLOAD v8f1
    0x8f4: JUMP v405(0x15df6)

    Begin block 0x15df6
    prev=[0x8e3], succ=[]
    =================================
    0x15df7: v15df7(0x40) = CONST 
    0x15df9: v15df9 = MLOAD v15df7(0x40)
    0x15dfc: MSTORE v15df9, v8f2
    0x15dfd: v15dfd(0x20) = CONST 
    0x15dff: v15dff = ADD v15dfd(0x20), v15df9
    0x15e00: v15e00(0x40) = CONST 
    0x15e02: v15e02 = MLOAD v15e00(0x40)
    0x15e05: v15e05 = SUB v15dff, v15e02
    0x15e07: RETURN v15e02, v15e05

}

function transferToContract(address,uint256)() public {
    Begin block 0x418
    prev=[], succ=[0x41f, 0x423]
    =================================
    0x419: v419 = CALLVALUE 
    0x41a: v41a = ISZERO v419
    0x41b: v41b(0x423) = CONST 
    0x41e: JUMPI v41b(0x423), v41a

    Begin block 0x41f
    prev=[0x418], succ=[]
    =================================
    0x41f: v41f(0x0) = CONST 
    0x422: REVERT v41f(0x0), v41f(0x0)

    Begin block 0x423
    prev=[0x418], succ=[0x8f5]
    =================================
    0x424: v424(0x15e27) = CONST 
    0x427: v427(0x1) = CONST 
    0x429: v429(0xa0) = CONST 
    0x42b: v42b(0x2) = CONST 
    0x42d: v42d(0x10000000000000000000000000000000000000000) = EXP v42b(0x2), v429(0xa0)
    0x42e: v42e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v42d(0x10000000000000000000000000000000000000000), v427(0x1)
    0x42f: v42f(0x4) = CONST 
    0x431: v431 = CALLDATALOAD v42f(0x4)
    0x432: v432 = AND v431, v42e(0xffffffffffffffffffffffffffffffffffffffff)
    0x433: v433(0x24) = CONST 
    0x435: v435 = CALLDATALOAD v433(0x24)
    0x436: v436(0x8f5) = CONST 
    0x439: JUMP v436(0x8f5)

    Begin block 0x8f5
    prev=[0x423], succ=[0x907, 0x90b]
    =================================
    0x8f6: v8f6(0xa) = CONST 
    0x8f8: v8f8 = SLOAD v8f6(0xa)
    0x8f9: v8f9(0x0) = CONST 
    0x8fe: v8fe(0xff) = CONST 
    0x900: v900 = AND v8fe(0xff), v8f8
    0x901: v901 = ISZERO v900
    0x902: v902 = ISZERO v901
    0x903: v903(0x90b) = CONST 
    0x906: JUMPI v903(0x90b), v902

    Begin block 0x907
    prev=[0x8f5], succ=[]
    =================================
    0x907: v907(0x0) = CONST 
    0x90a: REVERT v907(0x0), v907(0x0)

    Begin block 0x90b
    prev=[0x8f5], succ=[0x914, 0x918]
    =================================
    0x90c: v90c(0x0) = CONST 
    0x90f: v90f = GT v435, v90c(0x0)
    0x910: v910(0x918) = CONST 
    0x913: JUMPI v910(0x918), v90f

    Begin block 0x914
    prev=[0x90b], succ=[]
    =================================
    0x914: v914(0x0) = CONST 
    0x917: REVERT v914(0x0), v914(0x0)

    Begin block 0x918
    prev=[0x90b], succ=[0x941]
    =================================
    0x919: v919(0x1) = CONST 
    0x91b: v91b(0xa0) = CONST 
    0x91d: v91d(0x2) = CONST 
    0x91f: v91f(0x10000000000000000000000000000000000000000) = EXP v91d(0x2), v91b(0xa0)
    0x920: v920(0xffffffffffffffffffffffffffffffffffffffff) = SUB v91f(0x10000000000000000000000000000000000000000), v919(0x1)
    0x921: v921 = CALLER 
    0x922: v922 = AND v921, v920(0xffffffffffffffffffffffffffffffffffffffff)
    0x923: v923(0x0) = CONST 
    0x927: MSTORE v923(0x0), v922
    0x928: v928(0x5) = CONST 
    0x92a: v92a(0x20) = CONST 
    0x92c: MSTORE v92a(0x20), v928(0x5)
    0x92d: v92d(0x40) = CONST 
    0x930: v930 = SHA3 v923(0x0), v92d(0x40)
    0x931: v931 = SLOAD v930
    0x932: v932(0x941) = CONST 
    0x937: v937(0xffffffff) = CONST 
    0x93c: v93c(0x12f1) = CONST 
    0x93f: v93f(0x12f1) = AND v93c(0x12f1), v937(0xffffffff)
    0x940: v940_0 = CALLPRIVATE v93f(0x12f1), v435, v931, v932(0x941)

    Begin block 0x941
    prev=[0x918], succ=[0x976]
    =================================
    0x942: v942(0x1) = CONST 
    0x944: v944(0xa0) = CONST 
    0x946: v946(0x2) = CONST 
    0x948: v948(0x10000000000000000000000000000000000000000) = EXP v946(0x2), v944(0xa0)
    0x949: v949(0xffffffffffffffffffffffffffffffffffffffff) = SUB v948(0x10000000000000000000000000000000000000000), v942(0x1)
    0x94a: v94a = CALLER 
    0x94c: v94c = AND v949(0xffffffffffffffffffffffffffffffffffffffff), v94a
    0x94d: v94d(0x0) = CONST 
    0x951: MSTORE v94d(0x0), v94c
    0x952: v952(0x5) = CONST 
    0x954: v954(0x20) = CONST 
    0x956: MSTORE v954(0x20), v952(0x5)
    0x957: v957(0x40) = CONST 
    0x95b: v95b = SHA3 v94d(0x0), v957(0x40)
    0x95f: SSTORE v95b, v940_0
    0x962: v962 = AND v432, v949(0xffffffffffffffffffffffffffffffffffffffff)
    0x964: MSTORE v94d(0x0), v962
    0x965: v965 = SHA3 v94d(0x0), v957(0x40)
    0x966: v966 = SLOAD v965
    0x967: v967(0x976) = CONST 
    0x96c: v96c(0xffffffff) = CONST 
    0x971: v971(0x1303) = CONST 
    0x974: v974(0x1303) = AND v971(0x1303), v96c(0xffffffff)
    0x975: v975_0 = CALLPRIVATE v974(0x1303), v435, v966, v967(0x976)

    Begin block 0x976
    prev=[0x941], succ=[0x9df, 0x9e3]
    =================================
    0x977: v977(0x1) = CONST 
    0x979: v979(0xa0) = CONST 
    0x97b: v97b(0x2) = CONST 
    0x97d: v97d(0x10000000000000000000000000000000000000000) = EXP v97b(0x2), v979(0xa0)
    0x97e: v97e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v97d(0x10000000000000000000000000000000000000000), v977(0x1)
    0x980: v980 = AND v432, v97e(0xffffffffffffffffffffffffffffffffffffffff)
    0x981: v981(0x0) = CONST 
    0x985: MSTORE v981(0x0), v980
    0x986: v986(0x5) = CONST 
    0x988: v988(0x20) = CONST 
    0x98a: MSTORE v988(0x20), v986(0x5)
    0x98b: v98b(0x40) = CONST 
    0x990: v990 = SHA3 v981(0x0), v98b(0x40)
    0x994: SSTORE v990, v975_0
    0x999: v999(0x3b66d02b) = CONST 
    0x99f: v99f = CALLER 
    0x9a3: v9a3 = MLOAD v98b(0x40)
    0x9a4: v9a4(0xe0) = CONST 
    0x9a6: v9a6(0x2) = CONST 
    0x9a8: v9a8(0x100000000000000000000000000000000000000000000000000000000) = EXP v9a6(0x2), v9a4(0xe0)
    0x9a9: v9a9(0xffffffff) = CONST 
    0x9af: v9af(0x3b66d02b) = AND v999(0x3b66d02b), v9a9(0xffffffff)
    0x9b0: v9b0(0x3b66d02b00000000000000000000000000000000000000000000000000000000) = MUL v9af(0x3b66d02b), v9a8(0x100000000000000000000000000000000000000000000000000000000)
    0x9b2: MSTORE v9a3, v9b0(0x3b66d02b00000000000000000000000000000000000000000000000000000000)
    0x9b3: v9b3(0x1) = CONST 
    0x9b5: v9b5(0xa0) = CONST 
    0x9b7: v9b7(0x2) = CONST 
    0x9b9: v9b9(0x10000000000000000000000000000000000000000) = EXP v9b7(0x2), v9b5(0xa0)
    0x9ba: v9ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9b9(0x10000000000000000000000000000000000000000), v9b3(0x1)
    0x9bd: v9bd = AND v99f, v9ba(0xffffffffffffffffffffffffffffffffffffffff)
    0x9be: v9be(0x4) = CONST 
    0x9c1: v9c1 = ADD v9a3, v9be(0x4)
    0x9c2: MSTORE v9c1, v9bd
    0x9c3: v9c3(0x24) = CONST 
    0x9c6: v9c6 = ADD v9a3, v9c3(0x24)
    0x9c7: MSTORE v9c6, v435
    0x9c8: v9c8(0x44) = CONST 
    0x9ca: v9ca = ADD v9c8(0x44), v9a3
    0x9cb: v9cb(0x0) = CONST 
    0x9cd: v9cd(0x40) = CONST 
    0x9cf: v9cf = MLOAD v9cd(0x40)
    0x9d2: v9d2 = SUB v9ca, v9cf
    0x9d4: v9d4(0x0) = CONST 
    0x9d8: v9d8 = EXTCODESIZE v980
    0x9d9: v9d9 = ISZERO v9d8
    0x9da: v9da = ISZERO v9d9
    0x9db: v9db(0x9e3) = CONST 
    0x9de: JUMPI v9db(0x9e3), v9da

    Begin block 0x9df
    prev=[0x976], succ=[]
    =================================
    0x9df: v9df(0x0) = CONST 
    0x9e2: REVERT v9df(0x0), v9df(0x0)

    Begin block 0x9e3
    prev=[0x976], succ=[0x9f0, 0x9f4]
    =================================
    0x9e4: v9e4(0x2c6) = CONST 
    0x9e7: v9e7 = GAS 
    0x9e8: v9e8 = SUB v9e7, v9e4(0x2c6)
    0x9e9: v9e9 = CALL v9e8, v980, v9d4(0x0), v9cf, v9d2, v9cf, v9cb(0x0)
    0x9ea: v9ea = ISZERO v9e9
    0x9eb: v9eb = ISZERO v9ea
    0x9ec: v9ec(0x9f4) = CONST 
    0x9ef: JUMPI v9ec(0x9f4), v9eb

    Begin block 0x9f0
    prev=[0x9e3], succ=[]
    =================================
    0x9f0: v9f0(0x0) = CONST 
    0x9f3: REVERT v9f0(0x0), v9f0(0x0)

    Begin block 0x9f4
    prev=[0x9e3], succ=[0x15e27]
    =================================
    0x9f9: v9f9(0x1) = CONST 
    0x9fb: v9fb(0xa0) = CONST 
    0x9fd: v9fd(0x2) = CONST 
    0x9ff: v9ff(0x10000000000000000000000000000000000000000) = EXP v9fd(0x2), v9fb(0xa0)
    0xa00: va00(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9ff(0x10000000000000000000000000000000000000000), v9f9(0x1)
    0xa01: va01 = AND va00(0xffffffffffffffffffffffffffffffffffffffff), v432
    0xa02: va02 = CALLER 
    0xa03: va03(0x1) = CONST 
    0xa05: va05(0xa0) = CONST 
    0xa07: va07(0x2) = CONST 
    0xa09: va09(0x10000000000000000000000000000000000000000) = EXP va07(0x2), va05(0xa0)
    0xa0a: va0a(0xffffffffffffffffffffffffffffffffffffffff) = SUB va09(0x10000000000000000000000000000000000000000), va03(0x1)
    0xa0b: va0b = AND va0a(0xffffffffffffffffffffffffffffffffffffffff), va02
    0xa0c: va0c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xa2e: va2e(0x40) = CONST 
    0xa30: va30 = MLOAD va2e(0x40)
    0xa33: MSTORE va30, v435
    0xa34: va34(0x20) = CONST 
    0xa36: va36 = ADD va34(0x20), va30
    0xa37: va37(0x40) = CONST 
    0xa39: va39 = MLOAD va37(0x40)
    0xa3c: va3c = SUB va36, va39
    0xa3e: LOG3 va39, va3c, va0c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), va0b, va01
    0xa40: va40(0x1) = CONST 
    0xa47: JUMP v424(0x15e27)

    Begin block 0x15e27
    prev=[0x9f4], succ=[]
    =================================
    0x15e28: v15e28(0x40) = CONST 
    0x15e2a: v15e2a = MLOAD v15e28(0x40)
    0x15e2c: v15e2c = ISZERO va40(0x1)
    0x15e2d: v15e2d = ISZERO v15e2c
    0x15e2f: MSTORE v15e2a, v15e2d
    0x15e30: v15e30(0x20) = CONST 
    0x15e32: v15e32 = ADD v15e30(0x20), v15e2a
    0x15e33: v15e33(0x40) = CONST 
    0x15e35: v15e35 = MLOAD v15e33(0x40)
    0x15e38: v15e38 = SUB v15e32, v15e35
    0x15e3a: RETURN v15e35, v15e38

}

function freezeTransfer()() public {
    Begin block 0x43a
    prev=[], succ=[0x441, 0x445]
    =================================
    0x43b: v43b = CALLVALUE 
    0x43c: v43c = ISZERO v43b
    0x43d: v43d(0x445) = CONST 
    0x440: JUMPI v43d(0x445), v43c

    Begin block 0x441
    prev=[0x43a], succ=[]
    =================================
    0x441: v441(0x0) = CONST 
    0x444: REVERT v441(0x0), v441(0x0)

    Begin block 0x445
    prev=[0x43a], succ=[0xa48]
    =================================
    0x446: v446(0x15e5a) = CONST 
    0x449: v449(0xa48) = CONST 
    0x44c: JUMP v449(0xa48)

    Begin block 0xa48
    prev=[0x445], succ=[0xa5f, 0xa63]
    =================================
    0xa49: va49(0x0) = CONST 
    0xa4b: va4b = SLOAD va49(0x0)
    0xa4c: va4c = CALLER 
    0xa4d: va4d(0x1) = CONST 
    0xa4f: va4f(0xa0) = CONST 
    0xa51: va51(0x2) = CONST 
    0xa53: va53(0x10000000000000000000000000000000000000000) = EXP va51(0x2), va4f(0xa0)
    0xa54: va54(0xffffffffffffffffffffffffffffffffffffffff) = SUB va53(0x10000000000000000000000000000000000000000), va4d(0x1)
    0xa57: va57 = AND va54(0xffffffffffffffffffffffffffffffffffffffff), va4c
    0xa59: va59 = AND va4b, va54(0xffffffffffffffffffffffffffffffffffffffff)
    0xa5a: va5a = EQ va59, va57
    0xa5b: va5b(0xa63) = CONST 
    0xa5e: JUMPI va5b(0xa63), va5a

    Begin block 0xa5f
    prev=[0xa48], succ=[]
    =================================
    0xa5f: va5f(0x0) = CONST 
    0xa62: REVERT va5f(0x0), va5f(0x0)

    Begin block 0xa63
    prev=[0xa48], succ=[0x15e5a]
    =================================
    0xa64: va64(0xa) = CONST 
    0xa67: va67 = SLOAD va64(0xa)
    0xa68: va68(0xff) = CONST 
    0xa6a: va6a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT va68(0xff)
    0xa6b: va6b = AND va6a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), va67
    0xa6d: SSTORE va64(0xa), va6b
    0xa6e: va6e(0xb4dbbcf33046b7ccb818025ea4914bb345d8025fef300942afe93e9d8b73e6f9) = CONST 
    0xa8f: va8f(0x40) = CONST 
    0xa91: va91 = MLOAD va8f(0x40)
    0xa92: va92(0x40) = CONST 
    0xa94: va94 = MLOAD va92(0x40)
    0xa97: va97 = SUB va91, va94
    0xa99: LOG1 va94, va97, va6e(0xb4dbbcf33046b7ccb818025ea4914bb345d8025fef300942afe93e9d8b73e6f9)
    0xa9a: JUMP v446(0x15e5a)

    Begin block 0x15e5a
    prev=[0xa63], succ=[]
    =================================
    0x15e5b: STOP 

}

function owner()() public {
    Begin block 0x44d
    prev=[], succ=[0x454, 0x458]
    =================================
    0x44e: v44e = CALLVALUE 
    0x44f: v44f = ISZERO v44e
    0x450: v450(0x458) = CONST 
    0x453: JUMPI v450(0x458), v44f

    Begin block 0x454
    prev=[0x44d], succ=[]
    =================================
    0x454: v454(0x0) = CONST 
    0x457: REVERT v454(0x0), v454(0x0)

    Begin block 0x458
    prev=[0x44d], succ=[0xa9b]
    =================================
    0x459: v459(0x15e7b) = CONST 
    0x45c: v45c(0xa9b) = CONST 
    0x45f: JUMP v45c(0xa9b)

    Begin block 0xa9b
    prev=[0x458], succ=[0x15e7b]
    =================================
    0xa9c: va9c(0x0) = CONST 
    0xa9e: va9e = SLOAD va9c(0x0)
    0xa9f: va9f(0x1) = CONST 
    0xaa1: vaa1(0xa0) = CONST 
    0xaa3: vaa3(0x2) = CONST 
    0xaa5: vaa5(0x10000000000000000000000000000000000000000) = EXP vaa3(0x2), vaa1(0xa0)
    0xaa6: vaa6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaa5(0x10000000000000000000000000000000000000000), va9f(0x1)
    0xaa7: vaa7 = AND vaa6(0xffffffffffffffffffffffffffffffffffffffff), va9e
    0xaa9: JUMP v459(0x15e7b)

    Begin block 0x15e7b
    prev=[0xa9b], succ=[]
    =================================
    0x15e7c: v15e7c(0x40) = CONST 
    0x15e7e: v15e7e = MLOAD v15e7c(0x40)
    0x15e7f: v15e7f(0x1) = CONST 
    0x15e81: v15e81(0xa0) = CONST 
    0x15e83: v15e83(0x2) = CONST 
    0x15e85: v15e85(0x10000000000000000000000000000000000000000) = EXP v15e83(0x2), v15e81(0xa0)
    0x15e86: v15e86(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15e85(0x10000000000000000000000000000000000000000), v15e7f(0x1)
    0x15e89: v15e89 = AND vaa7, v15e86(0xffffffffffffffffffffffffffffffffffffffff)
    0x15e8b: MSTORE v15e7e, v15e89
    0x15e8c: v15e8c(0x20) = CONST 
    0x15e8e: v15e8e = ADD v15e8c(0x20), v15e7e
    0x15e8f: v15e8f(0x40) = CONST 
    0x15e91: v15e91 = MLOAD v15e8f(0x40)
    0x15e94: v15e94 = SUB v15e8e, v15e91
    0x15e96: RETURN v15e91, v15e94

}

function symbol()() public {
    Begin block 0x460
    prev=[], succ=[0x467, 0x46b]
    =================================
    0x461: v461 = CALLVALUE 
    0x462: v462 = ISZERO v461
    0x463: v463(0x46b) = CONST 
    0x466: JUMPI v463(0x46b), v462

    Begin block 0x467
    prev=[0x460], succ=[]
    =================================
    0x467: v467(0x0) = CONST 
    0x46a: REVERT v467(0x0), v467(0x0)

    Begin block 0x46b
    prev=[0x460], succ=[0x15eb6]
    =================================
    0x46c: v46c(0x15eb6) = CONST 
    0x46f: v46f(0xaaa) = CONST 
    0x472: v472_0, v472_1 = CALLPRIVATE v46f(0xaaa), v46c(0x15eb6)

    Begin block 0x15eb6
    prev=[0x46b], succ=[0x18c0x460]
    =================================
    0x15eb7: v15eb7(0x40) = CONST 
    0x15eb9: v15eb9 = MLOAD v15eb7(0x40)
    0x15eba: v15eba(0x20) = CONST 
    0x15ebe: MSTORE v15eb9, v15eba(0x20)
    0x15ec2: v15ec2 = ADD v15eb9, v15eba(0x20)
    0x15ec6: v15ec6 = MLOAD v472_0
    0x15ec8: MSTORE v15ec2, v15ec6
    0x15ec9: v15ec9(0x20) = CONST 
    0x15ecb: v15ecb = ADD v15ec9(0x20), v15ec2
    0x15ecf: v15ecf = MLOAD v472_0
    0x15ed1: v15ed1(0x20) = CONST 
    0x15ed3: v15ed3 = ADD v15ed1(0x20), v472_0
    0x15ed8: v15ed8(0x0) = CONST 
    0x18840: v18840(0x18c) = CONST 
    0x18860: JUMP v18840(0x18c)

    Begin block 0x18c0x460
    prev=[0x15eb6, 0x1950x460], succ=[0x1950x460, 0x1a40x460]
    =================================
    0x18c0x460_0x0: v18c460_0 = PHI v15ed8(0x0), v46019f
    0x18f0x460: v46018f = LT v18c460_0, v15ecf
    0x1900x460: v460190 = ISZERO v46018f
    0x1910x460: v460191(0x1a4) = CONST 
    0x1940x460: JUMPI v460191(0x1a4), v460190

    Begin block 0x1950x460
    prev=[0x18c0x460], succ=[0x18c0x460]
    =================================
    0x1950x460_0x0: v195460_0 = PHI v15ed8(0x0), v46019f
    0x1970x460: v460197 = ADD v15ed3, v195460_0
    0x1980x460: v460198 = MLOAD v460197
    0x19b0x460: v46019b = ADD v195460_0, v15ecb
    0x19c0x460: MSTORE v46019b, v460198
    0x19d0x460: v46019d(0x20) = CONST 
    0x19f0x460: v46019f = ADD v46019d(0x20), v195460_0
    0x1a00x460: v4601a0(0x18c) = CONST 
    0x1a30x460: JUMP v4601a0(0x18c)

    Begin block 0x1a40x460
    prev=[0x18c0x460], succ=[0x1b80x460, 0x1d10x460]
    =================================
    0x1ad0x460: v4601ad = ADD v15ecf, v15ecb
    0x1af0x460: v4601af(0x1f) = CONST 
    0x1b10x460: v4601b1 = AND v4601af(0x1f), v15ecf
    0x1b30x460: v4601b3 = ISZERO v4601b1
    0x1b40x460: v4601b4(0x1d1) = CONST 
    0x1b70x460: JUMPI v4601b4(0x1d1), v4601b3

    Begin block 0x1b80x460
    prev=[0x1a40x460], succ=[0x1d10x460]
    =================================
    0x1ba0x460: v4601ba = SUB v4601ad, v4601b1
    0x1bc0x460: v4601bc = MLOAD v4601ba
    0x1bd0x460: v4601bd(0x1) = CONST 
    0x1c00x460: v4601c0(0x20) = CONST 
    0x1c20x460: v4601c2 = SUB v4601c0(0x20), v4601b1
    0x1c30x460: v4601c3(0x100) = CONST 
    0x1c60x460: v4601c6 = EXP v4601c3(0x100), v4601c2
    0x1c70x460: v4601c7 = SUB v4601c6, v4601bd(0x1)
    0x1c80x460: v4601c8 = NOT v4601c7
    0x1c90x460: v4601c9 = AND v4601c8, v4601bc
    0x1cb0x460: MSTORE v4601ba, v4601c9
    0x1cc0x460: v4601cc(0x20) = CONST 
    0x1ce0x460: v4601ce = ADD v4601cc(0x20), v4601ba
    0x34f20x460: v46034f2(0x1d1) = CONST 
    0x35120x460: JUMP v46034f2(0x1d1)

    Begin block 0x1d10x460
    prev=[0x1a40x460, 0x1b80x460], succ=[]
    =================================
    0x1d10x460_0x1: v1d1460_1 = PHI v4601ce, v4601ad
    0x1d70x460: v4601d7(0x40) = CONST 
    0x1d90x460: v4601d9 = MLOAD v4601d7(0x40)
    0x1dc0x460: v4601dc = SUB v1d1460_1, v4601d9
    0x1de0x460: RETURN v4601d9, v4601dc

}

function changeUpgradeAgent(address)() public {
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
    prev=[0x473], succ=[0xb15]
    =================================
    0x47f: v47f(0x18880) = CONST 
    0x482: v482(0x1) = CONST 
    0x484: v484(0xa0) = CONST 
    0x486: v486(0x2) = CONST 
    0x488: v488(0x10000000000000000000000000000000000000000) = EXP v486(0x2), v484(0xa0)
    0x489: v489(0xffffffffffffffffffffffffffffffffffffffff) = SUB v488(0x10000000000000000000000000000000000000000), v482(0x1)
    0x48a: v48a(0x4) = CONST 
    0x48c: v48c = CALLDATALOAD v48a(0x4)
    0x48d: v48d = AND v48c, v489(0xffffffffffffffffffffffffffffffffffffffff)
    0x48e: v48e(0xb15) = CONST 
    0x491: JUMP v48e(0xb15)

    Begin block 0xb15
    prev=[0x47e], succ=[0xb2c, 0xb30]
    =================================
    0xb16: vb16(0x0) = CONST 
    0xb18: vb18 = SLOAD vb16(0x0)
    0xb19: vb19 = CALLER 
    0xb1a: vb1a(0x1) = CONST 
    0xb1c: vb1c(0xa0) = CONST 
    0xb1e: vb1e(0x2) = CONST 
    0xb20: vb20(0x10000000000000000000000000000000000000000) = EXP vb1e(0x2), vb1c(0xa0)
    0xb21: vb21(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb20(0x10000000000000000000000000000000000000000), vb1a(0x1)
    0xb24: vb24 = AND vb21(0xffffffffffffffffffffffffffffffffffffffff), vb19
    0xb26: vb26 = AND vb18, vb21(0xffffffffffffffffffffffffffffffffffffffff)
    0xb27: vb27 = EQ vb26, vb24
    0xb28: vb28(0xb30) = CONST 
    0xb2b: JUMPI vb28(0xb30), vb27

    Begin block 0xb2c
    prev=[0xb15], succ=[]
    =================================
    0xb2c: vb2c(0x0) = CONST 
    0xb2f: REVERT vb2c(0x0), vb2c(0x0)

    Begin block 0xb30
    prev=[0xb15], succ=[0xb39, 0xb3d]
    =================================
    0xb31: vb31(0x9) = CONST 
    0xb33: vb33 = SLOAD vb31(0x9)
    0xb34: vb34 = ISZERO vb33
    0xb35: vb35(0xb3d) = CONST 
    0xb38: JUMPI vb35(0xb3d), vb34

    Begin block 0xb39
    prev=[0xb30], succ=[]
    =================================
    0xb39: vb39(0x0) = CONST 
    0xb3c: REVERT vb39(0x0), vb39(0x0)

    Begin block 0xb3d
    prev=[0xb30], succ=[0xba4, 0xba8]
    =================================
    0xb3e: vb3e(0x8) = CONST 
    0xb41: vb41 = SLOAD vb3e(0x8)
    0xb42: vb42(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb57: vb57(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb42(0xffffffffffffffffffffffffffffffffffffffff)
    0xb58: vb58 = AND vb57(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb41
    0xb59: vb59(0x1) = CONST 
    0xb5b: vb5b(0xa0) = CONST 
    0xb5d: vb5d(0x2) = CONST 
    0xb5f: vb5f(0x10000000000000000000000000000000000000000) = EXP vb5d(0x2), vb5b(0xa0)
    0xb60: vb60(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb5f(0x10000000000000000000000000000000000000000), vb59(0x1)
    0xb63: vb63 = AND vb60(0xffffffffffffffffffffffffffffffffffffffff), v48d
    0xb67: vb67 = OR vb63, vb58
    0xb6b: SSTORE vb3e(0x8), vb67
    0xb6c: vb6c = AND vb60(0xffffffffffffffffffffffffffffffffffffffff), vb67
    0xb6d: vb6d(0x61d3d7a6) = CONST 
    0xb72: vb72(0x0) = CONST 
    0xb74: vb74(0x40) = CONST 
    0xb76: vb76 = MLOAD vb74(0x40)
    0xb77: vb77(0x20) = CONST 
    0xb79: vb79 = ADD vb77(0x20), vb76
    0xb7a: MSTORE vb79, vb72(0x0)
    0xb7b: vb7b(0x40) = CONST 
    0xb7d: vb7d = MLOAD vb7b(0x40)
    0xb7f: vb7f(0xffffffff) = CONST 
    0xb84: vb84(0x61d3d7a6) = AND vb7f(0xffffffff), vb6d(0x61d3d7a6)
    0xb85: vb85(0xe0) = CONST 
    0xb87: vb87(0x2) = CONST 
    0xb89: vb89(0x100000000000000000000000000000000000000000000000000000000) = EXP vb87(0x2), vb85(0xe0)
    0xb8a: vb8a(0x61d3d7a600000000000000000000000000000000000000000000000000000000) = MUL vb89(0x100000000000000000000000000000000000000000000000000000000), vb84(0x61d3d7a6)
    0xb8c: MSTORE vb7d, vb8a(0x61d3d7a600000000000000000000000000000000000000000000000000000000)
    0xb8d: vb8d(0x4) = CONST 
    0xb8f: vb8f = ADD vb8d(0x4), vb7d
    0xb90: vb90(0x20) = CONST 
    0xb92: vb92(0x40) = CONST 
    0xb94: vb94 = MLOAD vb92(0x40)
    0xb97: vb97 = SUB vb8f, vb94
    0xb99: vb99(0x0) = CONST 
    0xb9d: vb9d = EXTCODESIZE vb6c
    0xb9e: vb9e = ISZERO vb9d
    0xb9f: vb9f = ISZERO vb9e
    0xba0: vba0(0xba8) = CONST 
    0xba3: JUMPI vba0(0xba8), vb9f

    Begin block 0xba4
    prev=[0xb3d], succ=[]
    =================================
    0xba4: vba4(0x0) = CONST 
    0xba7: REVERT vba4(0x0), vba4(0x0)

    Begin block 0xba8
    prev=[0xb3d], succ=[0xbb5, 0xbb9]
    =================================
    0xba9: vba9(0x2c6) = CONST 
    0xbac: vbac = GAS 
    0xbad: vbad = SUB vbac, vba9(0x2c6)
    0xbae: vbae = CALL vbad, vb6c, vb99(0x0), vb94, vb97, vb94, vb90(0x20)
    0xbaf: vbaf = ISZERO vbae
    0xbb0: vbb0 = ISZERO vbaf
    0xbb1: vbb1(0xbb9) = CONST 
    0xbb4: JUMPI vbb1(0xbb9), vbb0

    Begin block 0xbb5
    prev=[0xba8], succ=[]
    =================================
    0xbb5: vbb5(0x0) = CONST 
    0xbb8: REVERT vbb5(0x0), vbb5(0x0)

    Begin block 0xbb9
    prev=[0xba8], succ=[0xbca, 0xbce]
    =================================
    0xbbd: vbbd(0x40) = CONST 
    0xbbf: vbbf = MLOAD vbbd(0x40)
    0xbc1: vbc1 = MLOAD vbbf
    0xbc4: vbc4 = ISZERO vbc1
    0xbc5: vbc5 = ISZERO vbc4
    0xbc6: vbc6(0xbce) = CONST 
    0xbc9: JUMPI vbc6(0xbce), vbc5

    Begin block 0xbca
    prev=[0xbb9], succ=[]
    =================================
    0xbca: vbca(0x0) = CONST 
    0xbcd: REVERT vbca(0x0), vbca(0x0)

    Begin block 0xbce
    prev=[0xbb9], succ=[0x18880]
    =================================
    0xbcf: vbcf(0x9120de04043d2b48750b029e0af279f60251553365aa3fc23ee8d2161ed02bc0) = CONST 
    0xbf1: vbf1(0x40) = CONST 
    0xbf3: vbf3 = MLOAD vbf1(0x40)
    0xbf4: vbf4(0x1) = CONST 
    0xbf6: vbf6(0xa0) = CONST 
    0xbf8: vbf8(0x2) = CONST 
    0xbfa: vbfa(0x10000000000000000000000000000000000000000) = EXP vbf8(0x2), vbf6(0xa0)
    0xbfb: vbfb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbfa(0x10000000000000000000000000000000000000000), vbf4(0x1)
    0xbfe: vbfe = AND v48d, vbfb(0xffffffffffffffffffffffffffffffffffffffff)
    0xc00: MSTORE vbf3, vbfe
    0xc01: vc01(0x20) = CONST 
    0xc03: vc03 = ADD vc01(0x20), vbf3
    0xc04: vc04(0x40) = CONST 
    0xc06: vc06 = MLOAD vc04(0x40)
    0xc09: vc09 = SUB vc03, vc06
    0xc0b: LOG1 vc06, vc09, vbcf(0x9120de04043d2b48750b029e0af279f60251553365aa3fc23ee8d2161ed02bc0)
    0xc0d: JUMP v47f(0x18880)

    Begin block 0x18880
    prev=[0xbce], succ=[]
    =================================
    0x18881: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x492
    prev=[], succ=[0x499, 0x49d]
    =================================
    0x493: v493 = CALLVALUE 
    0x494: v494 = ISZERO v493
    0x495: v495(0x49d) = CONST 
    0x498: JUMPI v495(0x49d), v494

    Begin block 0x499
    prev=[0x492], succ=[]
    =================================
    0x499: v499(0x0) = CONST 
    0x49c: REVERT v499(0x0), v499(0x0)

    Begin block 0x49d
    prev=[0x492], succ=[0x188a1]
    =================================
    0x49e: v49e(0x188a1) = CONST 
    0x4a1: v4a1(0x1) = CONST 
    0x4a3: v4a3(0xa0) = CONST 
    0x4a5: v4a5(0x2) = CONST 
    0x4a7: v4a7(0x10000000000000000000000000000000000000000) = EXP v4a5(0x2), v4a3(0xa0)
    0x4a8: v4a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4a7(0x10000000000000000000000000000000000000000), v4a1(0x1)
    0x4a9: v4a9(0x4) = CONST 
    0x4ab: v4ab = CALLDATALOAD v4a9(0x4)
    0x4ac: v4ac = AND v4ab, v4a8(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ad: v4ad(0x24) = CONST 
    0x4af: v4af = CALLDATALOAD v4ad(0x24)
    0x4b0: v4b0(0xc0e) = CONST 
    0x4b3: v4b3_0 = CALLPRIVATE v4b0(0xc0e), v4af, v4ac, v49e(0x188a1)

    Begin block 0x188a1
    prev=[0x49d], succ=[]
    =================================
    0x188a2: v188a2(0x40) = CONST 
    0x188a4: v188a4 = MLOAD v188a2(0x40)
    0x188a6: v188a6 = ISZERO v4b3_0
    0x188a7: v188a7 = ISZERO v188a6
    0x188a9: MSTORE v188a4, v188a7
    0x188aa: v188aa(0x20) = CONST 
    0x188ac: v188ac = ADD v188aa(0x20), v188a4
    0x188ad: v188ad(0x40) = CONST 
    0x188af: v188af = MLOAD v188ad(0x40)
    0x188b2: v188b2 = SUB v188ac, v188af
    0x188b4: RETURN v188af, v188b2

}

function freezeUpgrade()() public {
    Begin block 0x4b4
    prev=[], succ=[0x4bb, 0x4bf]
    =================================
    0x4b5: v4b5 = CALLVALUE 
    0x4b6: v4b6 = ISZERO v4b5
    0x4b7: v4b7(0x4bf) = CONST 
    0x4ba: JUMPI v4b7(0x4bf), v4b6

    Begin block 0x4bb
    prev=[0x4b4], succ=[]
    =================================
    0x4bb: v4bb(0x0) = CONST 
    0x4be: REVERT v4bb(0x0), v4bb(0x0)

    Begin block 0x4bf
    prev=[0x4b4], succ=[0xc2c]
    =================================
    0x4c0: v4c0(0x188d4) = CONST 
    0x4c3: v4c3(0xc2c) = CONST 
    0x4c6: JUMP v4c3(0xc2c)

    Begin block 0xc2c
    prev=[0x4bf], succ=[0xc43, 0xc47]
    =================================
    0xc2d: vc2d(0x0) = CONST 
    0xc2f: vc2f = SLOAD vc2d(0x0)
    0xc30: vc30 = CALLER 
    0xc31: vc31(0x1) = CONST 
    0xc33: vc33(0xa0) = CONST 
    0xc35: vc35(0x2) = CONST 
    0xc37: vc37(0x10000000000000000000000000000000000000000) = EXP vc35(0x2), vc33(0xa0)
    0xc38: vc38(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc37(0x10000000000000000000000000000000000000000), vc31(0x1)
    0xc3b: vc3b = AND vc38(0xffffffffffffffffffffffffffffffffffffffff), vc30
    0xc3d: vc3d = AND vc2f, vc38(0xffffffffffffffffffffffffffffffffffffffff)
    0xc3e: vc3e = EQ vc3d, vc3b
    0xc3f: vc3f(0xc47) = CONST 
    0xc42: JUMPI vc3f(0xc47), vc3e

    Begin block 0xc43
    prev=[0xc2c], succ=[]
    =================================
    0xc43: vc43(0x0) = CONST 
    0xc46: REVERT vc43(0x0), vc43(0x0)

    Begin block 0xc47
    prev=[0xc2c], succ=[0x188d4]
    =================================
    0xc48: vc48(0x8) = CONST 
    0xc4b: vc4b = SLOAD vc48(0x8)
    0xc4c: vc4c(0xff0000000000000000000000000000000000000000) = CONST 
    0xc62: vc62(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT vc4c(0xff0000000000000000000000000000000000000000)
    0xc63: vc63 = AND vc62(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), vc4b
    0xc65: SSTORE vc48(0x8), vc63
    0xc66: vc66(0xf16e551f33451711621830fd6c7873a4d7fb065b97e0f1519599a4559cf5e5a5) = CONST 
    0xc87: vc87(0x40) = CONST 
    0xc89: vc89 = MLOAD vc87(0x40)
    0xc8a: vc8a(0x40) = CONST 
    0xc8c: vc8c = MLOAD vc8a(0x40)
    0xc8f: vc8f = SUB vc89, vc8c
    0xc91: LOG1 vc8c, vc8f, vc66(0xf16e551f33451711621830fd6c7873a4d7fb065b97e0f1519599a4559cf5e5a5)
    0xc92: JUMP v4c0(0x188d4)

    Begin block 0x188d4
    prev=[0xc47], succ=[]
    =================================
    0x188d5: STOP 

}

function totalUpgraded()() public {
    Begin block 0x4c7
    prev=[], succ=[0x4ce, 0x4d2]
    =================================
    0x4c8: v4c8 = CALLVALUE 
    0x4c9: v4c9 = ISZERO v4c8
    0x4ca: v4ca(0x4d2) = CONST 
    0x4cd: JUMPI v4ca(0x4d2), v4c9

    Begin block 0x4ce
    prev=[0x4c7], succ=[]
    =================================
    0x4ce: v4ce(0x0) = CONST 
    0x4d1: REVERT v4ce(0x0), v4ce(0x0)

    Begin block 0x4d2
    prev=[0x4c7], succ=[0xc93]
    =================================
    0x4d3: v4d3(0x188f5) = CONST 
    0x4d6: v4d6(0xc93) = CONST 
    0x4d9: JUMP v4d6(0xc93)

    Begin block 0xc93
    prev=[0x4d2], succ=[0x188f5]
    =================================
    0xc94: vc94(0x9) = CONST 
    0xc96: vc96 = SLOAD vc94(0x9)
    0xc98: JUMP v4d3(0x188f5)

    Begin block 0x188f5
    prev=[0xc93], succ=[]
    =================================
    0x188f6: v188f6(0x40) = CONST 
    0x188f8: v188f8 = MLOAD v188f6(0x40)
    0x188fb: MSTORE v188f8, vc96
    0x188fc: v188fc(0x20) = CONST 
    0x188fe: v188fe = ADD v188fc(0x20), v188f8
    0x188ff: v188ff(0x40) = CONST 
    0x18901: v18901 = MLOAD v188ff(0x40)
    0x18904: v18904 = SUB v188fe, v18901
    0x18906: RETURN v18901, v18904

}

function unfreezeTransfer()() public {
    Begin block 0x4da
    prev=[], succ=[0x4e1, 0x4e5]
    =================================
    0x4db: v4db = CALLVALUE 
    0x4dc: v4dc = ISZERO v4db
    0x4dd: v4dd(0x4e5) = CONST 
    0x4e0: JUMPI v4dd(0x4e5), v4dc

    Begin block 0x4e1
    prev=[0x4da], succ=[]
    =================================
    0x4e1: v4e1(0x0) = CONST 
    0x4e4: REVERT v4e1(0x0), v4e1(0x0)

    Begin block 0x4e5
    prev=[0x4da], succ=[0xc99]
    =================================
    0x4e6: v4e6(0x18926) = CONST 
    0x4e9: v4e9(0xc99) = CONST 
    0x4ec: JUMP v4e9(0xc99)

    Begin block 0xc99
    prev=[0x4e5], succ=[0xcb0, 0xcb4]
    =================================
    0xc9a: vc9a(0x0) = CONST 
    0xc9c: vc9c = SLOAD vc9a(0x0)
    0xc9d: vc9d = CALLER 
    0xc9e: vc9e(0x1) = CONST 
    0xca0: vca0(0xa0) = CONST 
    0xca2: vca2(0x2) = CONST 
    0xca4: vca4(0x10000000000000000000000000000000000000000) = EXP vca2(0x2), vca0(0xa0)
    0xca5: vca5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vca4(0x10000000000000000000000000000000000000000), vc9e(0x1)
    0xca8: vca8 = AND vca5(0xffffffffffffffffffffffffffffffffffffffff), vc9d
    0xcaa: vcaa = AND vc9c, vca5(0xffffffffffffffffffffffffffffffffffffffff)
    0xcab: vcab = EQ vcaa, vca8
    0xcac: vcac(0xcb4) = CONST 
    0xcaf: JUMPI vcac(0xcb4), vcab

    Begin block 0xcb0
    prev=[0xc99], succ=[]
    =================================
    0xcb0: vcb0(0x0) = CONST 
    0xcb3: REVERT vcb0(0x0), vcb0(0x0)

    Begin block 0xcb4
    prev=[0xc99], succ=[0x18926]
    =================================
    0xcb5: vcb5(0xa) = CONST 
    0xcb8: vcb8 = SLOAD vcb5(0xa)
    0xcb9: vcb9(0xff) = CONST 
    0xcbb: vcbb(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vcb9(0xff)
    0xcbc: vcbc = AND vcbb(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vcb8
    0xcbd: vcbd(0x1) = CONST 
    0xcbf: vcbf = OR vcbd(0x1), vcbc
    0xcc1: SSTORE vcb5(0xa), vcbf
    0xcc2: vcc2(0x6b28a9ea65b0490a70c326753837660974732ce02a120ef66e0a0ee1e91ba513) = CONST 
    0xce3: vce3(0x40) = CONST 
    0xce5: vce5 = MLOAD vce3(0x40)
    0xce6: vce6(0x40) = CONST 
    0xce8: vce8 = MLOAD vce6(0x40)
    0xceb: vceb = SUB vce5, vce8
    0xced: LOG1 vce8, vceb, vcc2(0x6b28a9ea65b0490a70c326753837660974732ce02a120ef66e0a0ee1e91ba513)
    0xcee: JUMP v4e6(0x18926)

    Begin block 0x18926
    prev=[0xcb4], succ=[]
    =================================
    0x18927: STOP 

}

function upgrade()() public {
    Begin block 0x4ed
    prev=[], succ=[0x4f4, 0x4f8]
    =================================
    0x4ee: v4ee = CALLVALUE 
    0x4ef: v4ef = ISZERO v4ee
    0x4f0: v4f0(0x4f8) = CONST 
    0x4f3: JUMPI v4f0(0x4f8), v4ef

    Begin block 0x4f4
    prev=[0x4ed], succ=[]
    =================================
    0x4f4: v4f4(0x0) = CONST 
    0x4f7: REVERT v4f4(0x0), v4f4(0x0)

    Begin block 0x4f8
    prev=[0x4ed], succ=[0x18947]
    =================================
    0x4f9: v4f9(0x18947) = CONST 
    0x4fc: v4fc(0xcef) = CONST 
    0x4ff: CALLPRIVATE v4fc(0xcef), v4f9(0x18947)

    Begin block 0x18947
    prev=[0x4f8], succ=[]
    =================================
    0x18948: STOP 

}

function increaseApproval(address,uint256)() public {
    Begin block 0x500
    prev=[], succ=[0x507, 0x50b]
    =================================
    0x501: v501 = CALLVALUE 
    0x502: v502 = ISZERO v501
    0x503: v503(0x50b) = CONST 
    0x506: JUMPI v503(0x50b), v502

    Begin block 0x507
    prev=[0x500], succ=[]
    =================================
    0x507: v507(0x0) = CONST 
    0x50a: REVERT v507(0x0), v507(0x0)

    Begin block 0x50b
    prev=[0x500], succ=[0x18968]
    =================================
    0x50c: v50c(0x18968) = CONST 
    0x50f: v50f(0x1) = CONST 
    0x511: v511(0xa0) = CONST 
    0x513: v513(0x2) = CONST 
    0x515: v515(0x10000000000000000000000000000000000000000) = EXP v513(0x2), v511(0xa0)
    0x516: v516(0xffffffffffffffffffffffffffffffffffffffff) = SUB v515(0x10000000000000000000000000000000000000000), v50f(0x1)
    0x517: v517(0x4) = CONST 
    0x519: v519 = CALLDATALOAD v517(0x4)
    0x51a: v51a = AND v519, v516(0xffffffffffffffffffffffffffffffffffffffff)
    0x51b: v51b(0x24) = CONST 
    0x51d: v51d = CALLDATALOAD v51b(0x24)
    0x51e: v51e(0xd3d) = CONST 
    0x521: v521_0 = CALLPRIVATE v51e(0xd3d), v51d, v51a, v50c(0x18968)

    Begin block 0x18968
    prev=[0x50b], succ=[]
    =================================
    0x18969: v18969(0x40) = CONST 
    0x1896b: v1896b = MLOAD v18969(0x40)
    0x1896d: v1896d = ISZERO v521_0
    0x1896e: v1896e = ISZERO v1896d
    0x18970: MSTORE v1896b, v1896e
    0x18971: v18971(0x20) = CONST 
    0x18973: v18973 = ADD v18971(0x20), v1896b
    0x18974: v18974(0x40) = CONST 
    0x18976: v18976 = MLOAD v18974(0x40)
    0x18979: v18979 = SUB v18973, v18976
    0x1897b: RETURN v18976, v18979

}

function allowance(address,address)() public {
    Begin block 0x522
    prev=[], succ=[0x529, 0x52d]
    =================================
    0x523: v523 = CALLVALUE 
    0x524: v524 = ISZERO v523
    0x525: v525(0x52d) = CONST 
    0x528: JUMPI v525(0x52d), v524

    Begin block 0x529
    prev=[0x522], succ=[]
    =================================
    0x529: v529(0x0) = CONST 
    0x52c: REVERT v529(0x0), v529(0x0)

    Begin block 0x52d
    prev=[0x522], succ=[0xd5b]
    =================================
    0x52e: v52e(0x1899b) = CONST 
    0x531: v531(0x1) = CONST 
    0x533: v533(0xa0) = CONST 
    0x535: v535(0x2) = CONST 
    0x537: v537(0x10000000000000000000000000000000000000000) = EXP v535(0x2), v533(0xa0)
    0x538: v538(0xffffffffffffffffffffffffffffffffffffffff) = SUB v537(0x10000000000000000000000000000000000000000), v531(0x1)
    0x539: v539(0x4) = CONST 
    0x53b: v53b = CALLDATALOAD v539(0x4)
    0x53d: v53d = AND v538(0xffffffffffffffffffffffffffffffffffffffff), v53b
    0x53f: v53f(0x24) = CONST 
    0x541: v541 = CALLDATALOAD v53f(0x24)
    0x542: v542 = AND v541, v538(0xffffffffffffffffffffffffffffffffffffffff)
    0x543: v543(0xd5b) = CONST 
    0x546: JUMP v543(0xd5b)

    Begin block 0xd5b
    prev=[0x52d], succ=[0x1899b]
    =================================
    0xd5c: vd5c(0x1) = CONST 
    0xd5e: vd5e(0xa0) = CONST 
    0xd60: vd60(0x2) = CONST 
    0xd62: vd62(0x10000000000000000000000000000000000000000) = EXP vd60(0x2), vd5e(0xa0)
    0xd63: vd63(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd62(0x10000000000000000000000000000000000000000), vd5c(0x1)
    0xd66: vd66 = AND vd63(0xffffffffffffffffffffffffffffffffffffffff), v53d
    0xd67: vd67(0x0) = CONST 
    0xd6b: MSTORE vd67(0x0), vd66
    0xd6c: vd6c(0x6) = CONST 
    0xd6e: vd6e(0x20) = CONST 
    0xd72: MSTORE vd6e(0x20), vd6c(0x6)
    0xd73: vd73(0x40) = CONST 
    0xd77: vd77 = SHA3 vd67(0x0), vd73(0x40)
    0xd7b: vd7b = AND vd63(0xffffffffffffffffffffffffffffffffffffffff), v542
    0xd7d: MSTORE vd67(0x0), vd7b
    0xd81: MSTORE vd6e(0x20), vd77
    0xd82: vd82 = SHA3 vd67(0x0), vd73(0x40)
    0xd83: vd83 = SLOAD vd82
    0xd85: JUMP v52e(0x1899b)

    Begin block 0x1899b
    prev=[0xd5b], succ=[]
    =================================
    0x1899c: v1899c(0x40) = CONST 
    0x1899e: v1899e = MLOAD v1899c(0x40)
    0x189a1: MSTORE v1899e, vd83
    0x189a2: v189a2(0x20) = CONST 
    0x189a4: v189a4 = ADD v189a2(0x20), v1899e
    0x189a5: v189a5(0x40) = CONST 
    0x189a7: v189a7 = MLOAD v189a5(0x40)
    0x189aa: v189aa = SUB v189a4, v189a7
    0x189ac: RETURN v189a7, v189aa

}

function changeUpgradeMaster(address)() public {
    Begin block 0x547
    prev=[], succ=[0x54e, 0x552]
    =================================
    0x548: v548 = CALLVALUE 
    0x549: v549 = ISZERO v548
    0x54a: v54a(0x552) = CONST 
    0x54d: JUMPI v54a(0x552), v549

    Begin block 0x54e
    prev=[0x547], succ=[]
    =================================
    0x54e: v54e(0x0) = CONST 
    0x551: REVERT v54e(0x0), v54e(0x0)

    Begin block 0x552
    prev=[0x547], succ=[0xd86]
    =================================
    0x553: v553(0x189cc) = CONST 
    0x556: v556(0x1) = CONST 
    0x558: v558(0xa0) = CONST 
    0x55a: v55a(0x2) = CONST 
    0x55c: v55c(0x10000000000000000000000000000000000000000) = EXP v55a(0x2), v558(0xa0)
    0x55d: v55d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55c(0x10000000000000000000000000000000000000000), v556(0x1)
    0x55e: v55e(0x4) = CONST 
    0x560: v560 = CALLDATALOAD v55e(0x4)
    0x561: v561 = AND v560, v55d(0xffffffffffffffffffffffffffffffffffffffff)
    0x562: v562(0xd86) = CONST 
    0x565: JUMP v562(0xd86)

    Begin block 0xd86
    prev=[0x552], succ=[0xd9d, 0xda1]
    =================================
    0xd87: vd87(0x0) = CONST 
    0xd89: vd89 = SLOAD vd87(0x0)
    0xd8a: vd8a = CALLER 
    0xd8b: vd8b(0x1) = CONST 
    0xd8d: vd8d(0xa0) = CONST 
    0xd8f: vd8f(0x2) = CONST 
    0xd91: vd91(0x10000000000000000000000000000000000000000) = EXP vd8f(0x2), vd8d(0xa0)
    0xd92: vd92(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd91(0x10000000000000000000000000000000000000000), vd8b(0x1)
    0xd95: vd95 = AND vd92(0xffffffffffffffffffffffffffffffffffffffff), vd8a
    0xd97: vd97 = AND vd89, vd92(0xffffffffffffffffffffffffffffffffffffffff)
    0xd98: vd98 = EQ vd97, vd95
    0xd99: vd99(0xda1) = CONST 
    0xd9c: JUMPI vd99(0xda1), vd98

    Begin block 0xd9d
    prev=[0xd86], succ=[]
    =================================
    0xd9d: vd9d(0x0) = CONST 
    0xda0: REVERT vd9d(0x0), vd9d(0x0)

    Begin block 0xda1
    prev=[0xd86], succ=[0xdb2, 0xdb6]
    =================================
    0xda2: vda2(0x1) = CONST 
    0xda4: vda4(0xa0) = CONST 
    0xda6: vda6(0x2) = CONST 
    0xda8: vda8(0x10000000000000000000000000000000000000000) = EXP vda6(0x2), vda4(0xa0)
    0xda9: vda9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vda8(0x10000000000000000000000000000000000000000), vda2(0x1)
    0xdab: vdab = AND v561, vda9(0xffffffffffffffffffffffffffffffffffffffff)
    0xdac: vdac = ISZERO vdab
    0xdad: vdad = ISZERO vdac
    0xdae: vdae(0xdb6) = CONST 
    0xdb1: JUMPI vdae(0xdb6), vdad

    Begin block 0xdb2
    prev=[0xda1], succ=[]
    =================================
    0xdb2: vdb2(0x0) = CONST 
    0xdb5: REVERT vdb2(0x0), vdb2(0x0)

    Begin block 0xdb6
    prev=[0xda1], succ=[0x189cc]
    =================================
    0xdb7: vdb7(0x7) = CONST 
    0xdba: vdba = SLOAD vdb7(0x7)
    0xdbb: vdbb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd0: vdd0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vdbb(0xffffffffffffffffffffffffffffffffffffffff)
    0xdd1: vdd1 = AND vdd0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vdba
    0xdd2: vdd2(0x1) = CONST 
    0xdd4: vdd4(0xa0) = CONST 
    0xdd6: vdd6(0x2) = CONST 
    0xdd8: vdd8(0x10000000000000000000000000000000000000000) = EXP vdd6(0x2), vdd4(0xa0)
    0xdd9: vdd9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdd8(0x10000000000000000000000000000000000000000), vdd2(0x1)
    0xddb: vddb = AND v561, vdd9(0xffffffffffffffffffffffffffffffffffffffff)
    0xddc: vddc = OR vddb, vdd1
    0xdde: SSTORE vdb7(0x7), vddc
    0xddf: vddf(0x8f3956a45b725a7c48b08fdff733c3b1c95502c2d7537b685557b0279b85381d) = CONST 
    0xe01: ve01(0x40) = CONST 
    0xe03: ve03 = MLOAD ve01(0x40)
    0xe04: ve04(0x1) = CONST 
    0xe06: ve06(0xa0) = CONST 
    0xe08: ve08(0x2) = CONST 
    0xe0a: ve0a(0x10000000000000000000000000000000000000000) = EXP ve08(0x2), ve06(0xa0)
    0xe0b: ve0b(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve0a(0x10000000000000000000000000000000000000000), ve04(0x1)
    0xe0e: ve0e = AND v561, ve0b(0xffffffffffffffffffffffffffffffffffffffff)
    0xe10: MSTORE ve03, ve0e
    0xe11: ve11(0x20) = CONST 
    0xe13: ve13 = ADD ve11(0x20), ve03
    0xe14: ve14(0x40) = CONST 
    0xe16: ve16 = MLOAD ve14(0x40)
    0xe19: ve19 = SUB ve13, ve16
    0xe1b: LOG1 ve16, ve19, vddf(0x8f3956a45b725a7c48b08fdff733c3b1c95502c2d7537b685557b0279b85381d)
    0xe1d: JUMP v553(0x189cc)

    Begin block 0x189cc
    prev=[0xdb6], succ=[]
    =================================
    0x189cd: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x566
    prev=[], succ=[0x56d, 0x571]
    =================================
    0x567: v567 = CALLVALUE 
    0x568: v568 = ISZERO v567
    0x569: v569(0x571) = CONST 
    0x56c: JUMPI v569(0x571), v568

    Begin block 0x56d
    prev=[0x566], succ=[]
    =================================
    0x56d: v56d(0x0) = CONST 
    0x570: REVERT v56d(0x0), v56d(0x0)

    Begin block 0x571
    prev=[0x566], succ=[0xe1e]
    =================================
    0x572: v572(0x189ed) = CONST 
    0x575: v575(0x1) = CONST 
    0x577: v577(0xa0) = CONST 
    0x579: v579(0x2) = CONST 
    0x57b: v57b(0x10000000000000000000000000000000000000000) = EXP v579(0x2), v577(0xa0)
    0x57c: v57c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v57b(0x10000000000000000000000000000000000000000), v575(0x1)
    0x57d: v57d(0x4) = CONST 
    0x57f: v57f = CALLDATALOAD v57d(0x4)
    0x580: v580 = AND v57f, v57c(0xffffffffffffffffffffffffffffffffffffffff)
    0x581: v581(0xe1e) = CONST 
    0x584: JUMP v581(0xe1e)

    Begin block 0xe1e
    prev=[0x571], succ=[0xe35, 0xe39]
    =================================
    0xe1f: ve1f(0x0) = CONST 
    0xe21: ve21 = SLOAD ve1f(0x0)
    0xe22: ve22 = CALLER 
    0xe23: ve23(0x1) = CONST 
    0xe25: ve25(0xa0) = CONST 
    0xe27: ve27(0x2) = CONST 
    0xe29: ve29(0x10000000000000000000000000000000000000000) = EXP ve27(0x2), ve25(0xa0)
    0xe2a: ve2a(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve29(0x10000000000000000000000000000000000000000), ve23(0x1)
    0xe2d: ve2d = AND ve2a(0xffffffffffffffffffffffffffffffffffffffff), ve22
    0xe2f: ve2f = AND ve21, ve2a(0xffffffffffffffffffffffffffffffffffffffff)
    0xe30: ve30 = EQ ve2f, ve2d
    0xe31: ve31(0xe39) = CONST 
    0xe34: JUMPI ve31(0xe39), ve30

    Begin block 0xe35
    prev=[0xe1e], succ=[]
    =================================
    0xe35: ve35(0x0) = CONST 
    0xe38: REVERT ve35(0x0), ve35(0x0)

    Begin block 0xe39
    prev=[0xe1e], succ=[0xe4a, 0xe4e]
    =================================
    0xe3a: ve3a(0x1) = CONST 
    0xe3c: ve3c(0xa0) = CONST 
    0xe3e: ve3e(0x2) = CONST 
    0xe40: ve40(0x10000000000000000000000000000000000000000) = EXP ve3e(0x2), ve3c(0xa0)
    0xe41: ve41(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve40(0x10000000000000000000000000000000000000000), ve3a(0x1)
    0xe43: ve43 = AND v580, ve41(0xffffffffffffffffffffffffffffffffffffffff)
    0xe44: ve44 = ISZERO ve43
    0xe45: ve45 = ISZERO ve44
    0xe46: ve46(0xe4e) = CONST 
    0xe49: JUMPI ve46(0xe4e), ve45

    Begin block 0xe4a
    prev=[0xe39], succ=[]
    =================================
    0xe4a: ve4a(0x0) = CONST 
    0xe4d: REVERT ve4a(0x0), ve4a(0x0)

    Begin block 0xe4e
    prev=[0xe39], succ=[0x189ed]
    =================================
    0xe4f: ve4f(0x0) = CONST 
    0xe51: ve51 = SLOAD ve4f(0x0)
    0xe52: ve52(0x1) = CONST 
    0xe54: ve54(0xa0) = CONST 
    0xe56: ve56(0x2) = CONST 
    0xe58: ve58(0x10000000000000000000000000000000000000000) = EXP ve56(0x2), ve54(0xa0)
    0xe59: ve59(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve58(0x10000000000000000000000000000000000000000), ve52(0x1)
    0xe5c: ve5c = AND v580, ve59(0xffffffffffffffffffffffffffffffffffffffff)
    0xe5e: ve5e = AND ve51, ve59(0xffffffffffffffffffffffffffffffffffffffff)
    0xe5f: ve5f(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xe80: ve80(0x40) = CONST 
    0xe82: ve82 = MLOAD ve80(0x40)
    0xe83: ve83(0x40) = CONST 
    0xe85: ve85 = MLOAD ve83(0x40)
    0xe88: ve88 = SUB ve82, ve85
    0xe8a: LOG3 ve85, ve88, ve5f(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), ve5e, ve5c
    0xe8b: ve8b(0x0) = CONST 
    0xe8e: ve8e = SLOAD ve8b(0x0)
    0xe8f: ve8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea4: vea4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT ve8f(0xffffffffffffffffffffffffffffffffffffffff)
    0xea5: vea5 = AND vea4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), ve8e
    0xea6: vea6(0x1) = CONST 
    0xea8: vea8(0xa0) = CONST 
    0xeaa: veaa(0x2) = CONST 
    0xeac: veac(0x10000000000000000000000000000000000000000) = EXP veaa(0x2), vea8(0xa0)
    0xead: vead(0xffffffffffffffffffffffffffffffffffffffff) = SUB veac(0x10000000000000000000000000000000000000000), vea6(0x1)
    0xeb1: veb1 = AND vead(0xffffffffffffffffffffffffffffffffffffffff), v580
    0xeb5: veb5 = OR veb1, vea5
    0xeb7: SSTORE ve8b(0x0), veb5
    0xeb8: JUMP v572(0x189ed)

    Begin block 0x189ed
    prev=[0xe4e], succ=[]
    =================================
    0x189ee: STOP 

}

function unfreezeUpgrade()() public {
    Begin block 0x585
    prev=[], succ=[0x58c, 0x590]
    =================================
    0x586: v586 = CALLVALUE 
    0x587: v587 = ISZERO v586
    0x588: v588(0x590) = CONST 
    0x58b: JUMPI v588(0x590), v587

    Begin block 0x58c
    prev=[0x585], succ=[]
    =================================
    0x58c: v58c(0x0) = CONST 
    0x58f: REVERT v58c(0x0), v58c(0x0)

    Begin block 0x590
    prev=[0x585], succ=[0xeb9]
    =================================
    0x591: v591(0x18a0e) = CONST 
    0x594: v594(0xeb9) = CONST 
    0x597: JUMP v594(0xeb9)

    Begin block 0xeb9
    prev=[0x590], succ=[0xed0, 0xed4]
    =================================
    0xeba: veba(0x0) = CONST 
    0xebc: vebc = SLOAD veba(0x0)
    0xebd: vebd = CALLER 
    0xebe: vebe(0x1) = CONST 
    0xec0: vec0(0xa0) = CONST 
    0xec2: vec2(0x2) = CONST 
    0xec4: vec4(0x10000000000000000000000000000000000000000) = EXP vec2(0x2), vec0(0xa0)
    0xec5: vec5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vec4(0x10000000000000000000000000000000000000000), vebe(0x1)
    0xec8: vec8 = AND vec5(0xffffffffffffffffffffffffffffffffffffffff), vebd
    0xeca: veca = AND vebc, vec5(0xffffffffffffffffffffffffffffffffffffffff)
    0xecb: vecb = EQ veca, vec8
    0xecc: vecc(0xed4) = CONST 
    0xecf: JUMPI vecc(0xed4), vecb

    Begin block 0xed0
    prev=[0xeb9], succ=[]
    =================================
    0xed0: ved0(0x0) = CONST 
    0xed3: REVERT ved0(0x0), ved0(0x0)

    Begin block 0xed4
    prev=[0xeb9], succ=[0x18a0e]
    =================================
    0xed5: ved5(0x8) = CONST 
    0xed8: ved8 = SLOAD ved5(0x8)
    0xed9: ved9(0xff0000000000000000000000000000000000000000) = CONST 
    0xeef: veef(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT ved9(0xff0000000000000000000000000000000000000000)
    0xef0: vef0 = AND veef(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), ved8
    0xef1: vef1(0xa0) = CONST 
    0xef3: vef3(0x2) = CONST 
    0xef5: vef5(0x10000000000000000000000000000000000000000) = EXP vef3(0x2), vef1(0xa0)
    0xef6: vef6 = OR vef5(0x10000000000000000000000000000000000000000), vef0
    0xef8: SSTORE ved5(0x8), vef6
    0xef9: vef9(0x1180ded4e87fc2487b12b01ab13e067f1d4df53b2a226e7aaac784c4d6717dae) = CONST 
    0xf1a: vf1a(0x40) = CONST 
    0xf1c: vf1c = MLOAD vf1a(0x40)
    0xf1d: vf1d(0x40) = CONST 
    0xf1f: vf1f = MLOAD vf1d(0x40)
    0xf22: vf22 = SUB vf1c, vf1f
    0xf24: LOG1 vf1f, vf22, vef9(0x1180ded4e87fc2487b12b01ab13e067f1d4df53b2a226e7aaac784c4d6717dae)
    0xf25: JUMP v591(0x18a0e)

    Begin block 0x18a0e
    prev=[0xed4], succ=[]
    =================================
    0x18a0f: STOP 

}

function 0x598(v598arg0) private {
    Begin block 0x598
    prev=[], succ=[0x5e8, 0x18a2f]
    =================================
    0x599: v599(0x1) = CONST 
    0x59c: v59c = SLOAD v599(0x1)
    0x59d: v59d(0x1) = CONST 
    0x5a0: v5a0(0x1) = CONST 
    0x5a2: v5a2 = AND v5a0(0x1), v59c
    0x5a3: v5a3 = ISZERO v5a2
    0x5a4: v5a4(0x100) = CONST 
    0x5a7: v5a7 = MUL v5a4(0x100), v5a3
    0x5a8: v5a8 = SUB v5a7, v59d(0x1)
    0x5a9: v5a9 = AND v5a8, v59c
    0x5aa: v5aa(0x2) = CONST 
    0x5ad: v5ad = DIV v5a9, v5aa(0x2)
    0x5af: v5af(0x1f) = CONST 
    0x5b1: v5b1 = ADD v5af(0x1f), v5ad
    0x5b2: v5b2(0x20) = CONST 
    0x5b6: v5b6 = DIV v5b1, v5b2(0x20)
    0x5b7: v5b7 = MUL v5b6, v5b2(0x20)
    0x5b8: v5b8(0x20) = CONST 
    0x5ba: v5ba = ADD v5b8(0x20), v5b7
    0x5bb: v5bb(0x40) = CONST 
    0x5bd: v5bd = MLOAD v5bb(0x40)
    0x5c0: v5c0 = ADD v5bd, v5ba
    0x5c1: v5c1(0x40) = CONST 
    0x5c3: MSTORE v5c1(0x40), v5c0
    0x5ca: MSTORE v5bd, v5ad
    0x5cb: v5cb(0x20) = CONST 
    0x5cd: v5cd = ADD v5cb(0x20), v5bd
    0x5d0: v5d0 = SLOAD v599(0x1)
    0x5d1: v5d1(0x1) = CONST 
    0x5d4: v5d4(0x1) = CONST 
    0x5d6: v5d6 = AND v5d4(0x1), v5d0
    0x5d7: v5d7 = ISZERO v5d6
    0x5d8: v5d8(0x100) = CONST 
    0x5db: v5db = MUL v5d8(0x100), v5d7
    0x5dc: v5dc = SUB v5db, v5d1(0x1)
    0x5dd: v5dd = AND v5dc, v5d0
    0x5de: v5de(0x2) = CONST 
    0x5e1: v5e1 = DIV v5dd, v5de(0x2)
    0x5e3: v5e3 = ISZERO v5e1
    0x5e4: v5e4(0x18a2f) = CONST 
    0x5e7: JUMPI v5e4(0x18a2f), v5e3

    Begin block 0x5e8
    prev=[0x598], succ=[0x5f0, 0x6030x598]
    =================================
    0x5e9: v5e9(0x1f) = CONST 
    0x5eb: v5eb = LT v5e9(0x1f), v5e1
    0x5ec: v5ec(0x603) = CONST 
    0x5ef: JUMPI v5ec(0x603), v5eb

    Begin block 0x5f0
    prev=[0x5e8], succ=[0x18a56]
    =================================
    0x5f0: v5f0(0x100) = CONST 
    0x5f5: v5f5 = SLOAD v599(0x1)
    0x5f6: v5f6 = DIV v5f5, v5f0(0x100)
    0x5f7: v5f7 = MUL v5f6, v5f0(0x100)
    0x5f9: MSTORE v5cd, v5f7
    0x5fb: v5fb(0x20) = CONST 
    0x5fd: v5fd = ADD v5fb(0x20), v5cd
    0x5ff: v5ff(0x18a56) = CONST 
    0x602: JUMP v5ff(0x18a56)

    Begin block 0x18a56
    prev=[0x5f0], succ=[]
    =================================
    0x18a5d: RETURNPRIVATE v598arg0, v5bd, v598arg0

    Begin block 0x6030x598
    prev=[0x5e8], succ=[0x6110x598]
    =================================
    0x6050x598: v598605 = ADD v5cd, v5e1
    0x6080x598: v598608(0x0) = CONST 
    0x60a0x598: MSTORE v598608(0x0), v599(0x1)
    0x60b0x598: v59860b(0x20) = CONST 
    0x60d0x598: v59860d(0x0) = CONST 
    0x60f0x598: v59860f = SHA3 v59860d(0x0), v59860b(0x20)
    0x3ef20x598: v5983ef2(0x611) = CONST 
    0x3f120x598: JUMP v5983ef2(0x611)

    Begin block 0x6110x598
    prev=[0x6110x598, 0x6030x598], succ=[0x6250x598, 0x6110x598]
    =================================
    0x6110x598_0x0: v611598_0 = PHI v5cd, v59861d
    0x6110x598_0x1: v611598_1 = PHI v598619, v59860f
    0x6130x598: v598613 = SLOAD v611598_1
    0x6150x598: MSTORE v611598_0, v598613
    0x6170x598: v598617(0x1) = CONST 
    0x6190x598: v598619 = ADD v598617(0x1), v611598_1
    0x61b0x598: v59861b(0x20) = CONST 
    0x61d0x598: v59861d = ADD v59861b(0x20), v611598_0
    0x6200x598: v598620 = GT v598605, v59861d
    0x6210x598: v598621(0x611) = CONST 
    0x6240x598: JUMPI v598621(0x611), v598620

    Begin block 0x6250x598
    prev=[0x6110x598], succ=[0x18bcf0x598]
    =================================
    0x6270x598: v598627 = SUB v59861d, v598605
    0x6280x598: v598628(0x1f) = CONST 
    0x62a0x598: v59862a = AND v598628(0x1f), v598627
    0x62c0x598: v59862c = ADD v598605, v59862a
    0x48f20x598: v59848f2(0x18bcf) = CONST 
    0x49120x598: JUMP v59848f2(0x18bcf)

    Begin block 0x18bcf0x598
    prev=[0x6250x598], succ=[]
    =================================
    0x18bd60x598: RETURNPRIVATE v598arg0, v5bd, v598arg0

    Begin block 0x18a2f
    prev=[0x598], succ=[]
    =================================
    0x18a36: RETURNPRIVATE v598arg0, v5bd, v598arg0

}

function 0x636(v636arg0, v636arg1, v636arg2) private {
    Begin block 0x636
    prev=[], succ=[0x646, 0x64a]
    =================================
    0x637: v637(0xa) = CONST 
    0x639: v639 = SLOAD v637(0xa)
    0x63a: v63a(0x0) = CONST 
    0x63d: v63d(0xff) = CONST 
    0x63f: v63f = AND v63d(0xff), v639
    0x640: v640 = ISZERO v63f
    0x641: v641 = ISZERO v640
    0x642: v642(0x64a) = CONST 
    0x645: JUMPI v642(0x64a), v641

    Begin block 0x646
    prev=[0x636], succ=[]
    =================================
    0x646: v646(0x0) = CONST 
    0x649: REVERT v646(0x0), v646(0x0)

    Begin block 0x64a
    prev=[0x636], succ=[0xf26]
    =================================
    0x64b: v64b(0x18a7d) = CONST 
    0x650: v650(0xf26) = CONST 
    0x653: JUMP v650(0xf26)

    Begin block 0xf26
    prev=[0x64a], succ=[0x18a7d]
    =================================
    0xf27: vf27(0x1) = CONST 
    0xf29: vf29(0xa0) = CONST 
    0xf2b: vf2b(0x2) = CONST 
    0xf2d: vf2d(0x10000000000000000000000000000000000000000) = EXP vf2b(0x2), vf29(0xa0)
    0xf2e: vf2e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf2d(0x10000000000000000000000000000000000000000), vf27(0x1)
    0xf2f: vf2f = CALLER 
    0xf31: vf31 = AND vf2e(0xffffffffffffffffffffffffffffffffffffffff), vf2f
    0xf32: vf32(0x0) = CONST 
    0xf36: MSTORE vf32(0x0), vf31
    0xf37: vf37(0x6) = CONST 
    0xf39: vf39(0x20) = CONST 
    0xf3d: MSTORE vf39(0x20), vf37(0x6)
    0xf3e: vf3e(0x40) = CONST 
    0xf42: vf42 = SHA3 vf32(0x0), vf3e(0x40)
    0xf45: vf45 = AND v636arg1, vf2e(0xffffffffffffffffffffffffffffffffffffffff)
    0xf48: MSTORE vf32(0x0), vf45
    0xf4c: MSTORE vf39(0x20), vf42
    0xf4f: vf4f = SHA3 vf32(0x0), vf3e(0x40)
    0xf52: SSTORE vf4f, v636arg0
    0xf57: vf57(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xf7b: vf7b = MLOAD vf3e(0x40)
    0xf7e: MSTORE vf7b, v636arg0
    0xf7f: vf7f(0x20) = CONST 
    0xf81: vf81 = ADD vf7f(0x20), vf7b
    0xf82: vf82(0x40) = CONST 
    0xf84: vf84 = MLOAD vf82(0x40)
    0xf87: vf87 = SUB vf81, vf84
    0xf89: LOG3 vf84, vf87, vf57(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vf31, vf45
    0xf8b: vf8b(0x1) = CONST 
    0xf91: JUMP v64b(0x18a7d)

    Begin block 0x18a7d
    prev=[0xf26], succ=[]
    =================================
    0x18a83: RETURNPRIVATE v636arg2, vf8b(0x1)

}

function 0x661(v661arg0, v661arg1, v661arg2, v661arg3) private {
    Begin block 0x661
    prev=[], succ=[0x671, 0x675]
    =================================
    0x662: v662(0xa) = CONST 
    0x664: v664 = SLOAD v662(0xa)
    0x665: v665(0x0) = CONST 
    0x668: v668(0xff) = CONST 
    0x66a: v66a = AND v668(0xff), v664
    0x66b: v66b = ISZERO v66a
    0x66c: v66c = ISZERO v66b
    0x66d: v66d(0x675) = CONST 
    0x670: JUMPI v66d(0x675), v66c

    Begin block 0x671
    prev=[0x661], succ=[]
    =================================
    0x671: v671(0x0) = CONST 
    0x674: REVERT v671(0x0), v671(0x0)

    Begin block 0x675
    prev=[0x661], succ=[0xf92]
    =================================
    0x676: v676(0x680) = CONST 
    0x67c: v67c(0xf92) = CONST 
    0x67f: JUMP v67c(0xf92)

    Begin block 0xf92
    prev=[0x675], succ=[0xfa5, 0xfa9]
    =================================
    0xf93: vf93(0x0) = CONST 
    0xf95: vf95(0x1) = CONST 
    0xf97: vf97(0xa0) = CONST 
    0xf99: vf99(0x2) = CONST 
    0xf9b: vf9b(0x10000000000000000000000000000000000000000) = EXP vf99(0x2), vf97(0xa0)
    0xf9c: vf9c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf9b(0x10000000000000000000000000000000000000000), vf95(0x1)
    0xf9e: vf9e = AND v661arg1, vf9c(0xffffffffffffffffffffffffffffffffffffffff)
    0xf9f: vf9f = ISZERO vf9e
    0xfa0: vfa0 = ISZERO vf9f
    0xfa1: vfa1(0xfa9) = CONST 
    0xfa4: JUMPI vfa1(0xfa9), vfa0

    Begin block 0xfa5
    prev=[0xf92], succ=[]
    =================================
    0xfa5: vfa5(0x0) = CONST 
    0xfa8: REVERT vfa5(0x0), vfa5(0x0)

    Begin block 0xfa9
    prev=[0xf92], succ=[0xfb2, 0xfb6]
    =================================
    0xfaa: vfaa(0x0) = CONST 
    0xfad: vfad = GT v661arg0, vfaa(0x0)
    0xfae: vfae(0xfb6) = CONST 
    0xfb1: JUMPI vfae(0xfb6), vfad

    Begin block 0xfb2
    prev=[0xfa9], succ=[]
    =================================
    0xfb2: vfb2(0x0) = CONST 
    0xfb5: REVERT vfb2(0x0), vfb2(0x0)

    Begin block 0xfb6
    prev=[0xfa9], succ=[0xfdf]
    =================================
    0xfb7: vfb7(0x1) = CONST 
    0xfb9: vfb9(0xa0) = CONST 
    0xfbb: vfbb(0x2) = CONST 
    0xfbd: vfbd(0x10000000000000000000000000000000000000000) = EXP vfbb(0x2), vfb9(0xa0)
    0xfbe: vfbe(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfbd(0x10000000000000000000000000000000000000000), vfb7(0x1)
    0xfc0: vfc0 = AND v661arg2, vfbe(0xffffffffffffffffffffffffffffffffffffffff)
    0xfc1: vfc1(0x0) = CONST 
    0xfc5: MSTORE vfc1(0x0), vfc0
    0xfc6: vfc6(0x5) = CONST 
    0xfc8: vfc8(0x20) = CONST 
    0xfca: MSTORE vfc8(0x20), vfc6(0x5)
    0xfcb: vfcb(0x40) = CONST 
    0xfce: vfce = SHA3 vfc1(0x0), vfcb(0x40)
    0xfcf: vfcf = SLOAD vfce
    0xfd0: vfd0(0xfdf) = CONST 
    0xfd5: vfd5(0xffffffff) = CONST 
    0xfda: vfda(0x12f1) = CONST 
    0xfdd: vfdd(0x12f1) = AND vfda(0x12f1), vfd5(0xffffffff)
    0xfde: vfde_0 = CALLPRIVATE vfdd(0x12f1), v661arg0, vfcf, vfd0(0xfdf)

    Begin block 0xfdf
    prev=[0xfb6], succ=[0x1014]
    =================================
    0xfe0: vfe0(0x1) = CONST 
    0xfe2: vfe2(0xa0) = CONST 
    0xfe4: vfe4(0x2) = CONST 
    0xfe6: vfe6(0x10000000000000000000000000000000000000000) = EXP vfe4(0x2), vfe2(0xa0)
    0xfe7: vfe7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfe6(0x10000000000000000000000000000000000000000), vfe0(0x1)
    0xfea: vfea = AND v661arg2, vfe7(0xffffffffffffffffffffffffffffffffffffffff)
    0xfeb: vfeb(0x0) = CONST 
    0xfef: MSTORE vfeb(0x0), vfea
    0xff0: vff0(0x5) = CONST 
    0xff2: vff2(0x20) = CONST 
    0xff4: MSTORE vff2(0x20), vff0(0x5)
    0xff5: vff5(0x40) = CONST 
    0xff9: vff9 = SHA3 vfeb(0x0), vff5(0x40)
    0xffd: SSTORE vff9, vfde_0
    0x1000: v1000 = AND v661arg1, vfe7(0xffffffffffffffffffffffffffffffffffffffff)
    0x1002: MSTORE vfeb(0x0), v1000
    0x1003: v1003 = SHA3 vfeb(0x0), vff5(0x40)
    0x1004: v1004 = SLOAD v1003
    0x1005: v1005(0x1014) = CONST 
    0x100a: v100a(0xffffffff) = CONST 
    0x100f: v100f(0x1303) = CONST 
    0x1012: v1012(0x1303) = AND v100f(0x1303), v100a(0xffffffff)
    0x1013: v1013_0 = CALLPRIVATE v1012(0x1303), v661arg0, v1004, v1005(0x1014)

    Begin block 0x1014
    prev=[0xfdf], succ=[0x105c]
    =================================
    0x1015: v1015(0x1) = CONST 
    0x1017: v1017(0xa0) = CONST 
    0x1019: v1019(0x2) = CONST 
    0x101b: v101b(0x10000000000000000000000000000000000000000) = EXP v1019(0x2), v1017(0xa0)
    0x101c: v101c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v101b(0x10000000000000000000000000000000000000000), v1015(0x1)
    0x101f: v101f = AND v661arg1, v101c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1020: v1020(0x0) = CONST 
    0x1024: MSTORE v1020(0x0), v101f
    0x1025: v1025(0x5) = CONST 
    0x1027: v1027(0x20) = CONST 
    0x102b: MSTORE v1027(0x20), v1025(0x5)
    0x102c: v102c(0x40) = CONST 
    0x1030: v1030 = SHA3 v1020(0x0), v102c(0x40)
    0x1034: SSTORE v1030, v1013_0
    0x1037: v1037 = AND v101c(0xffffffffffffffffffffffffffffffffffffffff), v661arg2
    0x1039: MSTORE v1020(0x0), v1037
    0x103a: v103a(0x6) = CONST 
    0x103d: MSTORE v1027(0x20), v103a(0x6)
    0x1040: v1040 = SHA3 v1020(0x0), v102c(0x40)
    0x1041: v1041 = CALLER 
    0x1044: v1044 = AND v101c(0xffffffffffffffffffffffffffffffffffffffff), v1041
    0x1046: MSTORE v1020(0x0), v1044
    0x104a: MSTORE v1027(0x20), v1040
    0x104b: v104b = SHA3 v1020(0x0), v102c(0x40)
    0x104c: v104c = SLOAD v104b
    0x104d: v104d(0x105c) = CONST 
    0x1052: v1052(0xffffffff) = CONST 
    0x1057: v1057(0x12f1) = CONST 
    0x105a: v105a(0x12f1) = AND v1057(0x12f1), v1052(0xffffffff)
    0x105b: v105b_0 = CALLPRIVATE v105a(0x12f1), v661arg0, v104c, v104d(0x105c)

    Begin block 0x105c
    prev=[0x1014], succ=[0x680]
    =================================
    0x105d: v105d(0x1) = CONST 
    0x105f: v105f(0xa0) = CONST 
    0x1061: v1061(0x2) = CONST 
    0x1063: v1063(0x10000000000000000000000000000000000000000) = EXP v1061(0x2), v105f(0xa0)
    0x1064: v1064(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1063(0x10000000000000000000000000000000000000000), v105d(0x1)
    0x1067: v1067 = AND v661arg2, v1064(0xffffffffffffffffffffffffffffffffffffffff)
    0x1068: v1068(0x0) = CONST 
    0x106c: MSTORE v1068(0x0), v1067
    0x106d: v106d(0x6) = CONST 
    0x106f: v106f(0x20) = CONST 
    0x1073: MSTORE v106f(0x20), v106d(0x6)
    0x1074: v1074(0x40) = CONST 
    0x1078: v1078 = SHA3 v1068(0x0), v1074(0x40)
    0x1079: v1079 = CALLER 
    0x107b: v107b = AND v1064(0xffffffffffffffffffffffffffffffffffffffff), v1079
    0x107d: MSTORE v1068(0x0), v107b
    0x1080: MSTORE v106f(0x20), v1078
    0x1084: v1084 = SHA3 v1068(0x0), v1074(0x40)
    0x1088: SSTORE v1084, v105b_0
    0x108b: v108b = AND v661arg1, v1064(0xffffffffffffffffffffffffffffffffffffffff)
    0x108d: v108d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x10b1: v10b1 = MLOAD v1074(0x40)
    0x10b4: MSTORE v10b1, v661arg0
    0x10b5: v10b5(0x20) = CONST 
    0x10b7: v10b7 = ADD v10b5(0x20), v10b1
    0x10b8: v10b8(0x40) = CONST 
    0x10ba: v10ba = MLOAD v10b8(0x40)
    0x10bd: v10bd = SUB v10b7, v10ba
    0x10bf: LOG3 v10ba, v10bd, v108d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1067, v108b
    0x10c1: v10c1(0x1) = CONST 
    0x10c8: JUMP v676(0x680)

    Begin block 0x680
    prev=[0x105c], succ=[]
    =================================
    0x687: RETURNPRIVATE v661arg3, v10c1(0x1)

}

function 0x691(v691arg0, v691arg1) private {
    Begin block 0x691
    prev=[], succ=[0x6ad, 0x6b1]
    =================================
    0x692: v692(0x7) = CONST 
    0x694: v694 = SLOAD v692(0x7)
    0x695: v695(0x0) = CONST 
    0x69a: v69a = CALLER 
    0x69b: v69b(0x1) = CONST 
    0x69d: v69d(0xa0) = CONST 
    0x69f: v69f(0x2) = CONST 
    0x6a1: v6a1(0x10000000000000000000000000000000000000000) = EXP v69f(0x2), v69d(0xa0)
    0x6a2: v6a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6a1(0x10000000000000000000000000000000000000000), v69b(0x1)
    0x6a5: v6a5 = AND v6a2(0xffffffffffffffffffffffffffffffffffffffff), v69a
    0x6a7: v6a7 = AND v694, v6a2(0xffffffffffffffffffffffffffffffffffffffff)
    0x6a8: v6a8 = EQ v6a7, v6a5
    0x6a9: v6a9(0x6b1) = CONST 
    0x6ac: JUMPI v6a9(0x6b1), v6a8

    Begin block 0x6ad
    prev=[0x691], succ=[]
    =================================
    0x6ad: v6ad(0x0) = CONST 
    0x6b0: REVERT v6ad(0x0), v6ad(0x0)

    Begin block 0x6b1
    prev=[0x691], succ=[0x6c5, 0x6c9]
    =================================
    0x6b2: v6b2(0x8) = CONST 
    0x6b4: v6b4 = SLOAD v6b2(0x8)
    0x6b5: v6b5(0xa0) = CONST 
    0x6b7: v6b7(0x2) = CONST 
    0x6b9: v6b9(0x10000000000000000000000000000000000000000) = EXP v6b7(0x2), v6b5(0xa0)
    0x6bb: v6bb = DIV v6b4, v6b9(0x10000000000000000000000000000000000000000)
    0x6bc: v6bc(0xff) = CONST 
    0x6be: v6be = AND v6bc(0xff), v6bb
    0x6bf: v6bf = ISZERO v6be
    0x6c0: v6c0 = ISZERO v6bf
    0x6c1: v6c1(0x6c9) = CONST 
    0x6c4: JUMPI v6c1(0x6c9), v6c0

    Begin block 0x6c5
    prev=[0x6b1], succ=[]
    =================================
    0x6c5: v6c5(0x0) = CONST 
    0x6c8: REVERT v6c5(0x0), v6c5(0x0)

    Begin block 0x6c9
    prev=[0x6b1], succ=[0x6cd]
    =================================
    0x6cb: v6cb(0x0) = CONST 
    0x52f2: v52f2(0x6cd) = CONST 
    0x5312: JUMP v52f2(0x6cd)

    Begin block 0x6cd
    prev=[0x6c9, 0x737], succ=[0x6d7, 0x73f]
    =================================
    0x6cd_0x0: v6cd_0 = PHI v6cb(0x0), v73a
    0x6cf: v6cf = MLOAD v691arg0
    0x6d1: v6d1 = LT v6cd_0, v6cf
    0x6d2: v6d2 = ISZERO v6d1
    0x6d3: v6d3(0x73f) = CONST 
    0x6d6: JUMPI v6d3(0x73f), v6d2

    Begin block 0x6d7
    prev=[0x6cd], succ=[0x6e5, 0x6e6]
    =================================
    0x6d7: v6d7(0x5) = CONST 
    0x6d7_0x0: v6d7_0 = PHI v6cb(0x0), v73a
    0x6d9: v6d9(0x0) = CONST 
    0x6de: v6de = MLOAD v691arg0
    0x6e0: v6e0 = LT v6d7_0, v6de
    0x6e1: v6e1(0x6e6) = CONST 
    0x6e4: JUMPI v6e1(0x6e6), v6e0

    Begin block 0x6e5
    prev=[0x6d7], succ=[]
    =================================
    0x6e5: THROW 

    Begin block 0x6e6
    prev=[0x6d7], succ=[0x714, 0x718]
    =================================
    0x6e6_0x0: v6e6_0 = PHI v6cb(0x0), v73a
    0x6e8: v6e8(0x20) = CONST 
    0x6ea: v6ea = ADD v6e8(0x20), v691arg0
    0x6ec: v6ec(0x20) = CONST 
    0x6ee: v6ee = MUL v6ec(0x20), v6e6_0
    0x6ef: v6ef = ADD v6ee, v6ea
    0x6f0: v6f0 = MLOAD v6ef
    0x6f1: v6f1(0x1) = CONST 
    0x6f3: v6f3(0xa0) = CONST 
    0x6f5: v6f5(0x2) = CONST 
    0x6f7: v6f7(0x10000000000000000000000000000000000000000) = EXP v6f5(0x2), v6f3(0xa0)
    0x6f8: v6f8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6f7(0x10000000000000000000000000000000000000000), v6f1(0x1)
    0x6f9: v6f9 = AND v6f8(0xffffffffffffffffffffffffffffffffffffffff), v6f0
    0x6fb: MSTORE v6d9(0x0), v6f9
    0x6fc: v6fc(0x20) = CONST 
    0x6ff: v6ff = ADD v6d9(0x0), v6fc(0x20)
    0x703: MSTORE v6ff, v6d7(0x5)
    0x704: v704(0x40) = CONST 
    0x706: v706 = ADD v704(0x40), v6d9(0x0)
    0x707: v707(0x0) = CONST 
    0x709: v709 = SHA3 v707(0x0), v706
    0x70a: v70a = SLOAD v709
    0x70e: v70e = ISZERO v70a
    0x70f: v70f = ISZERO v70e
    0x710: v710(0x718) = CONST 
    0x713: JUMPI v710(0x718), v70f

    Begin block 0x714
    prev=[0x6e6], succ=[0x737]
    =================================
    0x714: v714(0x737) = CONST 
    0x717: JUMP v714(0x737)

    Begin block 0x737
    prev=[0x714, 0x119e0x691], succ=[0x6cd]
    =================================
    0x737_0x0: v737_0 = PHI v6cb(0x0), v73a
    0x738: v738(0x1) = CONST 
    0x73a: v73a = ADD v738(0x1), v737_0
    0x73b: v73b(0x6cd) = CONST 
    0x73e: JUMP v73b(0x6cd)

    Begin block 0x718
    prev=[0x6e6], succ=[0x726, 0x727]
    =================================
    0x718_0x0: v718_0 = PHI v6cb(0x0), v73a
    0x719: v719(0x737) = CONST 
    0x71f: v71f = MLOAD v691arg0
    0x721: v721 = LT v718_0, v71f
    0x722: v722(0x727) = CONST 
    0x725: JUMPI v722(0x727), v721

    Begin block 0x726
    prev=[0x718], succ=[]
    =================================
    0x726: THROW 

    Begin block 0x727
    prev=[0x718], succ=[0x10c90x691]
    =================================
    0x727_0x0: v727_0 = PHI v6cb(0x0), v73a
    0x729: v729(0x20) = CONST 
    0x72b: v72b = ADD v729(0x20), v691arg0
    0x72d: v72d(0x20) = CONST 
    0x72f: v72f = MUL v72d(0x20), v727_0
    0x730: v730 = ADD v72f, v72b
    0x731: v731 = MLOAD v730
    0x733: v733(0x10c9) = CONST 
    0x736: JUMP v733(0x10c9)

    Begin block 0x10c90x691
    prev=[0x727], succ=[0x10f20x691]
    =================================
    0x10ca0x691: v69110ca(0x1) = CONST 
    0x10cc0x691: v69110cc(0xa0) = CONST 
    0x10ce0x691: v69110ce(0x2) = CONST 
    0x10d00x691: v69110d0(0x10000000000000000000000000000000000000000) = EXP v69110ce(0x2), v69110cc(0xa0)
    0x10d10x691: v69110d1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v69110d0(0x10000000000000000000000000000000000000000), v69110ca(0x1)
    0x10d30x691: v69110d3 = AND v731, v69110d1(0xffffffffffffffffffffffffffffffffffffffff)
    0x10d40x691: v69110d4(0x0) = CONST 
    0x10d80x691: MSTORE v69110d4(0x0), v69110d3
    0x10d90x691: v69110d9(0x5) = CONST 
    0x10db0x691: v69110db(0x20) = CONST 
    0x10dd0x691: MSTORE v69110db(0x20), v69110d9(0x5)
    0x10de0x691: v69110de(0x40) = CONST 
    0x10e10x691: v69110e1 = SHA3 v69110d4(0x0), v69110de(0x40)
    0x10e20x691: v69110e2 = SLOAD v69110e1
    0x10e30x691: v69110e3(0x10f2) = CONST 
    0x10e80x691: v69110e8(0xffffffff) = CONST 
    0x10ed0x691: v69110ed(0x12f1) = CONST 
    0x10f00x691: v69110f0(0x12f1) = AND v69110ed(0x12f1), v69110e8(0xffffffff)
    0x10f10x691: v69110f1_0 = CALLPRIVATE v69110f0(0x12f1), v70a, v69110e2, v69110e3(0x10f2)

    Begin block 0x10f20x691
    prev=[0x10c90x691], succ=[0x111e0x691]
    =================================
    0x10f30x691: v69110f3(0x1) = CONST 
    0x10f50x691: v69110f5(0xa0) = CONST 
    0x10f70x691: v69110f7(0x2) = CONST 
    0x10f90x691: v69110f9(0x10000000000000000000000000000000000000000) = EXP v69110f7(0x2), v69110f5(0xa0)
    0x10fa0x691: v69110fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v69110f9(0x10000000000000000000000000000000000000000), v69110f3(0x1)
    0x10fc0x691: v69110fc = AND v731, v69110fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x10fd0x691: v69110fd(0x0) = CONST 
    0x11010x691: MSTORE v69110fd(0x0), v69110fc
    0x11020x691: v6911102(0x5) = CONST 
    0x11040x691: v6911104(0x20) = CONST 
    0x11060x691: MSTORE v6911104(0x20), v6911102(0x5)
    0x11070x691: v6911107(0x40) = CONST 
    0x110a0x691: v691110a = SHA3 v69110fd(0x0), v6911107(0x40)
    0x110b0x691: SSTORE v691110a, v69110f1_0
    0x110c0x691: v691110c(0x4) = CONST 
    0x110e0x691: v691110e = SLOAD v691110c(0x4)
    0x110f0x691: v691110f(0x111e) = CONST 
    0x11140x691: v6911114(0xffffffff) = CONST 
    0x11190x691: v6911119(0x12f1) = CONST 
    0x111c0x691: v691111c(0x12f1) = AND v6911119(0x12f1), v6911114(0xffffffff)
    0x111d0x691: v691111d_0 = CALLPRIVATE v691111c(0x12f1), v70a, v691110e, v691110f(0x111e)

    Begin block 0x111e0x691
    prev=[0x10f20x691], succ=[0x11340x691]
    =================================
    0x111f0x691: v691111f(0x4) = CONST 
    0x11210x691: SSTORE v691111f(0x4), v691111d_0
    0x11220x691: v6911122(0x9) = CONST 
    0x11240x691: v6911124 = SLOAD v6911122(0x9)
    0x11250x691: v6911125(0x1134) = CONST 
    0x112a0x691: v691112a(0xffffffff) = CONST 
    0x112f0x691: v691112f(0x1303) = CONST 
    0x11320x691: v6911132(0x1303) = AND v691112f(0x1303), v691112a(0xffffffff)
    0x11330x691: v6911133_0 = CALLPRIVATE v6911132(0x1303), v70a, v6911124, v6911125(0x1134)

    Begin block 0x11340x691
    prev=[0x111e0x691], succ=[0x11890x691, 0x118d0x691]
    =================================
    0x11350x691: v6911135(0x9) = CONST 
    0x11370x691: SSTORE v6911135(0x9), v6911133_0
    0x11380x691: v6911138(0x8) = CONST 
    0x113a0x691: v691113a = SLOAD v6911138(0x8)
    0x113b0x691: v691113b(0x1) = CONST 
    0x113d0x691: v691113d(0xa0) = CONST 
    0x113f0x691: v691113f(0x2) = CONST 
    0x11410x691: v6911141(0x10000000000000000000000000000000000000000) = EXP v691113f(0x2), v691113d(0xa0)
    0x11420x691: v6911142(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6911141(0x10000000000000000000000000000000000000000), v691113b(0x1)
    0x11430x691: v6911143 = AND v6911142(0xffffffffffffffffffffffffffffffffffffffff), v691113a
    0x11440x691: v6911144(0x753e88e5) = CONST 
    0x114b0x691: v691114b(0x40) = CONST 
    0x114d0x691: v691114d = MLOAD v691114b(0x40)
    0x114e0x691: v691114e(0xe0) = CONST 
    0x11500x691: v6911150(0x2) = CONST 
    0x11520x691: v6911152(0x100000000000000000000000000000000000000000000000000000000) = EXP v6911150(0x2), v691114e(0xe0)
    0x11530x691: v6911153(0xffffffff) = CONST 
    0x11590x691: v6911159(0x753e88e5) = AND v6911144(0x753e88e5), v6911153(0xffffffff)
    0x115a0x691: v691115a(0x753e88e500000000000000000000000000000000000000000000000000000000) = MUL v6911159(0x753e88e5), v6911152(0x100000000000000000000000000000000000000000000000000000000)
    0x115c0x691: MSTORE v691114d, v691115a(0x753e88e500000000000000000000000000000000000000000000000000000000)
    0x115d0x691: v691115d(0x1) = CONST 
    0x115f0x691: v691115f(0xa0) = CONST 
    0x11610x691: v6911161(0x2) = CONST 
    0x11630x691: v6911163(0x10000000000000000000000000000000000000000) = EXP v6911161(0x2), v691115f(0xa0)
    0x11640x691: v6911164(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6911163(0x10000000000000000000000000000000000000000), v691115d(0x1)
    0x11670x691: v6911167 = AND v731, v6911164(0xffffffffffffffffffffffffffffffffffffffff)
    0x11680x691: v6911168(0x4) = CONST 
    0x116b0x691: v691116b = ADD v691114d, v6911168(0x4)
    0x116c0x691: MSTORE v691116b, v6911167
    0x116d0x691: v691116d(0x24) = CONST 
    0x11700x691: v6911170 = ADD v691114d, v691116d(0x24)
    0x11710x691: MSTORE v6911170, v70a
    0x11720x691: v6911172(0x44) = CONST 
    0x11740x691: v6911174 = ADD v6911172(0x44), v691114d
    0x11750x691: v6911175(0x0) = CONST 
    0x11770x691: v6911177(0x40) = CONST 
    0x11790x691: v6911179 = MLOAD v6911177(0x40)
    0x117c0x691: v691117c = SUB v6911174, v6911179
    0x117e0x691: v691117e(0x0) = CONST 
    0x11820x691: v6911182 = EXTCODESIZE v6911143
    0x11830x691: v6911183 = ISZERO v6911182
    0x11840x691: v6911184 = ISZERO v6911183
    0x11850x691: v6911185(0x118d) = CONST 
    0x11880x691: JUMPI v6911185(0x118d), v6911184

    Begin block 0x11890x691
    prev=[0x11340x691], succ=[]
    =================================
    0x11890x691: v6911189(0x0) = CONST 
    0x118c0x691: REVERT v6911189(0x0), v6911189(0x0)

    Begin block 0x118d0x691
    prev=[0x11340x691], succ=[0x119e0x691, 0x119a0x691]
    =================================
    0x118e0x691: v691118e(0x2c6) = CONST 
    0x11910x691: v6911191 = GAS 
    0x11920x691: v6911192 = SUB v6911191, v691118e(0x2c6)
    0x11930x691: v6911193 = CALL v6911192, v6911143, v691117e(0x0), v6911179, v691117c, v6911179, v6911175(0x0)
    0x11940x691: v6911194 = ISZERO v6911193
    0x11950x691: v6911195 = ISZERO v6911194
    0x11960x691: v6911196(0x119e) = CONST 
    0x11990x691: JUMPI v6911196(0x119e), v6911195

    Begin block 0x119e0x691
    prev=[0x118d0x691], succ=[0x737]
    =================================
    0x11a10x691: v69111a1(0x8) = CONST 
    0x11a30x691: v69111a3 = SLOAD v69111a1(0x8)
    0x11a40x691: v69111a4(0x1) = CONST 
    0x11a60x691: v69111a6(0xa0) = CONST 
    0x11a80x691: v69111a8(0x2) = CONST 
    0x11aa0x691: v69111aa(0x10000000000000000000000000000000000000000) = EXP v69111a8(0x2), v69111a6(0xa0)
    0x11ab0x691: v69111ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v69111aa(0x10000000000000000000000000000000000000000), v69111a4(0x1)
    0x11ae0x691: v69111ae = AND v69111ab(0xffffffffffffffffffffffffffffffffffffffff), v69111a3
    0x11b20x691: v69111b2 = AND v731, v69111ab(0xffffffffffffffffffffffffffffffffffffffff)
    0x11b30x691: v69111b3(0x7e5c344a8141a805725cb476f76c6953b842222b967edd1f78ddb6e8b3f397ac) = CONST 
    0x11d50x691: v69111d5(0x40) = CONST 
    0x11d70x691: v69111d7 = MLOAD v69111d5(0x40)
    0x11da0x691: MSTORE v69111d7, v70a
    0x11db0x691: v69111db(0x20) = CONST 
    0x11dd0x691: v69111dd = ADD v69111db(0x20), v69111d7
    0x11de0x691: v69111de(0x40) = CONST 
    0x11e00x691: v69111e0 = MLOAD v69111de(0x40)
    0x11e30x691: v69111e3 = SUB v69111dd, v69111e0
    0x11e50x691: LOG3 v69111e0, v69111e3, v69111b3(0x7e5c344a8141a805725cb476f76c6953b842222b967edd1f78ddb6e8b3f397ac), v69111b2, v69111ae
    0x11e80x691: JUMP v719(0x737)

    Begin block 0x119a0x691
    prev=[0x118d0x691], succ=[]
    =================================
    0x119a0x691: v691119a(0x0) = CONST 
    0x119d0x691: REVERT v691119a(0x0), v691119a(0x0)

    Begin block 0x73f
    prev=[0x6cd], succ=[]
    =================================
    0x743: RETURNPRIVATE v691arg1

}

function 0x77b(v77barg0, v77barg1, v77barg2) private {
    Begin block 0x77b
    prev=[], succ=[0x78b, 0x78f]
    =================================
    0x77c: v77c(0xa) = CONST 
    0x77e: v77e = SLOAD v77c(0xa)
    0x77f: v77f(0x0) = CONST 
    0x782: v782(0xff) = CONST 
    0x784: v784 = AND v782(0xff), v77e
    0x785: v785 = ISZERO v784
    0x786: v786 = ISZERO v785
    0x787: v787(0x78f) = CONST 
    0x78a: JUMPI v787(0x78f), v786

    Begin block 0x78b
    prev=[0x77b], succ=[]
    =================================
    0x78b: v78b(0x0) = CONST 
    0x78e: REVERT v78b(0x0), v78b(0x0)

    Begin block 0x78f
    prev=[0x77b], succ=[0x11e9]
    =================================
    0x790: v790(0x18aa3) = CONST 
    0x795: v795(0x11e9) = CONST 
    0x798: JUMP v795(0x11e9)

    Begin block 0x11e9
    prev=[0x78f], succ=[0x11f4, 0x11f8]
    =================================
    0x11ea: v11ea(0x0) = CONST 
    0x11ef: v11ef = GT v77barg0, v11ea(0x0)
    0x11f0: v11f0(0x11f8) = CONST 
    0x11f3: JUMPI v11f0(0x11f8), v11ef

    Begin block 0x11f4
    prev=[0x11e9], succ=[]
    =================================
    0x11f4: v11f4(0x0) = CONST 
    0x11f7: REVERT v11f4(0x0), v11f4(0x0)

    Begin block 0x11f8
    prev=[0x11e9], succ=[0x1228, 0x1254]
    =================================
    0x11fa: v11fa(0x1) = CONST 
    0x11fc: v11fc(0xa0) = CONST 
    0x11fe: v11fe(0x2) = CONST 
    0x1200: v1200(0x10000000000000000000000000000000000000000) = EXP v11fe(0x2), v11fc(0xa0)
    0x1201: v1201(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1200(0x10000000000000000000000000000000000000000), v11fa(0x1)
    0x1202: v1202 = CALLER 
    0x1204: v1204 = AND v1201(0xffffffffffffffffffffffffffffffffffffffff), v1202
    0x1205: v1205(0x0) = CONST 
    0x1209: MSTORE v1205(0x0), v1204
    0x120a: v120a(0x6) = CONST 
    0x120c: v120c(0x20) = CONST 
    0x1210: MSTORE v120c(0x20), v120a(0x6)
    0x1211: v1211(0x40) = CONST 
    0x1215: v1215 = SHA3 v1205(0x0), v1211(0x40)
    0x1218: v1218 = AND v77barg1, v1201(0xffffffffffffffffffffffffffffffffffffffff)
    0x121a: MSTORE v1205(0x0), v1218
    0x121d: MSTORE v120c(0x20), v1215
    0x121e: v121e = SHA3 v1205(0x0), v1211(0x40)
    0x121f: v121f = SLOAD v121e
    0x1222: v1222 = GT v77barg0, v121f
    0x1223: v1223 = ISZERO v1222
    0x1224: v1224(0x1254) = CONST 
    0x1227: JUMPI v1224(0x1254), v1223

    Begin block 0x1228
    prev=[0x11f8], succ=[0x128b]
    =================================
    0x1228: v1228(0x1) = CONST 
    0x122a: v122a(0xa0) = CONST 
    0x122c: v122c(0x2) = CONST 
    0x122e: v122e(0x10000000000000000000000000000000000000000) = EXP v122c(0x2), v122a(0xa0)
    0x122f: v122f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v122e(0x10000000000000000000000000000000000000000), v1228(0x1)
    0x1230: v1230 = CALLER 
    0x1232: v1232 = AND v122f(0xffffffffffffffffffffffffffffffffffffffff), v1230
    0x1233: v1233(0x0) = CONST 
    0x1237: MSTORE v1233(0x0), v1232
    0x1238: v1238(0x6) = CONST 
    0x123a: v123a(0x20) = CONST 
    0x123e: MSTORE v123a(0x20), v1238(0x6)
    0x123f: v123f(0x40) = CONST 
    0x1243: v1243 = SHA3 v1233(0x0), v123f(0x40)
    0x1246: v1246 = AND v77barg1, v122f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1248: MSTORE v1233(0x0), v1246
    0x124b: MSTORE v123a(0x20), v1243
    0x124e: v124e = SHA3 v1233(0x0), v123f(0x40)
    0x124f: SSTORE v124e, v1233(0x0)
    0x1250: v1250(0x128b) = CONST 
    0x1253: JUMP v1250(0x128b)

    Begin block 0x128b
    prev=[0x1228, 0x1264], succ=[0x18aa3]
    =================================
    0x128c: v128c(0x1) = CONST 
    0x128e: v128e(0xa0) = CONST 
    0x1290: v1290(0x2) = CONST 
    0x1292: v1292(0x10000000000000000000000000000000000000000) = EXP v1290(0x2), v128e(0xa0)
    0x1293: v1293(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1292(0x10000000000000000000000000000000000000000), v128c(0x1)
    0x1294: v1294 = CALLER 
    0x1296: v1296 = AND v1293(0xffffffffffffffffffffffffffffffffffffffff), v1294
    0x1297: v1297(0x0) = CONST 
    0x129b: MSTORE v1297(0x0), v1296
    0x129c: v129c(0x6) = CONST 
    0x129e: v129e(0x20) = CONST 
    0x12a2: MSTORE v129e(0x20), v129c(0x6)
    0x12a3: v12a3(0x40) = CONST 
    0x12a7: v12a7 = SHA3 v1297(0x0), v12a3(0x40)
    0x12aa: v12aa = AND v77barg1, v1293(0xffffffffffffffffffffffffffffffffffffffff)
    0x12ad: MSTORE v1297(0x0), v12aa
    0x12b1: MSTORE v129e(0x20), v12a7
    0x12b5: v12b5 = SHA3 v1297(0x0), v12a3(0x40)
    0x12b6: v12b6 = SLOAD v12b5
    0x12b7: v12b7(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x12d9: v12d9 = MLOAD v12a3(0x40)
    0x12dc: MSTORE v12d9, v12b6
    0x12dd: v12dd(0x20) = CONST 
    0x12df: v12df = ADD v12dd(0x20), v12d9
    0x12e0: v12e0(0x40) = CONST 
    0x12e2: v12e2 = MLOAD v12e0(0x40)
    0x12e5: v12e5 = SUB v12df, v12e2
    0x12e7: LOG3 v12e2, v12e5, v12b7(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v1296, v12aa
    0x12e9: v12e9(0x1) = CONST 
    0x12f0: JUMP v790(0x18aa3)

    Begin block 0x18aa3
    prev=[0x128b], succ=[]
    =================================
    0x18aa9: RETURNPRIVATE v77barg2, v12e9(0x1)

    Begin block 0x1254
    prev=[0x11f8], succ=[0x1264]
    =================================
    0x1255: v1255(0x1264) = CONST 
    0x125a: v125a(0xffffffff) = CONST 
    0x125f: v125f(0x12f1) = CONST 
    0x1262: v1262(0x12f1) = AND v125f(0x12f1), v125a(0xffffffff)
    0x1263: v1263_0 = CALLPRIVATE v1262(0x12f1), v77barg0, v121f, v1255(0x1264)

    Begin block 0x1264
    prev=[0x1254], succ=[0x128b]
    =================================
    0x1265: v1265(0x1) = CONST 
    0x1267: v1267(0xa0) = CONST 
    0x1269: v1269(0x2) = CONST 
    0x126b: v126b(0x10000000000000000000000000000000000000000) = EXP v1269(0x2), v1267(0xa0)
    0x126c: v126c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v126b(0x10000000000000000000000000000000000000000), v1265(0x1)
    0x126d: v126d = CALLER 
    0x126f: v126f = AND v126c(0xffffffffffffffffffffffffffffffffffffffff), v126d
    0x1270: v1270(0x0) = CONST 
    0x1274: MSTORE v1270(0x0), v126f
    0x1275: v1275(0x6) = CONST 
    0x1277: v1277(0x20) = CONST 
    0x127b: MSTORE v1277(0x20), v1275(0x6)
    0x127c: v127c(0x40) = CONST 
    0x1280: v1280 = SHA3 v1270(0x0), v127c(0x40)
    0x1283: v1283 = AND v77barg1, v126c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1285: MSTORE v1270(0x0), v1283
    0x1288: MSTORE v1277(0x20), v1280
    0x1289: v1289 = SHA3 v1270(0x0), v127c(0x40)
    0x128a: SSTORE v1289, v1263_0
    0x84f2: v84f2(0x128b) = CONST 
    0x8512: JUMP v84f2(0x128b)

}

function 0xaaa(vaaaarg0) private {
    Begin block 0xaaa
    prev=[], succ=[0xafa, 0x18ac9]
    =================================
    0xaab: vaab(0x2) = CONST 
    0xaae: vaae = SLOAD vaab(0x2)
    0xaaf: vaaf(0x1) = CONST 
    0xab2: vab2(0x1) = CONST 
    0xab4: vab4 = AND vab2(0x1), vaae
    0xab5: vab5 = ISZERO vab4
    0xab6: vab6(0x100) = CONST 
    0xab9: vab9 = MUL vab6(0x100), vab5
    0xaba: vaba = SUB vab9, vaaf(0x1)
    0xabb: vabb = AND vaba, vaae
    0xabc: vabc(0x2) = CONST 
    0xabf: vabf = DIV vabb, vabc(0x2)
    0xac1: vac1(0x1f) = CONST 
    0xac3: vac3 = ADD vac1(0x1f), vabf
    0xac4: vac4(0x20) = CONST 
    0xac8: vac8 = DIV vac3, vac4(0x20)
    0xac9: vac9 = MUL vac8, vac4(0x20)
    0xaca: vaca(0x20) = CONST 
    0xacc: vacc = ADD vaca(0x20), vac9
    0xacd: vacd(0x40) = CONST 
    0xacf: vacf = MLOAD vacd(0x40)
    0xad2: vad2 = ADD vacf, vacc
    0xad3: vad3(0x40) = CONST 
    0xad5: MSTORE vad3(0x40), vad2
    0xadc: MSTORE vacf, vabf
    0xadd: vadd(0x20) = CONST 
    0xadf: vadf = ADD vadd(0x20), vacf
    0xae2: vae2 = SLOAD vaab(0x2)
    0xae3: vae3(0x1) = CONST 
    0xae6: vae6(0x1) = CONST 
    0xae8: vae8 = AND vae6(0x1), vae2
    0xae9: vae9 = ISZERO vae8
    0xaea: vaea(0x100) = CONST 
    0xaed: vaed = MUL vaea(0x100), vae9
    0xaee: vaee = SUB vaed, vae3(0x1)
    0xaef: vaef = AND vaee, vae2
    0xaf0: vaf0(0x2) = CONST 
    0xaf3: vaf3 = DIV vaef, vaf0(0x2)
    0xaf5: vaf5 = ISZERO vaf3
    0xaf6: vaf6(0x18ac9) = CONST 
    0xaf9: JUMPI vaf6(0x18ac9), vaf5

    Begin block 0xafa
    prev=[0xaaa], succ=[0xb02, 0x6030xaaa]
    =================================
    0xafb: vafb(0x1f) = CONST 
    0xafd: vafd = LT vafb(0x1f), vaf3
    0xafe: vafe(0x603) = CONST 
    0xb01: JUMPI vafe(0x603), vafd

    Begin block 0xb02
    prev=[0xafa], succ=[0x18af0]
    =================================
    0xb02: vb02(0x100) = CONST 
    0xb07: vb07 = SLOAD vaab(0x2)
    0xb08: vb08 = DIV vb07, vb02(0x100)
    0xb09: vb09 = MUL vb08, vb02(0x100)
    0xb0b: MSTORE vadf, vb09
    0xb0d: vb0d(0x20) = CONST 
    0xb0f: vb0f = ADD vb0d(0x20), vadf
    0xb11: vb11(0x18af0) = CONST 
    0xb14: JUMP vb11(0x18af0)

    Begin block 0x18af0
    prev=[0xb02], succ=[]
    =================================
    0x18af7: RETURNPRIVATE vaaaarg0, vacf, vaaaarg0

    Begin block 0x6030xaaa
    prev=[0xafa], succ=[0x6110xaaa]
    =================================
    0x6050xaaa: vaaa605 = ADD vadf, vaf3
    0x6080xaaa: vaaa608(0x0) = CONST 
    0x60a0xaaa: MSTORE vaaa608(0x0), vaab(0x2)
    0x60b0xaaa: vaaa60b(0x20) = CONST 
    0x60d0xaaa: vaaa60d(0x0) = CONST 
    0x60f0xaaa: vaaa60f = SHA3 vaaa60d(0x0), vaaa60b(0x20)
    0x3ef20xaaa: vaaa3ef2(0x611) = CONST 
    0x3f120xaaa: JUMP vaaa3ef2(0x611)

    Begin block 0x6110xaaa
    prev=[0x6110xaaa, 0x6030xaaa], succ=[0x6250xaaa, 0x6110xaaa]
    =================================
    0x6110xaaa_0x0: v611aaa_0 = PHI vadf, vaaa61d
    0x6110xaaa_0x1: v611aaa_1 = PHI vaaa619, vaaa60f
    0x6130xaaa: vaaa613 = SLOAD v611aaa_1
    0x6150xaaa: MSTORE v611aaa_0, vaaa613
    0x6170xaaa: vaaa617(0x1) = CONST 
    0x6190xaaa: vaaa619 = ADD vaaa617(0x1), v611aaa_1
    0x61b0xaaa: vaaa61b(0x20) = CONST 
    0x61d0xaaa: vaaa61d = ADD vaaa61b(0x20), v611aaa_0
    0x6200xaaa: vaaa620 = GT vaaa605, vaaa61d
    0x6210xaaa: vaaa621(0x611) = CONST 
    0x6240xaaa: JUMPI vaaa621(0x611), vaaa620

    Begin block 0x6250xaaa
    prev=[0x6110xaaa], succ=[0x18bcf0xaaa]
    =================================
    0x6270xaaa: vaaa627 = SUB vaaa61d, vaaa605
    0x6280xaaa: vaaa628(0x1f) = CONST 
    0x62a0xaaa: vaaa62a = AND vaaa628(0x1f), vaaa627
    0x62c0xaaa: vaaa62c = ADD vaaa605, vaaa62a
    0x48f20xaaa: vaaa48f2(0x18bcf) = CONST 
    0x49120xaaa: JUMP vaaa48f2(0x18bcf)

    Begin block 0x18bcf0xaaa
    prev=[0x6250xaaa], succ=[]
    =================================
    0x18bd60xaaa: RETURNPRIVATE vaaaarg0, vacf, vaaaarg0

    Begin block 0x18ac9
    prev=[0xaaa], succ=[]
    =================================
    0x18ad0: RETURNPRIVATE vaaaarg0, vacf, vaaaarg0

}

function 0xc0e(vc0earg0, vc0earg1, vc0earg2) private {
    Begin block 0xc0e
    prev=[], succ=[0xc1e, 0xc22]
    =================================
    0xc0f: vc0f(0xa) = CONST 
    0xc11: vc11 = SLOAD vc0f(0xa)
    0xc12: vc12(0x0) = CONST 
    0xc15: vc15(0xff) = CONST 
    0xc17: vc17 = AND vc15(0xff), vc11
    0xc18: vc18 = ISZERO vc17
    0xc19: vc19 = ISZERO vc18
    0xc1a: vc1a(0xc22) = CONST 
    0xc1d: JUMPI vc1a(0xc22), vc19

    Begin block 0xc1e
    prev=[0xc0e], succ=[]
    =================================
    0xc1e: vc1e(0x0) = CONST 
    0xc21: REVERT vc1e(0x0), vc1e(0x0)

    Begin block 0xc22
    prev=[0xc0e], succ=[0x1312]
    =================================
    0xc23: vc23(0x18b17) = CONST 
    0xc28: vc28(0x1312) = CONST 
    0xc2b: JUMP vc28(0x1312)

    Begin block 0x1312
    prev=[0xc22], succ=[0x1325, 0x1329]
    =================================
    0x1313: v1313(0x0) = CONST 
    0x1315: v1315(0x1) = CONST 
    0x1317: v1317(0xa0) = CONST 
    0x1319: v1319(0x2) = CONST 
    0x131b: v131b(0x10000000000000000000000000000000000000000) = EXP v1319(0x2), v1317(0xa0)
    0x131c: v131c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v131b(0x10000000000000000000000000000000000000000), v1315(0x1)
    0x131e: v131e = AND vc0earg1, v131c(0xffffffffffffffffffffffffffffffffffffffff)
    0x131f: v131f = ISZERO v131e
    0x1320: v1320 = ISZERO v131f
    0x1321: v1321(0x1329) = CONST 
    0x1324: JUMPI v1321(0x1329), v1320

    Begin block 0x1325
    prev=[0x1312], succ=[]
    =================================
    0x1325: v1325(0x0) = CONST 
    0x1328: REVERT v1325(0x0), v1325(0x0)

    Begin block 0x1329
    prev=[0x1312], succ=[0x1332, 0x1336]
    =================================
    0x132a: v132a(0x0) = CONST 
    0x132d: v132d = GT vc0earg0, v132a(0x0)
    0x132e: v132e(0x1336) = CONST 
    0x1331: JUMPI v132e(0x1336), v132d

    Begin block 0x1332
    prev=[0x1329], succ=[]
    =================================
    0x1332: v1332(0x0) = CONST 
    0x1335: REVERT v1332(0x0), v1332(0x0)

    Begin block 0x1336
    prev=[0x1329], succ=[0x135f]
    =================================
    0x1337: v1337(0x1) = CONST 
    0x1339: v1339(0xa0) = CONST 
    0x133b: v133b(0x2) = CONST 
    0x133d: v133d(0x10000000000000000000000000000000000000000) = EXP v133b(0x2), v1339(0xa0)
    0x133e: v133e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v133d(0x10000000000000000000000000000000000000000), v1337(0x1)
    0x133f: v133f = CALLER 
    0x1340: v1340 = AND v133f, v133e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1341: v1341(0x0) = CONST 
    0x1345: MSTORE v1341(0x0), v1340
    0x1346: v1346(0x5) = CONST 
    0x1348: v1348(0x20) = CONST 
    0x134a: MSTORE v1348(0x20), v1346(0x5)
    0x134b: v134b(0x40) = CONST 
    0x134e: v134e = SHA3 v1341(0x0), v134b(0x40)
    0x134f: v134f = SLOAD v134e
    0x1350: v1350(0x135f) = CONST 
    0x1355: v1355(0xffffffff) = CONST 
    0x135a: v135a(0x12f1) = CONST 
    0x135d: v135d(0x12f1) = AND v135a(0x12f1), v1355(0xffffffff)
    0x135e: v135e_0 = CALLPRIVATE v135d(0x12f1), vc0earg0, v134f, v1350(0x135f)

    Begin block 0x135f
    prev=[0x1336], succ=[0x1394]
    =================================
    0x1360: v1360(0x1) = CONST 
    0x1362: v1362(0xa0) = CONST 
    0x1364: v1364(0x2) = CONST 
    0x1366: v1366(0x10000000000000000000000000000000000000000) = EXP v1364(0x2), v1362(0xa0)
    0x1367: v1367(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1366(0x10000000000000000000000000000000000000000), v1360(0x1)
    0x1368: v1368 = CALLER 
    0x136a: v136a = AND v1367(0xffffffffffffffffffffffffffffffffffffffff), v1368
    0x136b: v136b(0x0) = CONST 
    0x136f: MSTORE v136b(0x0), v136a
    0x1370: v1370(0x5) = CONST 
    0x1372: v1372(0x20) = CONST 
    0x1374: MSTORE v1372(0x20), v1370(0x5)
    0x1375: v1375(0x40) = CONST 
    0x1379: v1379 = SHA3 v136b(0x0), v1375(0x40)
    0x137d: SSTORE v1379, v135e_0
    0x1380: v1380 = AND vc0earg1, v1367(0xffffffffffffffffffffffffffffffffffffffff)
    0x1382: MSTORE v136b(0x0), v1380
    0x1383: v1383 = SHA3 v136b(0x0), v1375(0x40)
    0x1384: v1384 = SLOAD v1383
    0x1385: v1385(0x1394) = CONST 
    0x138a: v138a(0xffffffff) = CONST 
    0x138f: v138f(0x1303) = CONST 
    0x1392: v1392(0x1303) = AND v138f(0x1303), v138a(0xffffffff)
    0x1393: v1393_0 = CALLPRIVATE v1392(0x1303), vc0earg0, v1384, v1385(0x1394)

    Begin block 0x1394
    prev=[0x135f], succ=[0x18b17]
    =================================
    0x1395: v1395(0x1) = CONST 
    0x1397: v1397(0xa0) = CONST 
    0x1399: v1399(0x2) = CONST 
    0x139b: v139b(0x10000000000000000000000000000000000000000) = EXP v1399(0x2), v1397(0xa0)
    0x139c: v139c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v139b(0x10000000000000000000000000000000000000000), v1395(0x1)
    0x139f: v139f = AND vc0earg1, v139c(0xffffffffffffffffffffffffffffffffffffffff)
    0x13a0: v13a0(0x0) = CONST 
    0x13a4: MSTORE v13a0(0x0), v139f
    0x13a5: v13a5(0x5) = CONST 
    0x13a7: v13a7(0x20) = CONST 
    0x13a9: MSTORE v13a7(0x20), v13a5(0x5)
    0x13aa: v13aa(0x40) = CONST 
    0x13af: v13af = SHA3 v13a0(0x0), v13aa(0x40)
    0x13b3: SSTORE v13af, v1393_0
    0x13b5: v13b5 = CALLER 
    0x13b8: v13b8 = AND v139c(0xffffffffffffffffffffffffffffffffffffffff), v13b5
    0x13ba: v13ba(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x13de: v13de = MLOAD v13aa(0x40)
    0x13e1: MSTORE v13de, vc0earg0
    0x13e2: v13e2(0x20) = CONST 
    0x13e4: v13e4 = ADD v13e2(0x20), v13de
    0x13e5: v13e5(0x40) = CONST 
    0x13e7: v13e7 = MLOAD v13e5(0x40)
    0x13ea: v13ea = SUB v13e4, v13e7
    0x13ec: LOG3 v13e7, v13ea, v13ba(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v13b8, v139f
    0x13ee: v13ee(0x1) = CONST 
    0x13f4: JUMP vc23(0x18b17)

    Begin block 0x18b17
    prev=[0x1394], succ=[]
    =================================
    0x18b1d: RETURNPRIVATE vc0earg2, v13ee(0x1)

}

function 0xcef(vcefarg0) private {
    Begin block 0xcef
    prev=[], succ=[0xd06, 0xd0a]
    =================================
    0xcf0: vcf0(0x8) = CONST 
    0xcf2: vcf2 = SLOAD vcf0(0x8)
    0xcf3: vcf3(0x0) = CONST 
    0xcf6: vcf6(0xa0) = CONST 
    0xcf8: vcf8(0x2) = CONST 
    0xcfa: vcfa(0x10000000000000000000000000000000000000000) = EXP vcf8(0x2), vcf6(0xa0)
    0xcfc: vcfc = DIV vcf2, vcfa(0x10000000000000000000000000000000000000000)
    0xcfd: vcfd(0xff) = CONST 
    0xcff: vcff = AND vcfd(0xff), vcfc
    0xd00: vd00 = ISZERO vcff
    0xd01: vd01 = ISZERO vd00
    0xd02: vd02(0xd0a) = CONST 
    0xd05: JUMPI vd02(0xd0a), vd01

    Begin block 0xd06
    prev=[0xcef], succ=[]
    =================================
    0xd06: vd06(0x0) = CONST 
    0xd09: REVERT vd06(0x0), vd06(0x0)

    Begin block 0xd0a
    prev=[0xcef], succ=[0xd2c, 0xd30]
    =================================
    0xd0c: vd0c(0x1) = CONST 
    0xd0e: vd0e(0xa0) = CONST 
    0xd10: vd10(0x2) = CONST 
    0xd12: vd12(0x10000000000000000000000000000000000000000) = EXP vd10(0x2), vd0e(0xa0)
    0xd13: vd13(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd12(0x10000000000000000000000000000000000000000), vd0c(0x1)
    0xd14: vd14 = CALLER 
    0xd15: vd15 = AND vd14, vd13(0xffffffffffffffffffffffffffffffffffffffff)
    0xd16: vd16(0x0) = CONST 
    0xd1a: MSTORE vd16(0x0), vd15
    0xd1b: vd1b(0x5) = CONST 
    0xd1d: vd1d(0x20) = CONST 
    0xd1f: MSTORE vd1d(0x20), vd1b(0x5)
    0xd20: vd20(0x40) = CONST 
    0xd23: vd23 = SHA3 vd16(0x0), vd20(0x40)
    0xd24: vd24 = SLOAD vd23
    0xd27: vd27 = GT vd24, vd16(0x0)
    0xd28: vd28(0xd30) = CONST 
    0xd2b: JUMPI vd28(0xd30), vd27

    Begin block 0xd2c
    prev=[0xd0a], succ=[]
    =================================
    0xd2c: vd2c(0x0) = CONST 
    0xd2f: REVERT vd2c(0x0), vd2c(0x0)

    Begin block 0xd30
    prev=[0xd0a], succ=[0x10c90xcef]
    =================================
    0xd31: vd31(0xd3a) = CONST 
    0xd34: vd34 = CALLER 
    0xd36: vd36(0x10c9) = CONST 
    0xd39: JUMP vd36(0x10c9)

    Begin block 0x10c90xcef
    prev=[0xd30], succ=[0x10f20xcef]
    =================================
    0x10ca0xcef: vcef10ca(0x1) = CONST 
    0x10cc0xcef: vcef10cc(0xa0) = CONST 
    0x10ce0xcef: vcef10ce(0x2) = CONST 
    0x10d00xcef: vcef10d0(0x10000000000000000000000000000000000000000) = EXP vcef10ce(0x2), vcef10cc(0xa0)
    0x10d10xcef: vcef10d1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcef10d0(0x10000000000000000000000000000000000000000), vcef10ca(0x1)
    0x10d30xcef: vcef10d3 = AND vd34, vcef10d1(0xffffffffffffffffffffffffffffffffffffffff)
    0x10d40xcef: vcef10d4(0x0) = CONST 
    0x10d80xcef: MSTORE vcef10d4(0x0), vcef10d3
    0x10d90xcef: vcef10d9(0x5) = CONST 
    0x10db0xcef: vcef10db(0x20) = CONST 
    0x10dd0xcef: MSTORE vcef10db(0x20), vcef10d9(0x5)
    0x10de0xcef: vcef10de(0x40) = CONST 
    0x10e10xcef: vcef10e1 = SHA3 vcef10d4(0x0), vcef10de(0x40)
    0x10e20xcef: vcef10e2 = SLOAD vcef10e1
    0x10e30xcef: vcef10e3(0x10f2) = CONST 
    0x10e80xcef: vcef10e8(0xffffffff) = CONST 
    0x10ed0xcef: vcef10ed(0x12f1) = CONST 
    0x10f00xcef: vcef10f0(0x12f1) = AND vcef10ed(0x12f1), vcef10e8(0xffffffff)
    0x10f10xcef: vcef10f1_0 = CALLPRIVATE vcef10f0(0x12f1), vd24, vcef10e2, vcef10e3(0x10f2)

    Begin block 0x10f20xcef
    prev=[0x10c90xcef], succ=[0x111e0xcef]
    =================================
    0x10f30xcef: vcef10f3(0x1) = CONST 
    0x10f50xcef: vcef10f5(0xa0) = CONST 
    0x10f70xcef: vcef10f7(0x2) = CONST 
    0x10f90xcef: vcef10f9(0x10000000000000000000000000000000000000000) = EXP vcef10f7(0x2), vcef10f5(0xa0)
    0x10fa0xcef: vcef10fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcef10f9(0x10000000000000000000000000000000000000000), vcef10f3(0x1)
    0x10fc0xcef: vcef10fc = AND vd34, vcef10fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x10fd0xcef: vcef10fd(0x0) = CONST 
    0x11010xcef: MSTORE vcef10fd(0x0), vcef10fc
    0x11020xcef: vcef1102(0x5) = CONST 
    0x11040xcef: vcef1104(0x20) = CONST 
    0x11060xcef: MSTORE vcef1104(0x20), vcef1102(0x5)
    0x11070xcef: vcef1107(0x40) = CONST 
    0x110a0xcef: vcef110a = SHA3 vcef10fd(0x0), vcef1107(0x40)
    0x110b0xcef: SSTORE vcef110a, vcef10f1_0
    0x110c0xcef: vcef110c(0x4) = CONST 
    0x110e0xcef: vcef110e = SLOAD vcef110c(0x4)
    0x110f0xcef: vcef110f(0x111e) = CONST 
    0x11140xcef: vcef1114(0xffffffff) = CONST 
    0x11190xcef: vcef1119(0x12f1) = CONST 
    0x111c0xcef: vcef111c(0x12f1) = AND vcef1119(0x12f1), vcef1114(0xffffffff)
    0x111d0xcef: vcef111d_0 = CALLPRIVATE vcef111c(0x12f1), vd24, vcef110e, vcef110f(0x111e)

    Begin block 0x111e0xcef
    prev=[0x10f20xcef], succ=[0x11340xcef]
    =================================
    0x111f0xcef: vcef111f(0x4) = CONST 
    0x11210xcef: SSTORE vcef111f(0x4), vcef111d_0
    0x11220xcef: vcef1122(0x9) = CONST 
    0x11240xcef: vcef1124 = SLOAD vcef1122(0x9)
    0x11250xcef: vcef1125(0x1134) = CONST 
    0x112a0xcef: vcef112a(0xffffffff) = CONST 
    0x112f0xcef: vcef112f(0x1303) = CONST 
    0x11320xcef: vcef1132(0x1303) = AND vcef112f(0x1303), vcef112a(0xffffffff)
    0x11330xcef: vcef1133_0 = CALLPRIVATE vcef1132(0x1303), vd24, vcef1124, vcef1125(0x1134)

    Begin block 0x11340xcef
    prev=[0x111e0xcef], succ=[0x11890xcef, 0x118d0xcef]
    =================================
    0x11350xcef: vcef1135(0x9) = CONST 
    0x11370xcef: SSTORE vcef1135(0x9), vcef1133_0
    0x11380xcef: vcef1138(0x8) = CONST 
    0x113a0xcef: vcef113a = SLOAD vcef1138(0x8)
    0x113b0xcef: vcef113b(0x1) = CONST 
    0x113d0xcef: vcef113d(0xa0) = CONST 
    0x113f0xcef: vcef113f(0x2) = CONST 
    0x11410xcef: vcef1141(0x10000000000000000000000000000000000000000) = EXP vcef113f(0x2), vcef113d(0xa0)
    0x11420xcef: vcef1142(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcef1141(0x10000000000000000000000000000000000000000), vcef113b(0x1)
    0x11430xcef: vcef1143 = AND vcef1142(0xffffffffffffffffffffffffffffffffffffffff), vcef113a
    0x11440xcef: vcef1144(0x753e88e5) = CONST 
    0x114b0xcef: vcef114b(0x40) = CONST 
    0x114d0xcef: vcef114d = MLOAD vcef114b(0x40)
    0x114e0xcef: vcef114e(0xe0) = CONST 
    0x11500xcef: vcef1150(0x2) = CONST 
    0x11520xcef: vcef1152(0x100000000000000000000000000000000000000000000000000000000) = EXP vcef1150(0x2), vcef114e(0xe0)
    0x11530xcef: vcef1153(0xffffffff) = CONST 
    0x11590xcef: vcef1159(0x753e88e5) = AND vcef1144(0x753e88e5), vcef1153(0xffffffff)
    0x115a0xcef: vcef115a(0x753e88e500000000000000000000000000000000000000000000000000000000) = MUL vcef1159(0x753e88e5), vcef1152(0x100000000000000000000000000000000000000000000000000000000)
    0x115c0xcef: MSTORE vcef114d, vcef115a(0x753e88e500000000000000000000000000000000000000000000000000000000)
    0x115d0xcef: vcef115d(0x1) = CONST 
    0x115f0xcef: vcef115f(0xa0) = CONST 
    0x11610xcef: vcef1161(0x2) = CONST 
    0x11630xcef: vcef1163(0x10000000000000000000000000000000000000000) = EXP vcef1161(0x2), vcef115f(0xa0)
    0x11640xcef: vcef1164(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcef1163(0x10000000000000000000000000000000000000000), vcef115d(0x1)
    0x11670xcef: vcef1167 = AND vd34, vcef1164(0xffffffffffffffffffffffffffffffffffffffff)
    0x11680xcef: vcef1168(0x4) = CONST 
    0x116b0xcef: vcef116b = ADD vcef114d, vcef1168(0x4)
    0x116c0xcef: MSTORE vcef116b, vcef1167
    0x116d0xcef: vcef116d(0x24) = CONST 
    0x11700xcef: vcef1170 = ADD vcef114d, vcef116d(0x24)
    0x11710xcef: MSTORE vcef1170, vd24
    0x11720xcef: vcef1172(0x44) = CONST 
    0x11740xcef: vcef1174 = ADD vcef1172(0x44), vcef114d
    0x11750xcef: vcef1175(0x0) = CONST 
    0x11770xcef: vcef1177(0x40) = CONST 
    0x11790xcef: vcef1179 = MLOAD vcef1177(0x40)
    0x117c0xcef: vcef117c = SUB vcef1174, vcef1179
    0x117e0xcef: vcef117e(0x0) = CONST 
    0x11820xcef: vcef1182 = EXTCODESIZE vcef1143
    0x11830xcef: vcef1183 = ISZERO vcef1182
    0x11840xcef: vcef1184 = ISZERO vcef1183
    0x11850xcef: vcef1185(0x118d) = CONST 
    0x11880xcef: JUMPI vcef1185(0x118d), vcef1184

    Begin block 0x11890xcef
    prev=[0x11340xcef], succ=[]
    =================================
    0x11890xcef: vcef1189(0x0) = CONST 
    0x118c0xcef: REVERT vcef1189(0x0), vcef1189(0x0)

    Begin block 0x118d0xcef
    prev=[0x11340xcef], succ=[0x119e0xcef, 0x119a0xcef]
    =================================
    0x118e0xcef: vcef118e(0x2c6) = CONST 
    0x11910xcef: vcef1191 = GAS 
    0x11920xcef: vcef1192 = SUB vcef1191, vcef118e(0x2c6)
    0x11930xcef: vcef1193 = CALL vcef1192, vcef1143, vcef117e(0x0), vcef1179, vcef117c, vcef1179, vcef1175(0x0)
    0x11940xcef: vcef1194 = ISZERO vcef1193
    0x11950xcef: vcef1195 = ISZERO vcef1194
    0x11960xcef: vcef1196(0x119e) = CONST 
    0x11990xcef: JUMPI vcef1196(0x119e), vcef1195

    Begin block 0x119e0xcef
    prev=[0x118d0xcef], succ=[0xd3a]
    =================================
    0x11a10xcef: vcef11a1(0x8) = CONST 
    0x11a30xcef: vcef11a3 = SLOAD vcef11a1(0x8)
    0x11a40xcef: vcef11a4(0x1) = CONST 
    0x11a60xcef: vcef11a6(0xa0) = CONST 
    0x11a80xcef: vcef11a8(0x2) = CONST 
    0x11aa0xcef: vcef11aa(0x10000000000000000000000000000000000000000) = EXP vcef11a8(0x2), vcef11a6(0xa0)
    0x11ab0xcef: vcef11ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcef11aa(0x10000000000000000000000000000000000000000), vcef11a4(0x1)
    0x11ae0xcef: vcef11ae = AND vcef11ab(0xffffffffffffffffffffffffffffffffffffffff), vcef11a3
    0x11b20xcef: vcef11b2 = AND vd34, vcef11ab(0xffffffffffffffffffffffffffffffffffffffff)
    0x11b30xcef: vcef11b3(0x7e5c344a8141a805725cb476f76c6953b842222b967edd1f78ddb6e8b3f397ac) = CONST 
    0x11d50xcef: vcef11d5(0x40) = CONST 
    0x11d70xcef: vcef11d7 = MLOAD vcef11d5(0x40)
    0x11da0xcef: MSTORE vcef11d7, vd24
    0x11db0xcef: vcef11db(0x20) = CONST 
    0x11dd0xcef: vcef11dd = ADD vcef11db(0x20), vcef11d7
    0x11de0xcef: vcef11de(0x40) = CONST 
    0x11e00xcef: vcef11e0 = MLOAD vcef11de(0x40)
    0x11e30xcef: vcef11e3 = SUB vcef11dd, vcef11e0
    0x11e50xcef: LOG3 vcef11e0, vcef11e3, vcef11b3(0x7e5c344a8141a805725cb476f76c6953b842222b967edd1f78ddb6e8b3f397ac), vcef11b2, vcef11ae
    0x11e80xcef: JUMP vd31(0xd3a)

    Begin block 0xd3a
    prev=[0x119e0xcef], succ=[]
    =================================
    0xd3c: RETURNPRIVATE vcefarg0

    Begin block 0x119a0xcef
    prev=[0x118d0xcef], succ=[]
    =================================
    0x119a0xcef: vcef119a(0x0) = CONST 
    0x119d0xcef: REVERT vcef119a(0x0), vcef119a(0x0)

}

function 0xd3d(vd3darg0, vd3darg1, vd3darg2) private {
    Begin block 0xd3d
    prev=[], succ=[0xd4d, 0xd51]
    =================================
    0xd3e: vd3e(0xa) = CONST 
    0xd40: vd40 = SLOAD vd3e(0xa)
    0xd41: vd41(0x0) = CONST 
    0xd44: vd44(0xff) = CONST 
    0xd46: vd46 = AND vd44(0xff), vd40
    0xd47: vd47 = ISZERO vd46
    0xd48: vd48 = ISZERO vd47
    0xd49: vd49(0xd51) = CONST 
    0xd4c: JUMPI vd49(0xd51), vd48

    Begin block 0xd4d
    prev=[0xd3d], succ=[]
    =================================
    0xd4d: vd4d(0x0) = CONST 
    0xd50: REVERT vd4d(0x0), vd4d(0x0)

    Begin block 0xd51
    prev=[0xd3d], succ=[0x13f5]
    =================================
    0xd52: vd52(0x18b3d) = CONST 
    0xd57: vd57(0x13f5) = CONST 
    0xd5a: JUMP vd57(0x13f5)

    Begin block 0x13f5
    prev=[0xd51], succ=[0x13ff, 0x1403]
    =================================
    0x13f6: v13f6(0x0) = CONST 
    0x13fa: v13fa = GT vd3darg0, v13f6(0x0)
    0x13fb: v13fb(0x1403) = CONST 
    0x13fe: JUMPI v13fb(0x1403), v13fa

    Begin block 0x13ff
    prev=[0x13f5], succ=[]
    =================================
    0x13ff: v13ff(0x0) = CONST 
    0x1402: REVERT v13ff(0x0), v13ff(0x0)

    Begin block 0x1403
    prev=[0x13f5], succ=[0x1439]
    =================================
    0x1404: v1404(0x1) = CONST 
    0x1406: v1406(0xa0) = CONST 
    0x1408: v1408(0x2) = CONST 
    0x140a: v140a(0x10000000000000000000000000000000000000000) = EXP v1408(0x2), v1406(0xa0)
    0x140b: v140b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v140a(0x10000000000000000000000000000000000000000), v1404(0x1)
    0x140c: v140c = CALLER 
    0x140e: v140e = AND v140b(0xffffffffffffffffffffffffffffffffffffffff), v140c
    0x140f: v140f(0x0) = CONST 
    0x1413: MSTORE v140f(0x0), v140e
    0x1414: v1414(0x6) = CONST 
    0x1416: v1416(0x20) = CONST 
    0x141a: MSTORE v1416(0x20), v1414(0x6)
    0x141b: v141b(0x40) = CONST 
    0x141f: v141f = SHA3 v140f(0x0), v141b(0x40)
    0x1422: v1422 = AND vd3darg1, v140b(0xffffffffffffffffffffffffffffffffffffffff)
    0x1424: MSTORE v140f(0x0), v1422
    0x1427: MSTORE v1416(0x20), v141f
    0x1428: v1428 = SHA3 v140f(0x0), v141b(0x40)
    0x1429: v1429 = SLOAD v1428
    0x142a: v142a(0x1439) = CONST 
    0x142f: v142f(0xffffffff) = CONST 
    0x1434: v1434(0x1303) = CONST 
    0x1437: v1437(0x1303) = AND v1434(0x1303), v142f(0xffffffff)
    0x1438: v1438_0 = CALLPRIVATE v1437(0x1303), vd3darg0, v1429, v142a(0x1439)

    Begin block 0x1439
    prev=[0x1403], succ=[0x18b3d]
    =================================
    0x143a: v143a(0x1) = CONST 
    0x143c: v143c(0xa0) = CONST 
    0x143e: v143e(0x2) = CONST 
    0x1440: v1440(0x10000000000000000000000000000000000000000) = EXP v143e(0x2), v143c(0xa0)
    0x1441: v1441(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1440(0x10000000000000000000000000000000000000000), v143a(0x1)
    0x1442: v1442 = CALLER 
    0x1444: v1444 = AND v1441(0xffffffffffffffffffffffffffffffffffffffff), v1442
    0x1445: v1445(0x0) = CONST 
    0x1449: MSTORE v1445(0x0), v1444
    0x144a: v144a(0x6) = CONST 
    0x144c: v144c(0x20) = CONST 
    0x1450: MSTORE v144c(0x20), v144a(0x6)
    0x1451: v1451(0x40) = CONST 
    0x1455: v1455 = SHA3 v1445(0x0), v1451(0x40)
    0x1458: v1458 = AND vd3darg1, v1441(0xffffffffffffffffffffffffffffffffffffffff)
    0x145b: MSTORE v1445(0x0), v1458
    0x145f: MSTORE v144c(0x20), v1455
    0x1463: v1463 = SHA3 v1445(0x0), v1451(0x40)
    0x1466: SSTORE v1463, v1438_0
    0x146b: v146b(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x148e: v148e = MLOAD v1451(0x40)
    0x1491: MSTORE v148e, v1438_0
    0x1492: v1492(0x20) = CONST 
    0x1494: v1494 = ADD v1492(0x20), v148e
    0x1495: v1495(0x40) = CONST 
    0x1497: v1497 = MLOAD v1495(0x40)
    0x149a: v149a = SUB v1494, v1497
    0x149c: LOG3 v1497, v149a, v146b(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v1444, v1458
    0x149e: v149e(0x1) = CONST 
    0x14a4: JUMP vd52(0x18b3d)

    Begin block 0x18b3d
    prev=[0x1439], succ=[]
    =================================
    0x18b43: RETURNPRIVATE vd3darg2, v149e(0x1)

}

