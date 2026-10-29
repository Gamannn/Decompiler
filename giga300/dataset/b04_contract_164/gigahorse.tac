// ---- Gigahorse recovered facts ----
// Contract: b04_contract_164
// Public functions (27):
//   BuyTickets(address,uint256[])  [0x68ea307c]
//   ethfee()  [0xc259e9a7]
//   lost(uint256)  [0x7cbc4eb6]
//   lostTickets(uint256)  [0x50bb1c50]
//   lostTimestamp(uint256)  [0xa027bf4d]
//   maxNumber()  [0x3a4f6999]
//   mne()  [0xb87aa131]
//   mnefee()  [0x66ab7970]
//   owner()  [0x8da5cb5b]
//   percentWin()  [0x2a0b76a9]
//   previousEndPeriod()  [0xef7ace04]
//   rng()  [0xd605787b]
//   stakeHoldersfee()  [0xe988c4e1]
//   systemNumber()  [0x97b79688]
//   ticketsSold()  [0x8f15024f]
//   totalPaidOut()  [0x1357e1dc]
//   totalSentToStakeHolders()  [0xba39cf89]
//   transferFundsOut()  [0x3838aed1]
//   unknown_0xeeeeeeee()  [0xeeeeeeee]
//   updateFees(uint256,uint256,uint256)  [0x22429085]
//   updateMNEContract(address)  [0xa4921fcd]
//   updateMaxNumber(uint256)  [0xd2278261]
//   updateSystemNumber(uint256)  [0xd0c3454a]
//   winner(uint256)  [0x1cbeae5e]
//   winnerETHAmount(uint256)  [0x93ae7dd1]
//   winnerTickets(uint256)  [0xdfcab417]
//   winnerTimestamp(uint256)  [0xa9ff0238]
// Storage (20 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
//   slot 0xd, type: address[]   [from StorageOffset_Type]
//   slot 0xe, type: uint256[]   [from StorageOffset_Type]
//   slot 0xf, type: uint256[]   [from StorageOffset_Type]
//   slot 0x10, type: uint256[]   [from StorageOffset_Type]
//   slot 0x11, type: address[]   [from StorageOffset_Type]
//   slot 0x12, type: uint256[]   [from StorageOffset_Type]
//   slot 0x13, type: uint256[]   [from StorageOffset_Type]
// Access-guarded functions (2):
//   BuyTickets(address,uint256[]) guarded by stor0x0_0_19 [owner/access-guarded]
//   updateFees(uint256,uint256,uint256) guarded by stor0x9_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x185]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x9: v9(0x185) = CONST 
    0xc: JUMPI v9(0x185), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0xd1]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x97b79688) = CONST 
    0x19: v19 = GT v14(0x97b79688), v12
    0x1a: v1a(0xd1) = CONST 
    0x1d: JUMPI v1a(0xd1), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0x8a]
    =================================
    0x1f: v1f(0xc259e9a7) = CONST 
    0x24: v24 = GT v1f(0xc259e9a7), v12
    0x25: v25(0x8a) = CONST 
    0x28: JUMPI v25(0x8a), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0x64]
    =================================
    0x2a: v2a(0xd605787b) = CONST 
    0x2f: v2f = GT v2a(0xd605787b), v12
    0x30: v30(0x64) = CONST 
    0x33: JUMPI v30(0x64), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0x4ddbe]
    =================================
    0x35: v35(0xd605787b) = CONST 
    0x3a: v3a = EQ v35(0xd605787b), v12
    0x2f3be: v2f3be(0x4ddbe) = CONST 
    0x2f3de: JUMPI v2f3be(0x4ddbe), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0x4e7be]
    =================================
    0x40: v40(0xdfcab417) = CONST 
    0x45: v45 = EQ v40(0xdfcab417), v12
    0x2fdbe: v2fdbe(0x4e7be) = CONST 
    0x2fdde: JUMPI v2fdbe(0x4e7be), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x4f1be]
    =================================
    0x4b: v4b(0xe988c4e1) = CONST 
    0x50: v50 = EQ v4b(0xe988c4e1), v12
    0x307be: v307be(0x4f1be) = CONST 
    0x307de: JUMPI v307be(0x4f1be), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x4fbbe]
    =================================
    0x56: v56(0xef7ace04) = CONST 
    0x5b: v5b = EQ v56(0xef7ace04), v12
    0x311be: v311be(0x4fbbe) = CONST 
    0x311de: JUMPI v311be(0x4fbbe), v5b

    Begin block 0x60
    prev=[0x55], succ=[0x240c]
    =================================
    0x60: v60(0x240c) = CONST 
    0x63: JUMP v60(0x240c)

    Begin block 0x240c
    prev=[0x60], succ=[]
    =================================
    0x240d: v240d(0x0) = CONST 
    0x2410: REVERT v240d(0x0), v240d(0x0)

    Begin block 0x4fbbe
    prev=[0x55], succ=[]
    =================================
    0x4fbde: v4fbde(0x568) = CONST 
    0x4fbfe: CALLPRIVATE v4fbde(0x568)

    Begin block 0x4f1be
    prev=[0x4a], succ=[]
    =================================
    0x4f1de: v4f1de(0x553) = CONST 
    0x4f1fe: CALLPRIVATE v4f1de(0x553)

    Begin block 0x4e7be
    prev=[0x3f], succ=[]
    =================================
    0x4e7de: v4e7de(0x529) = CONST 
    0x4e7fe: CALLPRIVATE v4e7de(0x529)

    Begin block 0x4ddbe
    prev=[0x34], succ=[]
    =================================
    0x4ddde: v4ddde(0x514) = CONST 
    0x4ddfe: CALLPRIVATE v4ddde(0x514)

    Begin block 0x64
    prev=[0x29], succ=[0x70, 0x4bfbe]
    =================================
    0x66: v66(0xc259e9a7) = CONST 
    0x6b: v6b = EQ v66(0xc259e9a7), v12
    0x31bbe: v31bbe(0x4bfbe) = CONST 
    0x31bde: JUMPI v31bbe(0x4bfbe), v6b

    Begin block 0x70
    prev=[0x64], succ=[0x7b, 0x4c9be]
    =================================
    0x71: v71(0xd0c3454a) = CONST 
    0x76: v76 = EQ v71(0xd0c3454a), v12
    0x325be: v325be(0x4c9be) = CONST 
    0x325de: JUMPI v325be(0x4c9be), v76

    Begin block 0x7b
    prev=[0x70], succ=[0x86, 0x4d3be]
    =================================
    0x7c: v7c(0xd2278261) = CONST 
    0x81: v81 = EQ v7c(0xd2278261), v12
    0x32fbe: v32fbe(0x4d3be) = CONST 
    0x32fde: JUMPI v32fbe(0x4d3be), v81

    Begin block 0x86
    prev=[0x7b], succ=[0x2430]
    =================================
    0x86: v86(0x2430) = CONST 
    0x89: JUMP v86(0x2430)

    Begin block 0x2430
    prev=[0x86], succ=[]
    =================================
    0x2431: v2431(0x0) = CONST 
    0x2434: REVERT v2431(0x0), v2431(0x0)

    Begin block 0x4d3be
    prev=[0x7b], succ=[]
    =================================
    0x4d3de: v4d3de(0x4ea) = CONST 
    0x4d3fe: CALLPRIVATE v4d3de(0x4ea)

    Begin block 0x4c9be
    prev=[0x70], succ=[]
    =================================
    0x4c9de: v4c9de(0x4c0) = CONST 
    0x4c9fe: CALLPRIVATE v4c9de(0x4c0)

    Begin block 0x4bfbe
    prev=[0x64], succ=[]
    =================================
    0x4bfde: v4bfde(0x4ab) = CONST 
    0x4bffe: CALLPRIVATE v4bfde(0x4ab)

    Begin block 0x8a
    prev=[0x1e], succ=[0x96, 0x483be]
    =================================
    0x8c: v8c(0x97b79688) = CONST 
    0x91: v91 = EQ v8c(0x97b79688), v12
    0x339be: v339be(0x483be) = CONST 
    0x339de: JUMPI v339be(0x483be), v91

    Begin block 0x96
    prev=[0x8a], succ=[0xa1, 0x48dbe]
    =================================
    0x97: v97(0xa027bf4d) = CONST 
    0x9c: v9c = EQ v97(0xa027bf4d), v12
    0x343be: v343be(0x48dbe) = CONST 
    0x343de: JUMPI v343be(0x48dbe), v9c

    Begin block 0xa1
    prev=[0x96], succ=[0xac, 0x497be]
    =================================
    0xa2: va2(0xa4921fcd) = CONST 
    0xa7: va7 = EQ va2(0xa4921fcd), v12
    0x34dbe: v34dbe(0x497be) = CONST 
    0x34dde: JUMPI v34dbe(0x497be), va7

    Begin block 0xac
    prev=[0xa1], succ=[0xb7, 0x4a1be]
    =================================
    0xad: vad(0xa9ff0238) = CONST 
    0xb2: vb2 = EQ vad(0xa9ff0238), v12
    0x357be: v357be(0x4a1be) = CONST 
    0x357de: JUMPI v357be(0x4a1be), vb2

    Begin block 0xb7
    prev=[0xac], succ=[0xc2, 0x4abbe]
    =================================
    0xb8: vb8(0xb87aa131) = CONST 
    0xbd: vbd = EQ vb8(0xb87aa131), v12
    0x361be: v361be(0x4abbe) = CONST 
    0x361de: JUMPI v361be(0x4abbe), vbd

    Begin block 0xc2
    prev=[0xb7], succ=[0xcd, 0x4b5be]
    =================================
    0xc3: vc3(0xba39cf89) = CONST 
    0xc8: vc8 = EQ vc3(0xba39cf89), v12
    0x36bbe: v36bbe(0x4b5be) = CONST 
    0x36bde: JUMPI v36bbe(0x4b5be), vc8

    Begin block 0xcd
    prev=[0xc2], succ=[0x2454]
    =================================
    0xcd: vcd(0x2454) = CONST 
    0xd0: JUMP vcd(0x2454)

    Begin block 0x2454
    prev=[0xcd], succ=[]
    =================================
    0x2455: v2455(0x0) = CONST 
    0x2458: REVERT v2455(0x0), v2455(0x0)

    Begin block 0x4b5be
    prev=[0xc2], succ=[]
    =================================
    0x4b5de: v4b5de(0x496) = CONST 
    0x4b5fe: CALLPRIVATE v4b5de(0x496)

    Begin block 0x4abbe
    prev=[0xb7], succ=[]
    =================================
    0x4abde: v4abde(0x481) = CONST 
    0x4abfe: CALLPRIVATE v4abde(0x481)

    Begin block 0x4a1be
    prev=[0xac], succ=[]
    =================================
    0x4a1de: v4a1de(0x457) = CONST 
    0x4a1fe: CALLPRIVATE v4a1de(0x457)

    Begin block 0x497be
    prev=[0xa1], succ=[]
    =================================
    0x497de: v497de(0x424) = CONST 
    0x497fe: CALLPRIVATE v497de(0x424)

    Begin block 0x48dbe
    prev=[0x96], succ=[]
    =================================
    0x48dde: v48dde(0x3fa) = CONST 
    0x48dfe: CALLPRIVATE v48dde(0x3fa)

    Begin block 0x483be
    prev=[0x8a], succ=[]
    =================================
    0x483de: v483de(0x3e5) = CONST 
    0x483fe: CALLPRIVATE v483de(0x3e5)

    Begin block 0xd1
    prev=[0xd], succ=[0xdd, 0x13e]
    =================================
    0xd3: vd3(0x50bb1c50) = CONST 
    0xd8: vd8 = GT vd3(0x50bb1c50), v12
    0xd9: vd9(0x13e) = CONST 
    0xdc: JUMPI vd9(0x13e), vd8

    Begin block 0xdd
    prev=[0xd1], succ=[0xe8, 0x118]
    =================================
    0xde: vde(0x7cbc4eb6) = CONST 
    0xe3: ve3 = GT vde(0x7cbc4eb6), v12
    0xe4: ve4(0x118) = CONST 
    0xe7: JUMPI ve4(0x118), ve3

    Begin block 0xe8
    prev=[0xdd], succ=[0xf3, 0x45bbe]
    =================================
    0xe9: ve9(0x7cbc4eb6) = CONST 
    0xee: vee = EQ ve9(0x7cbc4eb6), v12
    0x375be: v375be(0x45bbe) = CONST 
    0x375de: JUMPI v375be(0x45bbe), vee

    Begin block 0xf3
    prev=[0xe8], succ=[0xfe, 0x465be]
    =================================
    0xf4: vf4(0x8da5cb5b) = CONST 
    0xf9: vf9 = EQ vf4(0x8da5cb5b), v12
    0x37fbe: v37fbe(0x465be) = CONST 
    0x37fde: JUMPI v37fbe(0x465be), vf9

    Begin block 0xfe
    prev=[0xf3], succ=[0x109, 0x46fbe]
    =================================
    0xff: vff(0x8f15024f) = CONST 
    0x104: v104 = EQ vff(0x8f15024f), v12
    0x389be: v389be(0x46fbe) = CONST 
    0x389de: JUMPI v389be(0x46fbe), v104

    Begin block 0x109
    prev=[0xfe], succ=[0x114, 0x479be]
    =================================
    0x10a: v10a(0x93ae7dd1) = CONST 
    0x10f: v10f = EQ v10a(0x93ae7dd1), v12
    0x393be: v393be(0x479be) = CONST 
    0x393de: JUMPI v393be(0x479be), v10f

    Begin block 0x114
    prev=[0x109], succ=[0x2478]
    =================================
    0x114: v114(0x2478) = CONST 
    0x117: JUMP v114(0x2478)

    Begin block 0x2478
    prev=[0x114], succ=[]
    =================================
    0x2479: v2479(0x0) = CONST 
    0x247c: REVERT v2479(0x0), v2479(0x0)

    Begin block 0x479be
    prev=[0x109], succ=[]
    =================================
    0x479de: v479de(0x3bb) = CONST 
    0x479fe: CALLPRIVATE v479de(0x3bb)

    Begin block 0x46fbe
    prev=[0xfe], succ=[]
    =================================
    0x46fde: v46fde(0x3a6) = CONST 
    0x46ffe: CALLPRIVATE v46fde(0x3a6)

    Begin block 0x465be
    prev=[0xf3], succ=[]
    =================================
    0x465de: v465de(0x391) = CONST 
    0x465fe: CALLPRIVATE v465de(0x391)

    Begin block 0x45bbe
    prev=[0xe8], succ=[]
    =================================
    0x45bde: v45bde(0x367) = CONST 
    0x45bfe: CALLPRIVATE v45bde(0x367)

    Begin block 0x118
    prev=[0xdd], succ=[0x124, 0x43dbe]
    =================================
    0x11a: v11a(0x50bb1c50) = CONST 
    0x11f: v11f = EQ v11a(0x50bb1c50), v12
    0x39dbe: v39dbe(0x43dbe) = CONST 
    0x39dde: JUMPI v39dbe(0x43dbe), v11f

    Begin block 0x124
    prev=[0x118], succ=[0x12f, 0x447be]
    =================================
    0x125: v125(0x66ab7970) = CONST 
    0x12a: v12a = EQ v125(0x66ab7970), v12
    0x3a7be: v3a7be(0x447be) = CONST 
    0x3a7de: JUMPI v3a7be(0x447be), v12a

    Begin block 0x12f
    prev=[0x124], succ=[0x13a, 0x451be]
    =================================
    0x130: v130(0x68ea307c) = CONST 
    0x135: v135 = EQ v130(0x68ea307c), v12
    0x3b1be: v3b1be(0x451be) = CONST 
    0x3b1de: JUMPI v3b1be(0x451be), v135

    Begin block 0x13a
    prev=[0x12f], succ=[0x249c]
    =================================
    0x13a: v13a(0x249c) = CONST 
    0x13d: JUMP v13a(0x249c)

    Begin block 0x249c
    prev=[0x13a], succ=[]
    =================================
    0x249d: v249d(0x0) = CONST 
    0x24a0: REVERT v249d(0x0), v249d(0x0)

    Begin block 0x451be
    prev=[0x12f], succ=[]
    =================================
    0x451de: v451de(0x2b4) = CONST 
    0x451fe: CALLPRIVATE v451de(0x2b4)

    Begin block 0x447be
    prev=[0x124], succ=[]
    =================================
    0x447de: v447de(0x29f) = CONST 
    0x447fe: CALLPRIVATE v447de(0x29f)

    Begin block 0x43dbe
    prev=[0x118], succ=[]
    =================================
    0x43dde: v43dde(0x275) = CONST 
    0x43dfe: CALLPRIVATE v43dde(0x275)

    Begin block 0x13e
    prev=[0xd1], succ=[0x14a, 0x401be]
    =================================
    0x140: v140(0x1357e1dc) = CONST 
    0x145: v145 = EQ v140(0x1357e1dc), v12
    0x3bbbe: v3bbbe(0x401be) = CONST 
    0x3bbde: JUMPI v3bbbe(0x401be), v145

    Begin block 0x14a
    prev=[0x13e], succ=[0x155, 0x40bbe]
    =================================
    0x14b: v14b(0x1cbeae5e) = CONST 
    0x150: v150 = EQ v14b(0x1cbeae5e), v12
    0x3c5be: v3c5be(0x40bbe) = CONST 
    0x3c5de: JUMPI v3c5be(0x40bbe), v150

    Begin block 0x155
    prev=[0x14a], succ=[0x160, 0x415be]
    =================================
    0x156: v156(0x22429085) = CONST 
    0x15b: v15b = EQ v156(0x22429085), v12
    0x3cfbe: v3cfbe(0x415be) = CONST 
    0x3cfde: JUMPI v3cfbe(0x415be), v15b

    Begin block 0x160
    prev=[0x155], succ=[0x16b, 0x41fbe]
    =================================
    0x161: v161(0x2a0b76a9) = CONST 
    0x166: v166 = EQ v161(0x2a0b76a9), v12
    0x3d9be: v3d9be(0x41fbe) = CONST 
    0x3d9de: JUMPI v3d9be(0x41fbe), v166

    Begin block 0x16b
    prev=[0x160], succ=[0x176, 0x429be]
    =================================
    0x16c: v16c(0x3838aed1) = CONST 
    0x171: v171 = EQ v16c(0x3838aed1), v12
    0x3e3be: v3e3be(0x429be) = CONST 
    0x3e3de: JUMPI v3e3be(0x429be), v171

    Begin block 0x176
    prev=[0x16b], succ=[0x181, 0x433be]
    =================================
    0x177: v177(0x3a4f6999) = CONST 
    0x17c: v17c = EQ v177(0x3a4f6999), v12
    0x3edbe: v3edbe(0x433be) = CONST 
    0x3edde: JUMPI v3edbe(0x433be), v17c

    Begin block 0x181
    prev=[0x176], succ=[0x24c0]
    =================================
    0x181: v181(0x24c0) = CONST 
    0x184: JUMP v181(0x24c0)

    Begin block 0x24c0
    prev=[0x181], succ=[]
    =================================
    0x24c1: v24c1(0x0) = CONST 
    0x24c4: REVERT v24c1(0x0), v24c1(0x0)

    Begin block 0x433be
    prev=[0x176], succ=[]
    =================================
    0x433de: v433de(0x260) = CONST 
    0x433fe: CALLPRIVATE v433de(0x260)

    Begin block 0x429be
    prev=[0x16b], succ=[]
    =================================
    0x429de: v429de(0x24b) = CONST 
    0x429fe: CALLPRIVATE v429de(0x24b)

    Begin block 0x41fbe
    prev=[0x160], succ=[]
    =================================
    0x41fde: v41fde(0x236) = CONST 
    0x41ffe: CALLPRIVATE v41fde(0x236)

    Begin block 0x415be
    prev=[0x155], succ=[]
    =================================
    0x415de: v415de(0x1fe) = CONST 
    0x415fe: CALLPRIVATE v415de(0x1fe)

    Begin block 0x40bbe
    prev=[0x14a], succ=[]
    =================================
    0x40bde: v40bde(0x1b8) = CONST 
    0x40bfe: CALLPRIVATE v40bde(0x1b8)

    Begin block 0x401be
    prev=[0x13e], succ=[]
    =================================
    0x401de: v401de(0x191) = CONST 
    0x401fe: CALLPRIVATE v401de(0x191)

    Begin block 0x185
    prev=[0x0], succ=[0x24e4, 0x3f7be]
    =================================
    0x186: v186 = CALLDATASIZE 
    0x187: v187(0x24e4) = CONST 
    0x18a: JUMPI v187(0x24e4), v186

    Begin block 0x24e4
    prev=[0x185], succ=[]
    =================================
    0x24e5: v24e5(0x0) = CONST 
    0x24e8: REVERT v24e5(0x0), v24e5(0x0)

    Begin block 0x3f7be
    prev=[0x185], succ=[]
    =================================
    0x3f7be: v3f7be(0x3f7fe) = CONST 
    0x3f7de: CALLPRIVATE v3f7be(0x3f7fe)

}

function totalPaidOut()() public {
    Begin block 0x191
    prev=[], succ=[0x199, 0x19d]
    =================================
    0x192: v192 = CALLVALUE 
    0x194: v194 = ISZERO v192
    0x195: v195(0x19d) = CONST 
    0x198: JUMPI v195(0x19d), v194

    Begin block 0x199
    prev=[0x191], succ=[]
    =================================
    0x199: v199(0x0) = CONST 
    0x19c: REVERT v199(0x0), v199(0x0)

    Begin block 0x19d
    prev=[0x191], succ=[0x57d]
    =================================
    0x19f: v19f(0x17310) = CONST 
    0x1a2: v1a2(0x57d) = CONST 
    0x1a5: JUMP v1a2(0x57d)

    Begin block 0x57d
    prev=[0x19d], succ=[0x17310]
    =================================
    0x57e: v57e(0x7) = CONST 
    0x580: v580 = SLOAD v57e(0x7)
    0x582: JUMP v19f(0x17310)

    Begin block 0x17310
    prev=[0x57d], succ=[]
    =================================
    0x17311: v17311(0x40) = CONST 
    0x17314: v17314 = MLOAD v17311(0x40)
    0x17317: MSTORE v17314, v580
    0x17318: v17318 = MLOAD v17311(0x40)
    0x1731c: v1731c = SUB v17314, v17318
    0x1731d: v1731d(0x20) = CONST 
    0x1731f: v1731f = ADD v1731d(0x20), v1731c
    0x17321: RETURN v17318, v1731f

}

function winner(uint256)() public {
    Begin block 0x1b8
    prev=[], succ=[0x1c0, 0x1c4]
    =================================
    0x1b9: v1b9 = CALLVALUE 
    0x1bb: v1bb = ISZERO v1b9
    0x1bc: v1bc(0x1c4) = CONST 
    0x1bf: JUMPI v1bc(0x1c4), v1bb

    Begin block 0x1c0
    prev=[0x1b8], succ=[]
    =================================
    0x1c0: v1c0(0x0) = CONST 
    0x1c3: REVERT v1c0(0x0), v1c0(0x0)

    Begin block 0x1c4
    prev=[0x1b8], succ=[0x1d7, 0x1db]
    =================================
    0x1c6: v1c6(0x17341) = CONST 
    0x1c9: v1c9(0x4) = CONST 
    0x1cc: v1cc = CALLDATASIZE 
    0x1cd: v1cd = SUB v1cc, v1c9(0x4)
    0x1ce: v1ce(0x20) = CONST 
    0x1d1: v1d1 = LT v1cd, v1ce(0x20)
    0x1d2: v1d2 = ISZERO v1d1
    0x1d3: v1d3(0x1db) = CONST 
    0x1d6: JUMPI v1d3(0x1db), v1d2

    Begin block 0x1d7
    prev=[0x1c4], succ=[]
    =================================
    0x1d7: v1d7(0x0) = CONST 
    0x1da: REVERT v1d7(0x0), v1d7(0x0)

    Begin block 0x1db
    prev=[0x1c4], succ=[0x583]
    =================================
    0x1dd: v1dd = CALLDATALOAD v1c9(0x4)
    0x1de: v1de(0x583) = CONST 
    0x1e1: JUMP v1de(0x583)

    Begin block 0x583
    prev=[0x1db], succ=[0x58f, 0x177ec]
    =================================
    0x584: v584(0xd) = CONST 
    0x588: v588 = SLOAD v584(0xd)
    0x58a: v58a = LT v1dd, v588
    0x58b: v58b(0x177ec) = CONST 
    0x58e: JUMPI v58b(0x177ec), v58a

    Begin block 0x58f
    prev=[0x583], succ=[]
    =================================
    0x58f: THROW 

    Begin block 0x177ec
    prev=[0x583], succ=[0x17341]
    =================================
    0x177ed: v177ed(0x0) = CONST 
    0x177f1: MSTORE v177ed(0x0), v584(0xd)
    0x177f2: v177f2(0x20) = CONST 
    0x177f6: v177f6 = SHA3 v177ed(0x0), v177f2(0x20)
    0x177f7: v177f7 = ADD v177f6, v1dd
    0x177f8: v177f8 = SLOAD v177f7
    0x177f9: v177f9(0x1) = CONST 
    0x177fb: v177fb(0x1) = CONST 
    0x177fd: v177fd(0xa0) = CONST 
    0x177ff: v177ff(0x10000000000000000000000000000000000000000) = SHL v177fd(0xa0), v177fb(0x1)
    0x17800: v17800(0xffffffffffffffffffffffffffffffffffffffff) = SUB v177ff(0x10000000000000000000000000000000000000000), v177f9(0x1)
    0x17801: v17801 = AND v17800(0xffffffffffffffffffffffffffffffffffffffff), v177f8
    0x17805: JUMP v1c6(0x17341)

    Begin block 0x17341
    prev=[0x177ec], succ=[]
    =================================
    0x17342: v17342(0x40) = CONST 
    0x17345: v17345 = MLOAD v17342(0x40)
    0x17346: v17346(0x1) = CONST 
    0x17348: v17348(0x1) = CONST 
    0x1734a: v1734a(0xa0) = CONST 
    0x1734c: v1734c(0x10000000000000000000000000000000000000000) = SHL v1734a(0xa0), v17348(0x1)
    0x1734d: v1734d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1734c(0x10000000000000000000000000000000000000000), v17346(0x1)
    0x17350: v17350 = AND v17801, v1734d(0xffffffffffffffffffffffffffffffffffffffff)
    0x17352: MSTORE v17345, v17350
    0x17353: v17353 = MLOAD v17342(0x40)
    0x17357: v17357 = SUB v17345, v17353
    0x17358: v17358(0x20) = CONST 
    0x1735a: v1735a = ADD v17358(0x20), v17357
    0x1735c: RETURN v17353, v1735a

}

function updateFees(uint256,uint256,uint256)() public {
    Begin block 0x1fe
    prev=[], succ=[0x206, 0x20a]
    =================================
    0x1ff: v1ff = CALLVALUE 
    0x201: v201 = ISZERO v1ff
    0x202: v202(0x20a) = CONST 
    0x205: JUMPI v202(0x20a), v201

    Begin block 0x206
    prev=[0x1fe], succ=[]
    =================================
    0x206: v206(0x0) = CONST 
    0x209: REVERT v206(0x0), v206(0x0)

    Begin block 0x20a
    prev=[0x1fe], succ=[0x21d, 0x221]
    =================================
    0x20c: v20c(0x1737c) = CONST 
    0x20f: v20f(0x4) = CONST 
    0x212: v212 = CALLDATASIZE 
    0x213: v213 = SUB v212, v20f(0x4)
    0x214: v214(0x60) = CONST 
    0x217: v217 = LT v213, v214(0x60)
    0x218: v218 = ISZERO v217
    0x219: v219(0x221) = CONST 
    0x21c: JUMPI v219(0x221), v218

    Begin block 0x21d
    prev=[0x20a], succ=[]
    =================================
    0x21d: v21d(0x0) = CONST 
    0x220: REVERT v21d(0x0), v21d(0x0)

    Begin block 0x221
    prev=[0x20a], succ=[0x5aa]
    =================================
    0x224: v224 = CALLDATALOAD v20f(0x4)
    0x226: v226(0x20) = CONST 
    0x229: v229 = ADD v20f(0x4), v226(0x20)
    0x22a: v22a = CALLDATALOAD v229
    0x22c: v22c(0x40) = CONST 
    0x22e: v22e = ADD v22c(0x40), v20f(0x4)
    0x22f: v22f = CALLDATALOAD v22e
    0x230: v230(0x5aa) = CONST 
    0x233: JUMP v230(0x5aa)

    Begin block 0x5aa
    prev=[0x221], succ=[0x5be, 0x2508]
    =================================
    0x5ab: v5ab(0x9) = CONST 
    0x5ad: v5ad = SLOAD v5ab(0x9)
    0x5ae: v5ae(0x1) = CONST 
    0x5b0: v5b0(0x1) = CONST 
    0x5b2: v5b2(0xa0) = CONST 
    0x5b4: v5b4(0x10000000000000000000000000000000000000000) = SHL v5b2(0xa0), v5b0(0x1)
    0x5b5: v5b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5b4(0x10000000000000000000000000000000000000000), v5ae(0x1)
    0x5b6: v5b6 = AND v5b5(0xffffffffffffffffffffffffffffffffffffffff), v5ad
    0x5b7: v5b7 = CALLER 
    0x5b8: v5b8 = EQ v5b7, v5b6
    0x5b9: v5b9 = ISZERO v5b8
    0x5ba: v5ba(0x2508) = CONST 
    0x5bd: JUMPI v5ba(0x2508), v5b9

    Begin block 0x5be
    prev=[0x5aa], succ=[0x1737c]
    =================================
    0x5be: v5be(0x2) = CONST 
    0x5c3: SSTORE v5be(0x2), v224
    0x5c4: v5c4(0x4) = CONST 
    0x5c6: SSTORE v5c4(0x4), v22a
    0x5c7: v5c7(0x5) = CONST 
    0x5c9: SSTORE v5c7(0x5), v22f
    0x5ca: JUMP v20c(0x1737c)

    Begin block 0x1737c
    prev=[0x5be], succ=[]
    =================================
    0x1737d: STOP 

    Begin block 0x2508
    prev=[0x5aa], succ=[]
    =================================
    0x2509: v2509(0x0) = CONST 
    0x250c: REVERT v2509(0x0), v2509(0x0)

}

function percentWin()() public {
    Begin block 0x236
    prev=[], succ=[0x23e, 0x242]
    =================================
    0x237: v237 = CALLVALUE 
    0x239: v239 = ISZERO v237
    0x23a: v23a(0x242) = CONST 
    0x23d: JUMPI v23a(0x242), v239

    Begin block 0x23e
    prev=[0x236], succ=[]
    =================================
    0x23e: v23e(0x0) = CONST 
    0x241: REVERT v23e(0x0), v23e(0x0)

    Begin block 0x242
    prev=[0x236], succ=[0x5cb]
    =================================
    0x244: v244(0x1739d) = CONST 
    0x247: v247(0x5cb) = CONST 
    0x24a: JUMP v247(0x5cb)

    Begin block 0x5cb
    prev=[0x242], succ=[0x1739d]
    =================================
    0x5cc: v5cc(0x3) = CONST 
    0x5ce: v5ce = SLOAD v5cc(0x3)
    0x5d0: JUMP v244(0x1739d)

    Begin block 0x1739d
    prev=[0x5cb], succ=[]
    =================================
    0x1739e: v1739e(0x40) = CONST 
    0x173a1: v173a1 = MLOAD v1739e(0x40)
    0x173a4: MSTORE v173a1, v5ce
    0x173a5: v173a5 = MLOAD v1739e(0x40)
    0x173a9: v173a9 = SUB v173a1, v173a5
    0x173aa: v173aa(0x20) = CONST 
    0x173ac: v173ac = ADD v173aa(0x20), v173a9
    0x173ae: RETURN v173a5, v173ac

}

function transferFundsOut()() public {
    Begin block 0x24b
    prev=[], succ=[0x253, 0x257]
    =================================
    0x24c: v24c = CALLVALUE 
    0x24e: v24e = ISZERO v24c
    0x24f: v24f(0x257) = CONST 
    0x252: JUMPI v24f(0x257), v24e

    Begin block 0x253
    prev=[0x24b], succ=[]
    =================================
    0x253: v253(0x0) = CONST 
    0x256: REVERT v253(0x0), v253(0x0)

    Begin block 0x257
    prev=[0x24b], succ=[0x173ce]
    =================================
    0x259: v259(0x173ce) = CONST 
    0x25c: v25c(0x5d1) = CONST 
    0x25f: CALLPRIVATE v25c(0x5d1), v259(0x173ce)

    Begin block 0x173ce
    prev=[0x257], succ=[]
    =================================
    0x173cf: STOP 

}

function maxNumber()() public {
    Begin block 0x260
    prev=[], succ=[0x268, 0x26c]
    =================================
    0x261: v261 = CALLVALUE 
    0x263: v263 = ISZERO v261
    0x264: v264(0x26c) = CONST 
    0x267: JUMPI v264(0x26c), v263

    Begin block 0x268
    prev=[0x260], succ=[]
    =================================
    0x268: v268(0x0) = CONST 
    0x26b: REVERT v268(0x0), v268(0x0)

    Begin block 0x26c
    prev=[0x260], succ=[0x659]
    =================================
    0x26e: v26e(0x173ef) = CONST 
    0x271: v271(0x659) = CONST 
    0x274: JUMP v271(0x659)

    Begin block 0x659
    prev=[0x26c], succ=[0x173ef]
    =================================
    0x65a: v65a(0xa) = CONST 
    0x65c: v65c = SLOAD v65a(0xa)
    0x65e: JUMP v26e(0x173ef)

    Begin block 0x173ef
    prev=[0x659], succ=[]
    =================================
    0x173f0: v173f0(0x40) = CONST 
    0x173f3: v173f3 = MLOAD v173f0(0x40)
    0x173f6: MSTORE v173f3, v65c
    0x173f7: v173f7 = MLOAD v173f0(0x40)
    0x173fb: v173fb = SUB v173f3, v173f7
    0x173fc: v173fc(0x20) = CONST 
    0x173fe: v173fe = ADD v173fc(0x20), v173fb
    0x17400: RETURN v173f7, v173fe

}

function lostTickets(uint256)() public {
    Begin block 0x275
    prev=[], succ=[0x27d, 0x281]
    =================================
    0x276: v276 = CALLVALUE 
    0x278: v278 = ISZERO v276
    0x279: v279(0x281) = CONST 
    0x27c: JUMPI v279(0x281), v278

    Begin block 0x27d
    prev=[0x275], succ=[]
    =================================
    0x27d: v27d(0x0) = CONST 
    0x280: REVERT v27d(0x0), v27d(0x0)

    Begin block 0x281
    prev=[0x275], succ=[0x294, 0x298]
    =================================
    0x283: v283(0x17420) = CONST 
    0x286: v286(0x4) = CONST 
    0x289: v289 = CALLDATASIZE 
    0x28a: v28a = SUB v289, v286(0x4)
    0x28b: v28b(0x20) = CONST 
    0x28e: v28e = LT v28a, v28b(0x20)
    0x28f: v28f = ISZERO v28e
    0x290: v290(0x298) = CONST 
    0x293: JUMPI v290(0x298), v28f

    Begin block 0x294
    prev=[0x281], succ=[]
    =================================
    0x294: v294(0x0) = CONST 
    0x297: REVERT v294(0x0), v294(0x0)

    Begin block 0x298
    prev=[0x281], succ=[0x65f]
    =================================
    0x29a: v29a = CALLDATALOAD v286(0x4)
    0x29b: v29b(0x65f) = CONST 
    0x29e: JUMP v29b(0x65f)

    Begin block 0x65f
    prev=[0x298], succ=[0x66b, 0x17825]
    =================================
    0x660: v660(0x12) = CONST 
    0x664: v664 = SLOAD v660(0x12)
    0x666: v666 = LT v29a, v664
    0x667: v667(0x17825) = CONST 
    0x66a: JUMPI v667(0x17825), v666

    Begin block 0x66b
    prev=[0x65f], succ=[]
    =================================
    0x66b: THROW 

    Begin block 0x17825
    prev=[0x65f], succ=[0x17420]
    =================================
    0x17826: v17826(0x0) = CONST 
    0x1782a: MSTORE v17826(0x0), v660(0x12)
    0x1782b: v1782b(0x20) = CONST 
    0x1782f: v1782f = SHA3 v17826(0x0), v1782b(0x20)
    0x17830: v17830 = ADD v1782f, v29a
    0x17831: v17831 = SLOAD v17830
    0x17835: JUMP v283(0x17420)

    Begin block 0x17420
    prev=[0x17825], succ=[]
    =================================
    0x17421: v17421(0x40) = CONST 
    0x17424: v17424 = MLOAD v17421(0x40)
    0x17427: MSTORE v17424, v17831
    0x17428: v17428 = MLOAD v17421(0x40)
    0x1742c: v1742c = SUB v17424, v17428
    0x1742d: v1742d(0x20) = CONST 
    0x1742f: v1742f = ADD v1742d(0x20), v1742c
    0x17431: RETURN v17428, v1742f

}

function mnefee()() public {
    Begin block 0x29f
    prev=[], succ=[0x2a7, 0x2ab]
    =================================
    0x2a0: v2a0 = CALLVALUE 
    0x2a2: v2a2 = ISZERO v2a0
    0x2a3: v2a3(0x2ab) = CONST 
    0x2a6: JUMPI v2a3(0x2ab), v2a2

    Begin block 0x2a7
    prev=[0x29f], succ=[]
    =================================
    0x2a7: v2a7(0x0) = CONST 
    0x2aa: REVERT v2a7(0x0), v2a7(0x0)

    Begin block 0x2ab
    prev=[0x29f], succ=[0x67d]
    =================================
    0x2ad: v2ad(0x17451) = CONST 
    0x2b0: v2b0(0x67d) = CONST 
    0x2b3: JUMP v2b0(0x67d)

    Begin block 0x67d
    prev=[0x2ab], succ=[0x17451]
    =================================
    0x67e: v67e(0x4) = CONST 
    0x680: v680 = SLOAD v67e(0x4)
    0x682: JUMP v2ad(0x17451)

    Begin block 0x17451
    prev=[0x67d], succ=[]
    =================================
    0x17452: v17452(0x40) = CONST 
    0x17455: v17455 = MLOAD v17452(0x40)
    0x17458: MSTORE v17455, v680
    0x17459: v17459 = MLOAD v17452(0x40)
    0x1745d: v1745d = SUB v17455, v17459
    0x1745e: v1745e(0x20) = CONST 
    0x17460: v17460 = ADD v1745e(0x20), v1745d
    0x17462: RETURN v17459, v17460

}

function BuyTickets(address,uint256[])() public {
    Begin block 0x2b4
    prev=[], succ=[0x2c6, 0x2ca]
    =================================
    0x2b5: v2b5(0x17482) = CONST 
    0x2b8: v2b8(0x4) = CONST 
    0x2bb: v2bb = CALLDATASIZE 
    0x2bc: v2bc = SUB v2bb, v2b8(0x4)
    0x2bd: v2bd(0x40) = CONST 
    0x2c0: v2c0 = LT v2bc, v2bd(0x40)
    0x2c1: v2c1 = ISZERO v2c0
    0x2c2: v2c2(0x2ca) = CONST 
    0x2c5: JUMPI v2c2(0x2ca), v2c1

    Begin block 0x2c6
    prev=[0x2b4], succ=[]
    =================================
    0x2c6: v2c6(0x0) = CONST 
    0x2c9: REVERT v2c6(0x0), v2c6(0x0)

    Begin block 0x2ca
    prev=[0x2b4], succ=[0x2f1, 0x2f5]
    =================================
    0x2cb: v2cb(0x1) = CONST 
    0x2cd: v2cd(0x1) = CONST 
    0x2cf: v2cf(0xa0) = CONST 
    0x2d1: v2d1(0x10000000000000000000000000000000000000000) = SHL v2cf(0xa0), v2cd(0x1)
    0x2d2: v2d2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2d1(0x10000000000000000000000000000000000000000), v2cb(0x1)
    0x2d4: v2d4 = CALLDATALOAD v2b8(0x4)
    0x2d5: v2d5 = AND v2d4, v2d2(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d9: v2d9 = ADD v2b8(0x4), v2bc
    0x2db: v2db(0x40) = CONST 
    0x2de: v2de = ADD v2b8(0x4), v2db(0x40)
    0x2df: v2df(0x20) = CONST 
    0x2e2: v2e2 = ADD v2b8(0x4), v2df(0x20)
    0x2e3: v2e3 = CALLDATALOAD v2e2
    0x2e4: v2e4(0x100000000) = CONST 
    0x2eb: v2eb = GT v2e3, v2e4(0x100000000)
    0x2ec: v2ec = ISZERO v2eb
    0x2ed: v2ed(0x2f5) = CONST 
    0x2f0: JUMPI v2ed(0x2f5), v2ec

    Begin block 0x2f1
    prev=[0x2ca], succ=[]
    =================================
    0x2f1: v2f1(0x0) = CONST 
    0x2f4: REVERT v2f1(0x0), v2f1(0x0)

    Begin block 0x2f5
    prev=[0x2ca], succ=[0x303, 0x307]
    =================================
    0x2f7: v2f7 = ADD v2b8(0x4), v2e3
    0x2f9: v2f9(0x20) = CONST 
    0x2fc: v2fc = ADD v2f7, v2f9(0x20)
    0x2fd: v2fd = GT v2fc, v2d9
    0x2fe: v2fe = ISZERO v2fd
    0x2ff: v2ff(0x307) = CONST 
    0x302: JUMPI v2ff(0x307), v2fe

    Begin block 0x303
    prev=[0x2f5], succ=[]
    =================================
    0x303: v303(0x0) = CONST 
    0x306: REVERT v303(0x0), v303(0x0)

    Begin block 0x307
    prev=[0x2f5], succ=[0x325, 0x329]
    =================================
    0x309: v309 = CALLDATALOAD v2f7
    0x30b: v30b(0x20) = CONST 
    0x30d: v30d = ADD v30b(0x20), v2f7
    0x310: v310(0x20) = CONST 
    0x313: v313 = MUL v309, v310(0x20)
    0x315: v315 = ADD v30d, v313
    0x316: v316 = GT v315, v2d9
    0x317: v317(0x100000000) = CONST 
    0x31e: v31e = GT v309, v317(0x100000000)
    0x31f: v31f = OR v31e, v316
    0x320: v320 = ISZERO v31f
    0x321: v321(0x329) = CONST 
    0x324: JUMPI v321(0x329), v320

    Begin block 0x325
    prev=[0x307], succ=[]
    =================================
    0x325: v325(0x0) = CONST 
    0x328: REVERT v325(0x0), v325(0x0)

    Begin block 0x329
    prev=[0x307], succ=[0x683]
    =================================
    0x32e: v32e(0x20) = CONST 
    0x330: v330 = MUL v32e(0x20), v309
    0x331: v331(0x20) = CONST 
    0x333: v333 = ADD v331(0x20), v330
    0x334: v334(0x40) = CONST 
    0x336: v336 = MLOAD v334(0x40)
    0x339: v339 = ADD v336, v333
    0x33a: v33a(0x40) = CONST 
    0x33c: MSTORE v33a(0x40), v339
    0x344: MSTORE v336, v309
    0x345: v345(0x20) = CONST 
    0x347: v347 = ADD v345(0x20), v336
    0x34a: v34a(0x20) = CONST 
    0x34c: v34c = MUL v34a(0x20), v309
    0x350: CALLDATACOPY v347, v30d, v34c
    0x351: v351(0x0) = CONST 
    0x354: v354 = ADD v347, v34c
    0x358: MSTORE v354, v351(0x0)
    0x35d: v35d(0x683) = CONST 
    0x366: JUMP v35d(0x683)

    Begin block 0x683
    prev=[0x329], succ=[0x697, 0x69b]
    =================================
    0x684: v684(0x0) = CONST 
    0x687: v687 = SLOAD v684(0x0)
    0x688: v688(0x1) = CONST 
    0x68a: v68a(0x1) = CONST 
    0x68c: v68c(0xa0) = CONST 
    0x68e: v68e(0x10000000000000000000000000000000000000000) = SHL v68c(0xa0), v68a(0x1)
    0x68f: v68f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v68e(0x10000000000000000000000000000000000000000), v688(0x1)
    0x690: v690 = AND v68f(0xffffffffffffffffffffffffffffffffffffffff), v687
    0x691: v691 = CALLER 
    0x692: v692 = EQ v691, v690
    0x693: v693(0x69b) = CONST 
    0x696: JUMPI v693(0x69b), v692

    Begin block 0x697
    prev=[0x683], succ=[]
    =================================
    0x697: v697(0x0) = CONST 
    0x69a: REVERT v697(0x0), v697(0x0)

    Begin block 0x69b
    prev=[0x683], succ=[0x6a6, 0x71a]
    =================================
    0x69c: v69c(0xc) = CONST 
    0x69e: v69e = SLOAD v69c(0xc)
    0x69f: v69f = TIMESTAMP 
    0x6a0: v6a0 = GT v69f, v69e
    0x6a1: v6a1 = ISZERO v6a0
    0x6a2: v6a2(0x71a) = CONST 
    0x6a5: JUMPI v6a2(0x71a), v6a1

    Begin block 0x6a6
    prev=[0x69b], succ=[0xe47]
    =================================
    0x6a6: v6a6(0xc) = CONST 
    0x6a8: v6a8 = SLOAD v6a6(0xc)
    0x6a9: v6a9(0xc) = CONST 
    0x6ab: v6ab = SLOAD v6a9(0xc)
    0x6ac: v6ac(0x28206f) = CONST 
    0x6b0: v6b0 = ADD v6ac(0x28206f), v6ab
    0x6b1: v6b1 = ADDRESS 
    0x6b2: v6b2(0x40) = CONST 
    0x6b4: v6b4 = MLOAD v6b2(0x40)
    0x6b5: v6b5(0x6bd) = CONST 
    0x6b9: v6b9(0xe47) = CONST 
    0x6bc: JUMP v6b9(0xe47)

    Begin block 0xe47
    prev=[0x6a6], succ=[0x6bd]
    =================================
    0xe48: ve48(0x344) = CONST 
    0xe4c: ve4c(0xe55) = CONST 
    0xe50: CODECOPY v6b4, ve4c(0xe55), ve48(0x344)
    0xe51: ve51 = ADD ve48(0x344), v6b4
    0xe53: JUMP v6b5(0x6bd)

    Begin block 0x6bd
    prev=[0xe47], succ=[0x6ef, 0x6f8]
    =================================
    0x6c0: MSTORE ve51, v6a8
    0x6c1: v6c1(0x20) = CONST 
    0x6c4: v6c4 = ADD ve51, v6c1(0x20)
    0x6c8: MSTORE v6c4, v6b0
    0x6c9: v6c9(0x1) = CONST 
    0x6cb: v6cb(0x1) = CONST 
    0x6cd: v6cd(0xa0) = CONST 
    0x6cf: v6cf(0x10000000000000000000000000000000000000000) = SHL v6cd(0xa0), v6cb(0x1)
    0x6d0: v6d0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6cf(0x10000000000000000000000000000000000000000), v6c9(0x1)
    0x6d1: v6d1 = AND v6d0(0xffffffffffffffffffffffffffffffffffffffff), v6b1
    0x6d2: v6d2(0x40) = CONST 
    0x6d6: v6d6 = ADD ve51, v6d2(0x40)
    0x6da: MSTORE v6d6, v6d1
    0x6db: v6db = MLOAD v6d2(0x40)
    0x6df: v6df = SUB ve51, v6db
    0x6e0: v6e0(0x60) = CONST 
    0x6e2: v6e2 = ADD v6e0(0x60), v6df
    0x6e4: v6e4(0x0) = CONST 
    0x6e6: v6e6 = CREATE v6e4(0x0), v6db, v6e2
    0x6e8: v6e8 = ISZERO v6e6
    0x6ea: v6ea = ISZERO v6e8
    0x6eb: v6eb(0x6f8) = CONST 
    0x6ee: JUMPI v6eb(0x6f8), v6ea

    Begin block 0x6ef
    prev=[0x6bd], succ=[]
    =================================
    0x6ef: v6ef = RETURNDATASIZE 
    0x6f0: v6f0(0x0) = CONST 
    0x6f3: RETURNDATACOPY v6f0(0x0), v6f0(0x0), v6ef
    0x6f4: v6f4 = RETURNDATASIZE 
    0x6f5: v6f5(0x0) = CONST 
    0x6f7: REVERT v6f5(0x0), v6f4

    Begin block 0x6f8
    prev=[0x6bd], succ=[0x71a]
    =================================
    0x6fa: v6fa(0x1) = CONST 
    0x6fd: v6fd = SLOAD v6fa(0x1)
    0x6fe: v6fe(0x1) = CONST 
    0x700: v700(0x1) = CONST 
    0x702: v702(0xa0) = CONST 
    0x704: v704(0x10000000000000000000000000000000000000000) = SHL v702(0xa0), v700(0x1)
    0x705: v705(0xffffffffffffffffffffffffffffffffffffffff) = SUB v704(0x10000000000000000000000000000000000000000), v6fe(0x1)
    0x706: v706(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v705(0xffffffffffffffffffffffffffffffffffffffff)
    0x707: v707 = AND v706(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v6fd
    0x708: v708(0x1) = CONST 
    0x70a: v70a(0x1) = CONST 
    0x70c: v70c(0xa0) = CONST 
    0x70e: v70e(0x10000000000000000000000000000000000000000) = SHL v70c(0xa0), v70a(0x1)
    0x70f: v70f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v70e(0x10000000000000000000000000000000000000000), v708(0x1)
    0x713: v713 = AND v70f(0xffffffffffffffffffffffffffffffffffffffff), v6e6
    0x717: v717 = OR v713, v707
    0x719: SSTORE v6fa(0x1), v717
    0x4b58: v4b58(0x71a) = CONST 
    0x4b78: JUMP v4b58(0x71a)

    Begin block 0x71a
    prev=[0x69b, 0x6f8], succ=[0x72d, 0x72e]
    =================================
    0x71b: v71b(0x0) = CONST 
    0x720: v720(0x60) = CONST 
    0x723: v723(0x0) = CONST 
    0x726: v726 = MLOAD v336
    0x728: v728 = LT v723(0x0), v726
    0x729: v729(0x72e) = CONST 
    0x72c: JUMPI v729(0x72e), v728

    Begin block 0x72d
    prev=[0x71a], succ=[]
    =================================
    0x72d: THROW 

    Begin block 0x72e
    prev=[0x71a], succ=[0x750, 0x75f]
    =================================
    0x72f: v72f(0x20) = CONST 
    0x731: v731 = MUL v72f(0x20), v723(0x0)
    0x732: v732(0x20) = CONST 
    0x734: v734 = ADD v732(0x20), v731
    0x735: v735 = ADD v734, v336
    0x736: v736 = MLOAD v735
    0x737: v737(0x40) = CONST 
    0x739: v739 = MLOAD v737(0x40)
    0x73d: MSTORE v739, v736
    0x73f: v73f(0x20) = CONST 
    0x741: v741 = MUL v73f(0x20), v736
    0x742: v742(0x20) = CONST 
    0x744: v744 = ADD v742(0x20), v741
    0x746: v746 = ADD v739, v744
    0x747: v747(0x40) = CONST 
    0x749: MSTORE v747(0x40), v746
    0x74b: v74b = ISZERO v736
    0x74c: v74c(0x75f) = CONST 
    0x74f: JUMPI v74c(0x75f), v74b

    Begin block 0x750
    prev=[0x72e], succ=[0x75f]
    =================================
    0x751: v751(0x20) = CONST 
    0x753: v753 = ADD v751(0x20), v739
    0x754: v754(0x20) = CONST 
    0x757: v757 = MUL v736, v754(0x20)
    0x759: v759 = CODESIZE 
    0x75b: CODECOPY v753, v759, v757
    0x75c: v75c = ADD v757, v753
    0x5558: v5558(0x75f) = CONST 
    0x5578: JUMP v5558(0x75f)

    Begin block 0x75f
    prev=[0x72e, 0x750], succ=[0x782, 0x783]
    =================================
    0x761: v761(0x1) = CONST 
    0x763: v763 = SLOAD v761(0x1)
    0x765: v765 = MLOAD v336
    0x769: v769(0x1) = CONST 
    0x76b: v76b(0x1) = CONST 
    0x76d: v76d(0xa0) = CONST 
    0x76f: v76f(0x10000000000000000000000000000000000000000) = SHL v76d(0xa0), v76b(0x1)
    0x770: v770(0xffffffffffffffffffffffffffffffffffffffff) = SUB v76f(0x10000000000000000000000000000000000000000), v769(0x1)
    0x771: v771 = AND v770(0xffffffffffffffffffffffffffffffffffffffff), v763
    0x773: v773(0xe7026b23) = CONST 
    0x77b: v77b(0x0) = CONST 
    0x77e: v77e(0x783) = CONST 
    0x781: JUMPI v77e(0x783), v765

    Begin block 0x782
    prev=[0x75f], succ=[]
    =================================
    0x782: THROW 

    Begin block 0x783
    prev=[0x75f], succ=[0x7e9, 0x7ed]
    =================================
    0x784: v784(0x20) = CONST 
    0x786: v786 = MUL v784(0x20), v77b(0x0)
    0x787: v787(0x20) = CONST 
    0x789: v789 = ADD v787(0x20), v786
    0x78a: v78a = ADD v789, v336
    0x78b: v78b = MLOAD v78a
    0x78c: v78c(0xb) = CONST 
    0x78e: v78e = SLOAD v78c(0xb)
    0x78f: v78f(0xa) = CONST 
    0x791: v791 = SLOAD v78f(0xa)
    0x793: v793(0x40) = CONST 
    0x795: v795 = MLOAD v793(0x40)
    0x797: v797(0xffffffff) = CONST 
    0x79c: v79c = AND v797(0xffffffff), v773(0xe7026b23)
    0x79d: v79d(0xe0) = CONST 
    0x79f: v79f = SHL v79d(0xe0), v79c
    0x7a1: MSTORE v795, v79f
    0x7a2: v7a2(0x4) = CONST 
    0x7a4: v7a4 = ADD v7a2(0x4), v795
    0x7a8: MSTORE v7a4, v78b
    0x7a9: v7a9(0x20) = CONST 
    0x7ab: v7ab = ADD v7a9(0x20), v7a4
    0x7ae: MSTORE v7ab, v78e
    0x7af: v7af(0x20) = CONST 
    0x7b1: v7b1 = ADD v7af(0x20), v7ab
    0x7b4: MSTORE v7b1, v791
    0x7b5: v7b5(0x20) = CONST 
    0x7b7: v7b7 = ADD v7b5(0x20), v7b1
    0x7b9: v7b9(0x1) = CONST 
    0x7bb: v7bb(0x1) = CONST 
    0x7bd: v7bd(0xa0) = CONST 
    0x7bf: v7bf(0x10000000000000000000000000000000000000000) = SHL v7bd(0xa0), v7bb(0x1)
    0x7c0: v7c0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7bf(0x10000000000000000000000000000000000000000), v7b9(0x1)
    0x7c1: v7c1 = AND v7c0(0xffffffffffffffffffffffffffffffffffffffff), v2d5
    0x7c2: v7c2(0x1) = CONST 
    0x7c4: v7c4(0x1) = CONST 
    0x7c6: v7c6(0xa0) = CONST 
    0x7c8: v7c8(0x10000000000000000000000000000000000000000) = SHL v7c6(0xa0), v7c4(0x1)
    0x7c9: v7c9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7c8(0x10000000000000000000000000000000000000000), v7c2(0x1)
    0x7ca: v7ca = AND v7c9(0xffffffffffffffffffffffffffffffffffffffff), v7c1
    0x7cc: MSTORE v7b7, v7ca
    0x7cd: v7cd(0x20) = CONST 
    0x7cf: v7cf = ADD v7cd(0x20), v7b7
    0x7d6: v7d6(0x0) = CONST 
    0x7d8: v7d8(0x40) = CONST 
    0x7da: v7da = MLOAD v7d8(0x40)
    0x7dd: v7dd = SUB v7cf, v7da
    0x7e1: v7e1 = EXTCODESIZE v771
    0x7e2: v7e2 = ISZERO v7e1
    0x7e4: v7e4 = ISZERO v7e2
    0x7e5: v7e5(0x7ed) = CONST 
    0x7e8: JUMPI v7e5(0x7ed), v7e4

    Begin block 0x7e9
    prev=[0x783], succ=[]
    =================================
    0x7e9: v7e9(0x0) = CONST 
    0x7ec: REVERT v7e9(0x0), v7e9(0x0)

    Begin block 0x7ed
    prev=[0x783], succ=[0x7f8, 0x801]
    =================================
    0x7ef: v7ef = GAS 
    0x7f0: v7f0 = STATICCALL v7ef, v771, v7da, v7dd, v7da, v7d6(0x0)
    0x7f1: v7f1 = ISZERO v7f0
    0x7f3: v7f3 = ISZERO v7f1
    0x7f4: v7f4(0x801) = CONST 
    0x7f7: JUMPI v7f4(0x801), v7f3

    Begin block 0x7f8
    prev=[0x7ed], succ=[]
    =================================
    0x7f8: v7f8 = RETURNDATASIZE 
    0x7f9: v7f9(0x0) = CONST 
    0x7fc: RETURNDATACOPY v7f9(0x0), v7f9(0x0), v7f8
    0x7fd: v7fd = RETURNDATASIZE 
    0x7fe: v7fe(0x0) = CONST 
    0x800: REVERT v7fe(0x0), v7fd

    Begin block 0x801
    prev=[0x7ed], succ=[0x826, 0x82a]
    =================================
    0x806: v806(0x40) = CONST 
    0x808: v808 = MLOAD v806(0x40)
    0x809: v809 = RETURNDATASIZE 
    0x80a: v80a(0x0) = CONST 
    0x80d: RETURNDATACOPY v808, v80a(0x0), v809
    0x80e: v80e(0x1f) = CONST 
    0x810: v810 = RETURNDATASIZE 
    0x813: v813 = ADD v810, v80e(0x1f)
    0x814: v814(0x1f) = CONST 
    0x816: v816(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v814(0x1f)
    0x817: v817 = AND v816(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0), v813
    0x819: v819 = ADD v808, v817
    0x81a: v81a(0x40) = CONST 
    0x81e: MSTORE v81a(0x40), v819
    0x820: v820 = LT v810, v81a(0x40)
    0x821: v821 = ISZERO v820
    0x822: v822(0x82a) = CONST 
    0x825: JUMPI v822(0x82a), v821

    Begin block 0x826
    prev=[0x801], succ=[]
    =================================
    0x826: v826(0x0) = CONST 
    0x829: REVERT v826(0x0), v826(0x0)

    Begin block 0x82a
    prev=[0x801], succ=[0x846, 0x84a]
    =================================
    0x82c: v82c = ADD v808, v810
    0x830: v830 = MLOAD v808
    0x831: v831(0x40) = CONST 
    0x833: v833 = MLOAD v831(0x40)
    0x839: v839(0x100000000) = CONST 
    0x840: v840 = GT v830, v839(0x100000000)
    0x841: v841 = ISZERO v840
    0x842: v842(0x84a) = CONST 
    0x845: JUMPI v842(0x84a), v841

    Begin block 0x846
    prev=[0x82a], succ=[]
    =================================
    0x846: v846(0x0) = CONST 
    0x849: REVERT v846(0x0), v846(0x0)

    Begin block 0x84a
    prev=[0x82a], succ=[0x85b, 0x85f]
    =================================
    0x84d: v84d = ADD v808, v830
    0x84f: v84f(0x20) = CONST 
    0x852: v852 = ADD v84d, v84f(0x20)
    0x855: v855 = GT v852, v82c
    0x856: v856 = ISZERO v855
    0x857: v857(0x85f) = CONST 
    0x85a: JUMPI v857(0x85f), v856

    Begin block 0x85b
    prev=[0x84a], succ=[]
    =================================
    0x85b: v85b(0x0) = CONST 
    0x85e: REVERT v85b(0x0), v85b(0x0)

    Begin block 0x85f
    prev=[0x84a], succ=[0x878, 0x87c]
    =================================
    0x861: v861 = MLOAD v84d
    0x863: v863(0x20) = CONST 
    0x866: v866 = MUL v861, v863(0x20)
    0x868: v868 = ADD v852, v866
    0x869: v869 = GT v868, v82c
    0x86a: v86a(0x100000000) = CONST 
    0x871: v871 = GT v861, v86a(0x100000000)
    0x872: v872 = OR v871, v869
    0x873: v873 = ISZERO v872
    0x874: v874(0x87c) = CONST 
    0x877: JUMPI v874(0x87c), v873

    Begin block 0x878
    prev=[0x85f], succ=[]
    =================================
    0x878: v878(0x0) = CONST 
    0x87b: REVERT v878(0x0), v878(0x0)

    Begin block 0x87c
    prev=[0x85f], succ=[0x891]
    =================================
    0x87e: MSTORE v833, v861
    0x881: v881 = MLOAD v84d
    0x882: v882(0x20) = CONST 
    0x886: v886 = ADD v882(0x20), v833
    0x889: v889 = ADD v882(0x20), v84d
    0x88b: v88b = MUL v882(0x20), v881
    0x88f: v88f(0x0) = CONST 
    0x5f58: v5f58(0x891) = CONST 
    0x5f78: JUMP v5f58(0x891)

    Begin block 0x891
    prev=[0x87c, 0x89a], succ=[0x89a, 0x8a9]
    =================================
    0x891_0x0: v891_0 = PHI v88f(0x0), v8a4
    0x894: v894 = LT v891_0, v88b
    0x895: v895 = ISZERO v894
    0x896: v896(0x8a9) = CONST 
    0x899: JUMPI v896(0x8a9), v895

    Begin block 0x89a
    prev=[0x891], succ=[0x891]
    =================================
    0x89a_0x0: v89a_0 = PHI v88f(0x0), v8a4
    0x89c: v89c = ADD v89a_0, v889
    0x89d: v89d = MLOAD v89c
    0x8a0: v8a0 = ADD v89a_0, v886
    0x8a1: MSTORE v8a0, v89d
    0x8a2: v8a2(0x20) = CONST 
    0x8a4: v8a4 = ADD v8a2(0x20), v89a_0
    0x8a5: v8a5(0x891) = CONST 
    0x8a8: JUMP v8a5(0x891)

    Begin block 0x8a9
    prev=[0x891], succ=[0x8d7, 0xaee]
    =================================
    0x8b1: v8b1 = ADD v88b, v886
    0x8b2: v8b2(0x40) = CONST 
    0x8b4: MSTORE v8b2(0x40), v8b1
    0x8b6: v8b6(0x20) = CONST 
    0x8b8: v8b8 = ADD v8b6(0x20), v808
    0x8b9: v8b9 = MLOAD v8b8
    0x8ba: v8ba(0x2) = CONST 
    0x8bc: v8bc = SLOAD v8ba(0x2)
    0x8c3: v8c3(0x0) = CONST 
    0x8c6: v8c6(0x64) = CONST 
    0x8ca: v8ca = CALLVALUE 
    0x8cb: v8cb = MUL v8ca, v8bc
    0x8ce: v8ce = DIV v8cb, v8c6(0x64)
    0x8d2: v8d2 = ISZERO v8b9
    0x8d3: v8d3(0xaee) = CONST 
    0x8d6: JUMPI v8d3(0xaee), v8d2

    Begin block 0x8d7
    prev=[0x8a9], succ=[0x92b]
    =================================
    0x8d7: v8d7(0x40) = CONST 
    0x8da: v8da = MLOAD v8d7(0x40)
    0x8dd: MSTORE v8da, v8d7(0x40)
    0x8df: v8df = MLOAD v833
    0x8e2: v8e2 = ADD v8da, v8d7(0x40)
    0x8e6: MSTORE v8e2, v8df
    0x8e8: v8e8 = MLOAD v833
    0x8eb: v8eb = SELFBALANCE 
    0x8ed: v8ed = CALLER 
    0x8ef: v8ef(0xc8b770befc674349c8901843775a68ec04844613fbeeae686d22cae39754e147) = CONST 
    0x916: v916(0x20) = CONST 
    0x91a: v91a = ADD v8da, v916(0x20)
    0x91c: v91c(0x60) = CONST 
    0x91f: v91f = ADD v8da, v91c(0x60)
    0x923: v923 = ADD v833, v916(0x20)
    0x925: v925 = MUL v8e8, v916(0x20)
    0x929: v929(0x0) = CONST 
    0x6958: v6958(0x92b) = CONST 
    0x6978: JUMP v6958(0x92b)

    Begin block 0x92b
    prev=[0x8d7, 0x934], succ=[0x934, 0x943]
    =================================
    0x92b_0x0: v92b_0 = PHI v929(0x0), v93e
    0x92e: v92e = LT v92b_0, v925
    0x92f: v92f = ISZERO v92e
    0x930: v930(0x943) = CONST 
    0x933: JUMPI v930(0x943), v92f

    Begin block 0x934
    prev=[0x92b], succ=[0x92b]
    =================================
    0x934_0x0: v934_0 = PHI v929(0x0), v93e
    0x936: v936 = ADD v934_0, v923
    0x937: v937 = MLOAD v936
    0x93a: v93a = ADD v934_0, v91f
    0x93b: MSTORE v93a, v937
    0x93c: v93c(0x20) = CONST 
    0x93e: v93e = ADD v93c(0x20), v934_0
    0x93f: v93f(0x92b) = CONST 
    0x942: JUMP v93f(0x92b)

    Begin block 0x943
    prev=[0x92b], succ=[0x983, 0x984]
    =================================
    0x94b: v94b = ADD v925, v91f
    0x94e: v94e = SUB v94b, v8da
    0x951: MSTORE v91a, v94e
    0x954: v954(0x8) = CONST 
    0x957: MSTORE v94b, v954(0x8)
    0x958: v958(0x596f7520574f4e21) = CONST 
    0x961: v961(0xc0) = CONST 
    0x963: v963(0x596f7520574f4e21000000000000000000000000000000000000000000000000) = SHL v961(0xc0), v958(0x596f7520574f4e21)
    0x964: v964(0x20) = CONST 
    0x967: v967 = ADD v94b, v964(0x20)
    0x968: MSTORE v967, v963(0x596f7520574f4e21000000000000000000000000000000000000000000000000)
    0x969: v969(0x40) = CONST 
    0x96c: v96c = MLOAD v969(0x40)
    0x970: v970 = SUB v94b, v96c
    0x971: v971 = ADD v970, v969(0x40)
    0x974: LOG2 v96c, v971, v8ef(0xc8b770befc674349c8901843775a68ec04844613fbeeae686d22cae39754e147), v8ed
    0x975: v975(0x0) = CONST 
    0x977: v977(0x64) = CONST 
    0x979: v979(0x3) = CONST 
    0x97b: v97b = SLOAD v979(0x3)
    0x97d: v97d = MUL v8eb, v97b
    0x97f: v97f(0x984) = CONST 
    0x982: JUMPI v97f(0x984), v977(0x64)

    Begin block 0x983
    prev=[0x943], succ=[]
    =================================
    0x983: THROW 

    Begin block 0x984
    prev=[0x943], succ=[0x9ba, 0xa06]
    =================================
    0x985: v985(0x2) = CONST 
    0x987: v987 = SLOAD v985(0x2)
    0x988: v988(0x40) = CONST 
    0x98a: v98a = MLOAD v988(0x40)
    0x98e: v98e = DIV v97d, v977(0x64)
    0x992: v992 = SUB v98e, v987
    0x994: v994(0x1) = CONST 
    0x996: v996(0x1) = CONST 
    0x998: v998(0xa0) = CONST 
    0x99a: v99a(0x10000000000000000000000000000000000000000) = SHL v998(0xa0), v996(0x1)
    0x99b: v99b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v99a(0x10000000000000000000000000000000000000000), v994(0x1)
    0x99d: v99d = AND v2d5, v99b(0xffffffffffffffffffffffffffffffffffffffff)
    0x9a0: v9a0 = ISZERO v992
    0x9a1: v9a1(0x8fc) = CONST 
    0x9a4: v9a4 = MUL v9a1(0x8fc), v9a0
    0x9a8: v9a8(0x0) = CONST 
    0x9b0: v9b0 = CALL v9a4, v99d, v992, v98a, v9a8(0x0), v98a, v9a8(0x0)
    0x9b6: v9b6(0xa06) = CONST 
    0x9b9: JUMPI v9b6(0xa06), v9b0

    Begin block 0x9ba
    prev=[0x984], succ=[]
    =================================
    0x9ba: v9ba(0x40) = CONST 
    0x9bd: v9bd = MLOAD v9ba(0x40)
    0x9be: v9be(0x461bcd) = CONST 
    0x9c2: v9c2(0xe5) = CONST 
    0x9c4: v9c4(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL v9c2(0xe5), v9be(0x461bcd)
    0x9c6: MSTORE v9bd, v9c4(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x9c7: v9c7(0x20) = CONST 
    0x9c9: v9c9(0x4) = CONST 
    0x9cc: v9cc = ADD v9bd, v9c9(0x4)
    0x9cd: MSTORE v9cc, v9c7(0x20)
    0x9ce: v9ce(0x1e) = CONST 
    0x9d0: v9d0(0x24) = CONST 
    0x9d3: v9d3 = ADD v9bd, v9d0(0x24)
    0x9d4: MSTORE v9d3, v9ce(0x1e)
    0x9d5: v9d5(0x4572726f72205768696c6520457865637574696e67205061796d656e742e0000) = CONST 
    0x9f6: v9f6(0x44) = CONST 
    0x9f9: v9f9 = ADD v9bd, v9f6(0x44)
    0x9fa: MSTORE v9f9, v9d5(0x4572726f72205768696c6520457865637574696e67205061796d656e742e0000)
    0x9fc: v9fc = MLOAD v9ba(0x40)
    0xa00: va00 = SUB v9bd, v9fc
    0xa01: va01(0x64) = CONST 
    0xa03: va03 = ADD va01(0x64), va00
    0xa05: REVERT v9fc, va03

    Begin block 0xa06
    prev=[0x984], succ=[0xa64, 0xa65]
    =================================
    0xa07: va07(0x7) = CONST 
    0xa0a: va0a = SLOAD va07(0x7)
    0xa0c: va0c = ADD v992, va0a
    0xa0e: SSTORE va07(0x7), va0c
    0xa0f: va0f(0xd) = CONST 
    0xa12: va12 = SLOAD va0f(0xd)
    0xa13: va13(0x1) = CONST 
    0xa16: va16 = ADD va12, va13(0x1)
    0xa18: SSTORE va0f(0xd), va16
    0xa19: va19(0x0) = CONST 
    0xa1d: MSTORE va19(0x0), va0f(0xd)
    0xa1e: va1e(0xd7b6990105719101dabeb77144f2a3385c8033acd3af97e9423a695e81ad1eb5) = CONST 
    0xa3f: va3f = ADD va1e(0xd7b6990105719101dabeb77144f2a3385c8033acd3af97e9423a695e81ad1eb5), va12
    0xa41: va41 = SLOAD va3f
    0xa42: va42(0x1) = CONST 
    0xa44: va44(0x1) = CONST 
    0xa46: va46(0xa0) = CONST 
    0xa48: va48(0x10000000000000000000000000000000000000000) = SHL va46(0xa0), va44(0x1)
    0xa49: va49(0xffffffffffffffffffffffffffffffffffffffff) = SUB va48(0x10000000000000000000000000000000000000000), va42(0x1)
    0xa4a: va4a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT va49(0xffffffffffffffffffffffffffffffffffffffff)
    0xa4b: va4b = AND va4a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), va41
    0xa4c: va4c(0x1) = CONST 
    0xa4e: va4e(0x1) = CONST 
    0xa50: va50(0xa0) = CONST 
    0xa52: va52(0x10000000000000000000000000000000000000000) = SHL va50(0xa0), va4e(0x1)
    0xa53: va53(0xffffffffffffffffffffffffffffffffffffffff) = SUB va52(0x10000000000000000000000000000000000000000), va4c(0x1)
    0xa55: va55 = AND v2d5, va53(0xffffffffffffffffffffffffffffffffffffffff)
    0xa56: va56 = OR va55, va4b
    0xa58: SSTORE va3f, va56
    0xa5a: va5a = MLOAD v336
    0xa5b: va5b(0xe) = CONST 
    0xa60: va60(0xa65) = CONST 
    0xa63: JUMPI va60(0xa65), va5a

    Begin block 0xa64
    prev=[0xa06], succ=[]
    =================================
    0xa64: THROW 

    Begin block 0xa65
    prev=[0xa06], succ=[0xc30]
    =================================
    0xa66: va66(0x20) = CONST 
    0xa6a: va6a = MUL va66(0x20), va19(0x0)
    0xa6e: va6e = ADD va6a, v336
    0xa70: va70 = ADD va66(0x20), va6e
    0xa71: va71 = MLOAD va70
    0xa73: va73 = SLOAD va5b(0xe)
    0xa74: va74(0x1) = CONST 
    0xa78: va78 = ADD va74(0x1), va73
    0xa7a: SSTORE va5b(0xe), va78
    0xa7b: va7b(0x0) = CONST 
    0xa7f: MSTORE va7b(0x0), va5b(0xe)
    0xa82: va82 = SHA3 va7b(0x0), va66(0x20)
    0xa83: va83 = ADD va82, va73
    0xa84: SSTORE va83, va71
    0xa85: va85(0xf) = CONST 
    0xa88: va88 = SLOAD va85(0xf)
    0xa8b: va8b = ADD va74(0x1), va88
    0xa8e: SSTORE va85(0xf), va8b
    0xa8f: va8f(0x8d1108e10bcb7c27dddfc02ed9d693a074039d026cf4ea4240b40f7d581ac802) = CONST 
    0xab0: vab0 = ADD va8f(0x8d1108e10bcb7c27dddfc02ed9d693a074039d026cf4ea4240b40f7d581ac802), va88
    0xab4: SSTORE vab0, v992
    0xab5: vab5(0x10) = CONST 
    0xab8: vab8 = SLOAD vab5(0x10)
    0xabb: vabb = ADD vab8, va74(0x1)
    0xabd: SSTORE vab5(0x10), vabb
    0xabf: MSTORE va7b(0x0), vab5(0x10)
    0xac0: vac0 = TIMESTAMP 
    0xac1: vac1(0x1b6847dc741a1b0cd08d278845f9d819d87b734759afb55fe2de5cb82a9ae672) = CONST 
    0xae4: vae4 = ADD vab8, vac1(0x1b6847dc741a1b0cd08d278845f9d819d87b734759afb55fe2de5cb82a9ae672)
    0xae5: SSTORE vae4, vac0
    0xae7: vae7(0xc30) = CONST 
    0xaed: JUMP vae7(0xc30)

    Begin block 0xc30
    prev=[0xa65, 0xc04], succ=[0xc3c, 0xc3d]
    =================================
    0xc32: vc32(0x0) = CONST 
    0xc35: vc35 = MLOAD v336
    0xc37: vc37 = LT vc32(0x0), vc35
    0xc38: vc38(0xc3d) = CONST 
    0xc3b: JUMPI vc38(0xc3d), vc37

    Begin block 0xc3c
    prev=[0xc30], succ=[]
    =================================
    0xc3c: THROW 

    Begin block 0xc3d
    prev=[0xc30], succ=[0xc62, 0xc63]
    =================================
    0xc3e: vc3e(0x20) = CONST 
    0xc40: vc40 = MUL vc3e(0x20), vc32(0x0)
    0xc41: vc41(0x20) = CONST 
    0xc43: vc43 = ADD vc41(0x20), vc40
    0xc44: vc44 = ADD vc43, v336
    0xc45: vc45 = MLOAD vc44
    0xc46: vc46(0x8) = CONST 
    0xc48: vc48(0x0) = CONST 
    0xc4c: vc4c = SLOAD vc46(0x8)
    0xc4d: vc4d = ADD vc4c, vc45
    0xc53: SSTORE vc46(0x8), vc4d
    0xc55: vc55(0x0) = CONST 
    0xc58: vc58(0x0) = CONST 
    0xc5b: vc5b = MLOAD v336
    0xc5d: vc5d = LT vc58(0x0), vc5b
    0xc5e: vc5e(0xc63) = CONST 
    0xc61: JUMPI vc5e(0xc63), vc5d

    Begin block 0xc62
    prev=[0xc3d], succ=[]
    =================================
    0xc62: THROW 

    Begin block 0xc63
    prev=[0xc3d], succ=[0xc7f, 0xc80]
    =================================
    0xc64: vc64(0x20) = CONST 
    0xc66: vc66 = MUL vc64(0x20), vc58(0x0)
    0xc67: vc67(0x20) = CONST 
    0xc69: vc69 = ADD vc67(0x20), vc66
    0xc6a: vc6a = ADD vc69, v336
    0xc6b: vc6b = MLOAD vc6a
    0xc6c: vc6c(0x5) = CONST 
    0xc6e: vc6e = SLOAD vc6c(0x5)
    0xc6f: vc6f = MUL vc6e, vc6b
    0xc72: vc72(0x0) = CONST 
    0xc75: vc75(0x0) = CONST 
    0xc78: vc78 = MLOAD v336
    0xc7a: vc7a = LT vc75(0x0), vc78
    0xc7b: vc7b(0xc80) = CONST 
    0xc7e: JUMPI vc7b(0xc80), vc7a

    Begin block 0xc7f
    prev=[0xc63], succ=[]
    =================================
    0xc7f: THROW 

    Begin block 0xc80
    prev=[0xc63], succ=[0xc97, 0xcd5]
    =================================
    0xc81: vc81(0x20) = CONST 
    0xc83: vc83 = MUL vc81(0x20), vc75(0x0)
    0xc84: vc84(0x20) = CONST 
    0xc86: vc86 = ADD vc84(0x20), vc83
    0xc87: vc87 = ADD vc86, v336
    0xc88: vc88 = MLOAD vc87
    0xc89: vc89(0x4) = CONST 
    0xc8b: vc8b = SLOAD vc89(0x4)
    0xc8c: vc8c = MUL vc8b, vc88
    0xc90: vc90 = CALLVALUE 
    0xc91: vc91 = LT vc90, vc6f
    0xc92: vc92 = ISZERO vc91
    0xc93: vc93(0xcd5) = CONST 
    0xc96: JUMPI vc93(0xcd5), vc92

    Begin block 0xc97
    prev=[0xc80], succ=[]
    =================================
    0xc97: vc97(0x40) = CONST 
    0xc9a: vc9a = MLOAD vc97(0x40)
    0xc9b: vc9b(0x461bcd) = CONST 
    0xc9f: vc9f(0xe5) = CONST 
    0xca1: vca1(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL vc9f(0xe5), vc9b(0x461bcd)
    0xca3: MSTORE vc9a, vca1(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xca4: vca4(0x20) = CONST 
    0xca6: vca6(0x4) = CONST 
    0xca9: vca9 = ADD vc9a, vca6(0x4)
    0xcaa: MSTORE vca9, vca4(0x20)
    0xcab: vcab(0xf) = CONST 
    0xcad: vcad(0x24) = CONST 
    0xcb0: vcb0 = ADD vc9a, vcad(0x24)
    0xcb1: MSTORE vcb0, vcab(0xf)
    0xcb2: vcb2(0x2737ba1032b737bab3b41022aa2417) = CONST 
    0xcc2: vcc2(0x89) = CONST 
    0xcc4: vcc4(0x4e6f7420656e6f756768204554482e0000000000000000000000000000000000) = SHL vcc2(0x89), vcb2(0x2737ba1032b737bab3b41022aa2417)
    0xcc5: vcc5(0x44) = CONST 
    0xcc8: vcc8 = ADD vc9a, vcc5(0x44)
    0xcc9: MSTORE vcc8, vcc4(0x4e6f7420656e6f756768204554482e0000000000000000000000000000000000)
    0xccb: vccb = MLOAD vc97(0x40)
    0xccf: vccf = SUB vc9a, vccb
    0xcd0: vcd0(0x64) = CONST 
    0xcd2: vcd2 = ADD vcd0(0x64), vccf
    0xcd4: REVERT vccb, vcd2

    Begin block 0xcd5
    prev=[0xc80], succ=[0xd16, 0xd1a]
    =================================
    0xcd6: vcd6(0x0) = CONST 
    0xcd9: vcd9 = SLOAD vcd6(0x0)
    0xcda: vcda(0x40) = CONST 
    0xcdd: vcdd = MLOAD vcda(0x40)
    0xcde: vcde(0x519d893) = CONST 
    0xce3: vce3(0xe5) = CONST 
    0xce5: vce5(0xa33b126000000000000000000000000000000000000000000000000000000000) = SHL vce3(0xe5), vcde(0x519d893)
    0xce7: MSTORE vcdd, vce5(0xa33b126000000000000000000000000000000000000000000000000000000000)
    0xce9: vce9 = MLOAD vcda(0x40)
    0xcea: vcea(0x1) = CONST 
    0xcec: vcec(0x1) = CONST 
    0xcee: vcee(0xa0) = CONST 
    0xcf0: vcf0(0x10000000000000000000000000000000000000000) = SHL vcee(0xa0), vcec(0x1)
    0xcf1: vcf1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcf0(0x10000000000000000000000000000000000000000), vcea(0x1)
    0xcf4: vcf4 = AND vcd9, vcf1(0xffffffffffffffffffffffffffffffffffffffff)
    0xcf6: vcf6(0xa33b1260) = CONST 
    0xcfe: vcfe(0x4) = CONST 
    0xd02: vd02 = ADD vcdd, vcfe(0x4)
    0xd08: vd08 = SUB vcdd, vce9
    0xd09: vd09 = ADD vd08, vcfe(0x4)
    0xd0e: vd0e = EXTCODESIZE vcf4
    0xd0f: vd0f = ISZERO vd0e
    0xd11: vd11 = ISZERO vd0f
    0xd12: vd12(0xd1a) = CONST 
    0xd15: JUMPI vd12(0xd1a), vd11

    Begin block 0xd16
    prev=[0xcd5], succ=[]
    =================================
    0xd16: vd16(0x0) = CONST 
    0xd19: REVERT vd16(0x0), vd16(0x0)

    Begin block 0xd1a
    prev=[0xcd5], succ=[0xd25, 0xd2e]
    =================================
    0xd1c: vd1c = GAS 
    0xd1d: vd1d = CALL vd1c, vcf4, v8ce, vce9, vd09, vce9, vcd6(0x0)
    0xd1e: vd1e = ISZERO vd1d
    0xd20: vd20 = ISZERO vd1e
    0xd21: vd21(0xd2e) = CONST 
    0xd24: JUMPI vd21(0xd2e), vd20

    Begin block 0xd25
    prev=[0xd1a], succ=[]
    =================================
    0xd25: vd25 = RETURNDATASIZE 
    0xd26: vd26(0x0) = CONST 
    0xd29: RETURNDATACOPY vd26(0x0), vd26(0x0), vd25
    0xd2a: vd2a = RETURNDATASIZE 
    0xd2b: vd2b(0x0) = CONST 
    0xd2d: REVERT vd2b(0x0), vd2a

    Begin block 0xd2e
    prev=[0xd1a], succ=[0x17482]
    =================================
    0xd31: vd31(0x6) = CONST 
    0xd34: vd34 = SLOAD vd31(0x6)
    0xd37: vd37 = ADD v8ce, vd34
    0xd3a: SSTORE vd31(0x6), vd37
    0xd48: JUMP v2b5(0x17482)

    Begin block 0x17482
    prev=[0xd2e], succ=[]
    =================================
    0x17483: v17483(0x40) = CONST 
    0x17486: v17486 = MLOAD v17483(0x40)
    0x17489: MSTORE v17486, vc8c
    0x1748a: v1748a = MLOAD v17483(0x40)
    0x1748e: v1748e = SUB v17486, v1748a
    0x1748f: v1748f(0x20) = CONST 
    0x17491: v17491 = ADD v1748f(0x20), v1748e
    0x17493: RETURN v1748a, v17491

    Begin block 0xaee
    prev=[0x8a9], succ=[0xb44, 0xb45]
    =================================
    0xaef: vaef(0x11) = CONST 
    0xaf2: vaf2 = SLOAD vaef(0x11)
    0xaf3: vaf3(0x1) = CONST 
    0xaf6: vaf6 = ADD vaf2, vaf3(0x1)
    0xaf8: SSTORE vaef(0x11), vaf6
    0xaf9: vaf9(0x0) = CONST 
    0xafd: MSTORE vaf9(0x0), vaef(0x11)
    0xafe: vafe(0x31ecc21a745e3968a04e9570e4425bc18fa8019c68028196b546d1669c200c68) = CONST 
    0xb1f: vb1f = ADD vafe(0x31ecc21a745e3968a04e9570e4425bc18fa8019c68028196b546d1669c200c68), vaf2
    0xb21: vb21 = SLOAD vb1f
    0xb22: vb22(0x1) = CONST 
    0xb24: vb24(0x1) = CONST 
    0xb26: vb26(0xa0) = CONST 
    0xb28: vb28(0x10000000000000000000000000000000000000000) = SHL vb26(0xa0), vb24(0x1)
    0xb29: vb29(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb28(0x10000000000000000000000000000000000000000), vb22(0x1)
    0xb2a: vb2a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb29(0xffffffffffffffffffffffffffffffffffffffff)
    0xb2b: vb2b = AND vb2a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb21
    0xb2c: vb2c(0x1) = CONST 
    0xb2e: vb2e(0x1) = CONST 
    0xb30: vb30(0xa0) = CONST 
    0xb32: vb32(0x10000000000000000000000000000000000000000) = SHL vb30(0xa0), vb2e(0x1)
    0xb33: vb33(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb32(0x10000000000000000000000000000000000000000), vb2c(0x1)
    0xb35: vb35 = AND v2d5, vb33(0xffffffffffffffffffffffffffffffffffffffff)
    0xb36: vb36 = OR vb35, vb2b
    0xb38: SSTORE vb1f, vb36
    0xb3a: vb3a = MLOAD v336
    0xb3b: vb3b(0x12) = CONST 
    0xb40: vb40(0xb45) = CONST 
    0xb43: JUMPI vb40(0xb45), vb3a

    Begin block 0xb44
    prev=[0xaee], succ=[]
    =================================
    0xb44: THROW 

    Begin block 0xb45
    prev=[0xaee], succ=[0xbec]
    =================================
    0xb46: vb46(0x20) = CONST 
    0xb4a: vb4a = MUL vb46(0x20), vaf9(0x0)
    0xb4e: vb4e = ADD vb4a, v336
    0xb50: vb50 = ADD vb46(0x20), vb4e
    0xb51: vb51 = MLOAD vb50
    0xb53: vb53 = SLOAD vb3b(0x12)
    0xb54: vb54(0x1) = CONST 
    0xb58: vb58 = ADD vb54(0x1), vb53
    0xb5a: SSTORE vb3b(0x12), vb58
    0xb5b: vb5b(0x0) = CONST 
    0xb5f: MSTORE vb5b(0x0), vb3b(0x12)
    0xb62: vb62 = SHA3 vb5b(0x0), vb46(0x20)
    0xb65: vb65 = ADD vb53, vb62
    0xb69: SSTORE vb65, vb51
    0xb6a: vb6a(0x13) = CONST 
    0xb6d: vb6d = SLOAD vb6a(0x13)
    0xb70: vb70 = ADD vb6d, vb54(0x1)
    0xb72: SSTORE vb6a(0x13), vb70
    0xb74: MSTORE vb5b(0x0), vb6a(0x13)
    0xb75: vb75 = TIMESTAMP 
    0xb76: vb76(0x66de8ffda797e3de9c05e8fc57b3bf0ec28a930d40b0d285d93c06501cf6a090) = CONST 
    0xb99: vb99 = ADD vb6d, vb76(0x66de8ffda797e3de9c05e8fc57b3bf0ec28a930d40b0d285d93c06501cf6a090)
    0xb9a: SSTORE vb99, vb75
    0xb9b: vb9b(0x40) = CONST 
    0xb9e: vb9e = MLOAD vb9b(0x40)
    0xba1: MSTORE vb9e, vb9b(0x40)
    0xba3: vba3 = MLOAD v833
    0xba6: vba6 = ADD vb9e, vb9b(0x40)
    0xbaa: MSTORE vba6, vba3
    0xbac: vbac = MLOAD v833
    0xbad: vbad = CALLER 
    0xbaf: vbaf(0xc8b770befc674349c8901843775a68ec04844613fbeeae686d22cae39754e147) = CONST 
    0xbd8: vbd8 = ADD vb46(0x20), vb9e
    0xbda: vbda(0x60) = CONST 
    0xbdd: vbdd = ADD vb9e, vbda(0x60)
    0xbe1: vbe1 = ADD vb46(0x20), v833
    0xbe4: vbe4 = MUL vb46(0x20), vbac
    0x7358: v7358(0xbec) = CONST 
    0x7378: JUMP v7358(0xbec)

    Begin block 0xbec
    prev=[0xb45, 0xbf5], succ=[0xbf5, 0xc04]
    =================================
    0xbec_0x0: vbec_0 = PHI vb5b(0x0), vbff
    0xbef: vbef = LT vbec_0, vbe4
    0xbf0: vbf0 = ISZERO vbef
    0xbf1: vbf1(0xc04) = CONST 
    0xbf4: JUMPI vbf1(0xc04), vbf0

    Begin block 0xbf5
    prev=[0xbec], succ=[0xbec]
    =================================
    0xbf5_0x0: vbf5_0 = PHI vb5b(0x0), vbff
    0xbf7: vbf7 = ADD vbf5_0, vbe1
    0xbf8: vbf8 = MLOAD vbf7
    0xbfb: vbfb = ADD vbf5_0, vbdd
    0xbfc: MSTORE vbfb, vbf8
    0xbfd: vbfd(0x20) = CONST 
    0xbff: vbff = ADD vbfd(0x20), vbf5_0
    0xc00: vc00(0xbec) = CONST 
    0xc03: JUMP vc00(0xbec)

    Begin block 0xc04
    prev=[0xbec], succ=[0xc30]
    =================================
    0xc0b: vc0b = ADD vbe4, vbdd
    0xc0e: vc0e = SUB vc0b, vb9e
    0xc10: MSTORE vbd8, vc0e
    0xc11: vc11(0x36) = CONST 
    0xc14: MSTORE vc0b, vc11(0x36)
    0xc15: vc15(0x20) = CONST 
    0xc17: vc17 = ADD vc15(0x20), vc0b
    0xc19: vc19(0x1199) = CONST 
    0xc1c: vc1c(0x36) = CONST 
    0xc1f: CODECOPY vc17, vc19(0x1199), vc1c(0x36)
    0xc20: vc20(0x40) = CONST 
    0xc22: vc22 = ADD vc20(0x40), vc17
    0xc28: vc28(0x40) = CONST 
    0xc2a: vc2a = MLOAD vc28(0x40)
    0xc2d: vc2d = SUB vc22, vc2a
    0xc2f: LOG2 vc2a, vc2d, vbaf(0xc8b770befc674349c8901843775a68ec04844613fbeeae686d22cae39754e147), vbad
    0x7d58: v7d58(0xc30) = CONST 
    0x7d78: JUMP v7d58(0xc30)

}

function lost(uint256)() public {
    Begin block 0x367
    prev=[], succ=[0x36f, 0x373]
    =================================
    0x368: v368 = CALLVALUE 
    0x36a: v36a = ISZERO v368
    0x36b: v36b(0x373) = CONST 
    0x36e: JUMPI v36b(0x373), v36a

    Begin block 0x36f
    prev=[0x367], succ=[]
    =================================
    0x36f: v36f(0x0) = CONST 
    0x372: REVERT v36f(0x0), v36f(0x0)

    Begin block 0x373
    prev=[0x367], succ=[0x386, 0x38a]
    =================================
    0x375: v375(0x174b3) = CONST 
    0x378: v378(0x4) = CONST 
    0x37b: v37b = CALLDATASIZE 
    0x37c: v37c = SUB v37b, v378(0x4)
    0x37d: v37d(0x20) = CONST 
    0x380: v380 = LT v37c, v37d(0x20)
    0x381: v381 = ISZERO v380
    0x382: v382(0x38a) = CONST 
    0x385: JUMPI v382(0x38a), v381

    Begin block 0x386
    prev=[0x373], succ=[]
    =================================
    0x386: v386(0x0) = CONST 
    0x389: REVERT v386(0x0), v386(0x0)

    Begin block 0x38a
    prev=[0x373], succ=[0xd49]
    =================================
    0x38c: v38c = CALLDATALOAD v378(0x4)
    0x38d: v38d(0xd49) = CONST 
    0x390: JUMP v38d(0xd49)

    Begin block 0xd49
    prev=[0x38a], succ=[0xd55, 0x17855]
    =================================
    0xd4a: vd4a(0x11) = CONST 
    0xd4e: vd4e = SLOAD vd4a(0x11)
    0xd50: vd50 = LT v38c, vd4e
    0xd51: vd51(0x17855) = CONST 
    0xd54: JUMPI vd51(0x17855), vd50

    Begin block 0xd55
    prev=[0xd49], succ=[]
    =================================
    0xd55: THROW 

    Begin block 0x17855
    prev=[0xd49], succ=[0x174b3]
    =================================
    0x17856: v17856(0x0) = CONST 
    0x1785a: MSTORE v17856(0x0), vd4a(0x11)
    0x1785b: v1785b(0x20) = CONST 
    0x1785f: v1785f = SHA3 v17856(0x0), v1785b(0x20)
    0x17860: v17860 = ADD v1785f, v38c
    0x17861: v17861 = SLOAD v17860
    0x17862: v17862(0x1) = CONST 
    0x17864: v17864(0x1) = CONST 
    0x17866: v17866(0xa0) = CONST 
    0x17868: v17868(0x10000000000000000000000000000000000000000) = SHL v17866(0xa0), v17864(0x1)
    0x17869: v17869(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17868(0x10000000000000000000000000000000000000000), v17862(0x1)
    0x1786a: v1786a = AND v17869(0xffffffffffffffffffffffffffffffffffffffff), v17861
    0x1786e: JUMP v375(0x174b3)

    Begin block 0x174b3
    prev=[0x17855], succ=[]
    =================================
    0x174b4: v174b4(0x40) = CONST 
    0x174b7: v174b7 = MLOAD v174b4(0x40)
    0x174b8: v174b8(0x1) = CONST 
    0x174ba: v174ba(0x1) = CONST 
    0x174bc: v174bc(0xa0) = CONST 
    0x174be: v174be(0x10000000000000000000000000000000000000000) = SHL v174bc(0xa0), v174ba(0x1)
    0x174bf: v174bf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v174be(0x10000000000000000000000000000000000000000), v174b8(0x1)
    0x174c2: v174c2 = AND v1786a, v174bf(0xffffffffffffffffffffffffffffffffffffffff)
    0x174c4: MSTORE v174b7, v174c2
    0x174c5: v174c5 = MLOAD v174b4(0x40)
    0x174c9: v174c9 = SUB v174b7, v174c5
    0x174ca: v174ca(0x20) = CONST 
    0x174cc: v174cc = ADD v174ca(0x20), v174c9
    0x174ce: RETURN v174c5, v174cc

}

function owner()() public {
    Begin block 0x391
    prev=[], succ=[0x399, 0x39d]
    =================================
    0x392: v392 = CALLVALUE 
    0x394: v394 = ISZERO v392
    0x395: v395(0x39d) = CONST 
    0x398: JUMPI v395(0x39d), v394

    Begin block 0x399
    prev=[0x391], succ=[]
    =================================
    0x399: v399(0x0) = CONST 
    0x39c: REVERT v399(0x0), v399(0x0)

    Begin block 0x39d
    prev=[0x391], succ=[0xd56]
    =================================
    0x39f: v39f(0x174ee) = CONST 
    0x3a2: v3a2(0xd56) = CONST 
    0x3a5: JUMP v3a2(0xd56)

    Begin block 0xd56
    prev=[0x39d], succ=[0x174ee]
    =================================
    0xd57: vd57(0x9) = CONST 
    0xd59: vd59 = SLOAD vd57(0x9)
    0xd5a: vd5a(0x1) = CONST 
    0xd5c: vd5c(0x1) = CONST 
    0xd5e: vd5e(0xa0) = CONST 
    0xd60: vd60(0x10000000000000000000000000000000000000000) = SHL vd5e(0xa0), vd5c(0x1)
    0xd61: vd61(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd60(0x10000000000000000000000000000000000000000), vd5a(0x1)
    0xd62: vd62 = AND vd61(0xffffffffffffffffffffffffffffffffffffffff), vd59
    0xd64: JUMP v39f(0x174ee)

    Begin block 0x174ee
    prev=[0xd56], succ=[]
    =================================
    0x174ef: v174ef(0x40) = CONST 
    0x174f2: v174f2 = MLOAD v174ef(0x40)
    0x174f3: v174f3(0x1) = CONST 
    0x174f5: v174f5(0x1) = CONST 
    0x174f7: v174f7(0xa0) = CONST 
    0x174f9: v174f9(0x10000000000000000000000000000000000000000) = SHL v174f7(0xa0), v174f5(0x1)
    0x174fa: v174fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v174f9(0x10000000000000000000000000000000000000000), v174f3(0x1)
    0x174fd: v174fd = AND vd62, v174fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x174ff: MSTORE v174f2, v174fd
    0x17500: v17500 = MLOAD v174ef(0x40)
    0x17504: v17504 = SUB v174f2, v17500
    0x17505: v17505(0x20) = CONST 
    0x17507: v17507 = ADD v17505(0x20), v17504
    0x17509: RETURN v17500, v17507

}

function ticketsSold()() public {
    Begin block 0x3a6
    prev=[], succ=[0x3ae, 0x3b2]
    =================================
    0x3a7: v3a7 = CALLVALUE 
    0x3a9: v3a9 = ISZERO v3a7
    0x3aa: v3aa(0x3b2) = CONST 
    0x3ad: JUMPI v3aa(0x3b2), v3a9

    Begin block 0x3ae
    prev=[0x3a6], succ=[]
    =================================
    0x3ae: v3ae(0x0) = CONST 
    0x3b1: REVERT v3ae(0x0), v3ae(0x0)

    Begin block 0x3b2
    prev=[0x3a6], succ=[0xd65]
    =================================
    0x3b4: v3b4(0x17529) = CONST 
    0x3b7: v3b7(0xd65) = CONST 
    0x3ba: JUMP v3b7(0xd65)

    Begin block 0xd65
    prev=[0x3b2], succ=[0x17529]
    =================================
    0xd66: vd66(0x8) = CONST 
    0xd68: vd68 = SLOAD vd66(0x8)
    0xd6a: JUMP v3b4(0x17529)

    Begin block 0x17529
    prev=[0xd65], succ=[]
    =================================
    0x1752a: v1752a(0x40) = CONST 
    0x1752d: v1752d = MLOAD v1752a(0x40)
    0x17530: MSTORE v1752d, vd68
    0x17531: v17531 = MLOAD v1752a(0x40)
    0x17535: v17535 = SUB v1752d, v17531
    0x17536: v17536(0x20) = CONST 
    0x17538: v17538 = ADD v17536(0x20), v17535
    0x1753a: RETURN v17531, v17538

}

function winnerETHAmount(uint256)() public {
    Begin block 0x3bb
    prev=[], succ=[0x3c3, 0x3c7]
    =================================
    0x3bc: v3bc = CALLVALUE 
    0x3be: v3be = ISZERO v3bc
    0x3bf: v3bf(0x3c7) = CONST 
    0x3c2: JUMPI v3bf(0x3c7), v3be

    Begin block 0x3c3
    prev=[0x3bb], succ=[]
    =================================
    0x3c3: v3c3(0x0) = CONST 
    0x3c6: REVERT v3c3(0x0), v3c3(0x0)

    Begin block 0x3c7
    prev=[0x3bb], succ=[0x3da, 0x3de]
    =================================
    0x3c9: v3c9(0x1755a) = CONST 
    0x3cc: v3cc(0x4) = CONST 
    0x3cf: v3cf = CALLDATASIZE 
    0x3d0: v3d0 = SUB v3cf, v3cc(0x4)
    0x3d1: v3d1(0x20) = CONST 
    0x3d4: v3d4 = LT v3d0, v3d1(0x20)
    0x3d5: v3d5 = ISZERO v3d4
    0x3d6: v3d6(0x3de) = CONST 
    0x3d9: JUMPI v3d6(0x3de), v3d5

    Begin block 0x3da
    prev=[0x3c7], succ=[]
    =================================
    0x3da: v3da(0x0) = CONST 
    0x3dd: REVERT v3da(0x0), v3da(0x0)

    Begin block 0x3de
    prev=[0x3c7], succ=[0xd6b]
    =================================
    0x3e0: v3e0 = CALLDATALOAD v3cc(0x4)
    0x3e1: v3e1(0xd6b) = CONST 
    0x3e4: JUMP v3e1(0xd6b)

    Begin block 0xd6b
    prev=[0x3de], succ=[0xd77, 0x1788e]
    =================================
    0xd6c: vd6c(0xf) = CONST 
    0xd70: vd70 = SLOAD vd6c(0xf)
    0xd72: vd72 = LT v3e0, vd70
    0xd73: vd73(0x1788e) = CONST 
    0xd76: JUMPI vd73(0x1788e), vd72

    Begin block 0xd77
    prev=[0xd6b], succ=[]
    =================================
    0xd77: THROW 

    Begin block 0x1788e
    prev=[0xd6b], succ=[0x1755a]
    =================================
    0x1788f: v1788f(0x0) = CONST 
    0x17893: MSTORE v1788f(0x0), vd6c(0xf)
    0x17894: v17894(0x20) = CONST 
    0x17898: v17898 = SHA3 v1788f(0x0), v17894(0x20)
    0x17899: v17899 = ADD v17898, v3e0
    0x1789a: v1789a = SLOAD v17899
    0x1789e: JUMP v3c9(0x1755a)

    Begin block 0x1755a
    prev=[0x1788e], succ=[]
    =================================
    0x1755b: v1755b(0x40) = CONST 
    0x1755e: v1755e = MLOAD v1755b(0x40)
    0x17561: MSTORE v1755e, v1789a
    0x17562: v17562 = MLOAD v1755b(0x40)
    0x17566: v17566 = SUB v1755e, v17562
    0x17567: v17567(0x20) = CONST 
    0x17569: v17569 = ADD v17567(0x20), v17566
    0x1756b: RETURN v17562, v17569

}

function systemNumber()() public {
    Begin block 0x3e5
    prev=[], succ=[0x3ed, 0x3f1]
    =================================
    0x3e6: v3e6 = CALLVALUE 
    0x3e8: v3e8 = ISZERO v3e6
    0x3e9: v3e9(0x3f1) = CONST 
    0x3ec: JUMPI v3e9(0x3f1), v3e8

    Begin block 0x3ed
    prev=[0x3e5], succ=[]
    =================================
    0x3ed: v3ed(0x0) = CONST 
    0x3f0: REVERT v3ed(0x0), v3ed(0x0)

    Begin block 0x3f1
    prev=[0x3e5], succ=[0xd78]
    =================================
    0x3f3: v3f3(0x1758b) = CONST 
    0x3f6: v3f6(0xd78) = CONST 
    0x3f9: JUMP v3f6(0xd78)

    Begin block 0xd78
    prev=[0x3f1], succ=[0x1758b]
    =================================
    0xd79: vd79(0xb) = CONST 
    0xd7b: vd7b = SLOAD vd79(0xb)
    0xd7d: JUMP v3f3(0x1758b)

    Begin block 0x1758b
    prev=[0xd78], succ=[]
    =================================
    0x1758c: v1758c(0x40) = CONST 
    0x1758f: v1758f = MLOAD v1758c(0x40)
    0x17592: MSTORE v1758f, vd7b
    0x17593: v17593 = MLOAD v1758c(0x40)
    0x17597: v17597 = SUB v1758f, v17593
    0x17598: v17598(0x20) = CONST 
    0x1759a: v1759a = ADD v17598(0x20), v17597
    0x1759c: RETURN v17593, v1759a

}

function 0xeeeeeeee() public {
    Begin block 0x3f7fe
    prev=[], succ=[]
    =================================
    0x18b: STOP 

}

function lostTimestamp(uint256)() public {
    Begin block 0x3fa
    prev=[], succ=[0x402, 0x406]
    =================================
    0x3fb: v3fb = CALLVALUE 
    0x3fd: v3fd = ISZERO v3fb
    0x3fe: v3fe(0x406) = CONST 
    0x401: JUMPI v3fe(0x406), v3fd

    Begin block 0x402
    prev=[0x3fa], succ=[]
    =================================
    0x402: v402(0x0) = CONST 
    0x405: REVERT v402(0x0), v402(0x0)

    Begin block 0x406
    prev=[0x3fa], succ=[0x419, 0x41d]
    =================================
    0x408: v408(0x175bc) = CONST 
    0x40b: v40b(0x4) = CONST 
    0x40e: v40e = CALLDATASIZE 
    0x40f: v40f = SUB v40e, v40b(0x4)
    0x410: v410(0x20) = CONST 
    0x413: v413 = LT v40f, v410(0x20)
    0x414: v414 = ISZERO v413
    0x415: v415(0x41d) = CONST 
    0x418: JUMPI v415(0x41d), v414

    Begin block 0x419
    prev=[0x406], succ=[]
    =================================
    0x419: v419(0x0) = CONST 
    0x41c: REVERT v419(0x0), v419(0x0)

    Begin block 0x41d
    prev=[0x406], succ=[0xd7e]
    =================================
    0x41f: v41f = CALLDATALOAD v40b(0x4)
    0x420: v420(0xd7e) = CONST 
    0x423: JUMP v420(0xd7e)

    Begin block 0xd7e
    prev=[0x41d], succ=[0xd8a, 0x178be]
    =================================
    0xd7f: vd7f(0x13) = CONST 
    0xd83: vd83 = SLOAD vd7f(0x13)
    0xd85: vd85 = LT v41f, vd83
    0xd86: vd86(0x178be) = CONST 
    0xd89: JUMPI vd86(0x178be), vd85

    Begin block 0xd8a
    prev=[0xd7e], succ=[]
    =================================
    0xd8a: THROW 

    Begin block 0x178be
    prev=[0xd7e], succ=[0x175bc]
    =================================
    0x178bf: v178bf(0x0) = CONST 
    0x178c3: MSTORE v178bf(0x0), vd7f(0x13)
    0x178c4: v178c4(0x20) = CONST 
    0x178c8: v178c8 = SHA3 v178bf(0x0), v178c4(0x20)
    0x178c9: v178c9 = ADD v178c8, v41f
    0x178ca: v178ca = SLOAD v178c9
    0x178ce: JUMP v408(0x175bc)

    Begin block 0x175bc
    prev=[0x178be], succ=[]
    =================================
    0x175bd: v175bd(0x40) = CONST 
    0x175c0: v175c0 = MLOAD v175bd(0x40)
    0x175c3: MSTORE v175c0, v178ca
    0x175c4: v175c4 = MLOAD v175bd(0x40)
    0x175c8: v175c8 = SUB v175c0, v175c4
    0x175c9: v175c9(0x20) = CONST 
    0x175cb: v175cb = ADD v175c9(0x20), v175c8
    0x175cd: RETURN v175c4, v175cb

}

function updateMNEContract(address)() public {
    Begin block 0x424
    prev=[], succ=[0x42c, 0x430]
    =================================
    0x425: v425 = CALLVALUE 
    0x427: v427 = ISZERO v425
    0x428: v428(0x430) = CONST 
    0x42b: JUMPI v428(0x430), v427

    Begin block 0x42c
    prev=[0x424], succ=[]
    =================================
    0x42c: v42c(0x0) = CONST 
    0x42f: REVERT v42c(0x0), v42c(0x0)

    Begin block 0x430
    prev=[0x424], succ=[0x443, 0x447]
    =================================
    0x432: v432(0x175ed) = CONST 
    0x435: v435(0x4) = CONST 
    0x438: v438 = CALLDATASIZE 
    0x439: v439 = SUB v438, v435(0x4)
    0x43a: v43a(0x20) = CONST 
    0x43d: v43d = LT v439, v43a(0x20)
    0x43e: v43e = ISZERO v43d
    0x43f: v43f(0x447) = CONST 
    0x442: JUMPI v43f(0x447), v43e

    Begin block 0x443
    prev=[0x430], succ=[]
    =================================
    0x443: v443(0x0) = CONST 
    0x446: REVERT v443(0x0), v443(0x0)

    Begin block 0x447
    prev=[0x430], succ=[0x175ed]
    =================================
    0x449: v449 = CALLDATALOAD v435(0x4)
    0x44a: v44a(0x1) = CONST 
    0x44c: v44c(0x1) = CONST 
    0x44e: v44e(0xa0) = CONST 
    0x450: v450(0x10000000000000000000000000000000000000000) = SHL v44e(0xa0), v44c(0x1)
    0x451: v451(0xffffffffffffffffffffffffffffffffffffffff) = SUB v450(0x10000000000000000000000000000000000000000), v44a(0x1)
    0x452: v452 = AND v451(0xffffffffffffffffffffffffffffffffffffffff), v449
    0x453: v453(0xd8b) = CONST 
    0x456: CALLPRIVATE v453(0xd8b), v452, v432(0x175ed)

    Begin block 0x175ed
    prev=[0x447], succ=[]
    =================================
    0x175ee: STOP 

}

function winnerTimestamp(uint256)() public {
    Begin block 0x457
    prev=[], succ=[0x45f, 0x463]
    =================================
    0x458: v458 = CALLVALUE 
    0x45a: v45a = ISZERO v458
    0x45b: v45b(0x463) = CONST 
    0x45e: JUMPI v45b(0x463), v45a

    Begin block 0x45f
    prev=[0x457], succ=[]
    =================================
    0x45f: v45f(0x0) = CONST 
    0x462: REVERT v45f(0x0), v45f(0x0)

    Begin block 0x463
    prev=[0x457], succ=[0x476, 0x47a]
    =================================
    0x465: v465(0x1760e) = CONST 
    0x468: v468(0x4) = CONST 
    0x46b: v46b = CALLDATASIZE 
    0x46c: v46c = SUB v46b, v468(0x4)
    0x46d: v46d(0x20) = CONST 
    0x470: v470 = LT v46c, v46d(0x20)
    0x471: v471 = ISZERO v470
    0x472: v472(0x47a) = CONST 
    0x475: JUMPI v472(0x47a), v471

    Begin block 0x476
    prev=[0x463], succ=[]
    =================================
    0x476: v476(0x0) = CONST 
    0x479: REVERT v476(0x0), v476(0x0)

    Begin block 0x47a
    prev=[0x463], succ=[0xdbd]
    =================================
    0x47c: v47c = CALLDATALOAD v468(0x4)
    0x47d: v47d(0xdbd) = CONST 
    0x480: JUMP v47d(0xdbd)

    Begin block 0xdbd
    prev=[0x47a], succ=[0xdc9, 0x178ee]
    =================================
    0xdbe: vdbe(0x10) = CONST 
    0xdc2: vdc2 = SLOAD vdbe(0x10)
    0xdc4: vdc4 = LT v47c, vdc2
    0xdc5: vdc5(0x178ee) = CONST 
    0xdc8: JUMPI vdc5(0x178ee), vdc4

    Begin block 0xdc9
    prev=[0xdbd], succ=[]
    =================================
    0xdc9: THROW 

    Begin block 0x178ee
    prev=[0xdbd], succ=[0x1760e]
    =================================
    0x178ef: v178ef(0x0) = CONST 
    0x178f3: MSTORE v178ef(0x0), vdbe(0x10)
    0x178f4: v178f4(0x20) = CONST 
    0x178f8: v178f8 = SHA3 v178ef(0x0), v178f4(0x20)
    0x178f9: v178f9 = ADD v178f8, v47c
    0x178fa: v178fa = SLOAD v178f9
    0x178fe: JUMP v465(0x1760e)

    Begin block 0x1760e
    prev=[0x178ee], succ=[]
    =================================
    0x1760f: v1760f(0x40) = CONST 
    0x17612: v17612 = MLOAD v1760f(0x40)
    0x17615: MSTORE v17612, v178fa
    0x17616: v17616 = MLOAD v1760f(0x40)
    0x1761a: v1761a = SUB v17612, v17616
    0x1761b: v1761b(0x20) = CONST 
    0x1761d: v1761d = ADD v1761b(0x20), v1761a
    0x1761f: RETURN v17616, v1761d

}

function mne()() public {
    Begin block 0x481
    prev=[], succ=[0x489, 0x48d]
    =================================
    0x482: v482 = CALLVALUE 
    0x484: v484 = ISZERO v482
    0x485: v485(0x48d) = CONST 
    0x488: JUMPI v485(0x48d), v484

    Begin block 0x489
    prev=[0x481], succ=[]
    =================================
    0x489: v489(0x0) = CONST 
    0x48c: REVERT v489(0x0), v489(0x0)

    Begin block 0x48d
    prev=[0x481], succ=[0xdca]
    =================================
    0x48f: v48f(0x1763f) = CONST 
    0x492: v492(0xdca) = CONST 
    0x495: JUMP v492(0xdca)

    Begin block 0xdca
    prev=[0x48d], succ=[0x1763f]
    =================================
    0xdcb: vdcb(0x0) = CONST 
    0xdcd: vdcd = SLOAD vdcb(0x0)
    0xdce: vdce(0x1) = CONST 
    0xdd0: vdd0(0x1) = CONST 
    0xdd2: vdd2(0xa0) = CONST 
    0xdd4: vdd4(0x10000000000000000000000000000000000000000) = SHL vdd2(0xa0), vdd0(0x1)
    0xdd5: vdd5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdd4(0x10000000000000000000000000000000000000000), vdce(0x1)
    0xdd6: vdd6 = AND vdd5(0xffffffffffffffffffffffffffffffffffffffff), vdcd
    0xdd8: JUMP v48f(0x1763f)

    Begin block 0x1763f
    prev=[0xdca], succ=[]
    =================================
    0x17640: v17640(0x40) = CONST 
    0x17643: v17643 = MLOAD v17640(0x40)
    0x17644: v17644(0x1) = CONST 
    0x17646: v17646(0x1) = CONST 
    0x17648: v17648(0xa0) = CONST 
    0x1764a: v1764a(0x10000000000000000000000000000000000000000) = SHL v17648(0xa0), v17646(0x1)
    0x1764b: v1764b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1764a(0x10000000000000000000000000000000000000000), v17644(0x1)
    0x1764e: v1764e = AND vdd6, v1764b(0xffffffffffffffffffffffffffffffffffffffff)
    0x17650: MSTORE v17643, v1764e
    0x17651: v17651 = MLOAD v17640(0x40)
    0x17655: v17655 = SUB v17643, v17651
    0x17656: v17656(0x20) = CONST 
    0x17658: v17658 = ADD v17656(0x20), v17655
    0x1765a: RETURN v17651, v17658

}

function totalSentToStakeHolders()() public {
    Begin block 0x496
    prev=[], succ=[0x49e, 0x4a2]
    =================================
    0x497: v497 = CALLVALUE 
    0x499: v499 = ISZERO v497
    0x49a: v49a(0x4a2) = CONST 
    0x49d: JUMPI v49a(0x4a2), v499

    Begin block 0x49e
    prev=[0x496], succ=[]
    =================================
    0x49e: v49e(0x0) = CONST 
    0x4a1: REVERT v49e(0x0), v49e(0x0)

    Begin block 0x4a2
    prev=[0x496], succ=[0xdd9]
    =================================
    0x4a4: v4a4(0x1767a) = CONST 
    0x4a7: v4a7(0xdd9) = CONST 
    0x4aa: JUMP v4a7(0xdd9)

    Begin block 0xdd9
    prev=[0x4a2], succ=[0x1767a]
    =================================
    0xdda: vdda(0x6) = CONST 
    0xddc: vddc = SLOAD vdda(0x6)
    0xdde: JUMP v4a4(0x1767a)

    Begin block 0x1767a
    prev=[0xdd9], succ=[]
    =================================
    0x1767b: v1767b(0x40) = CONST 
    0x1767e: v1767e = MLOAD v1767b(0x40)
    0x17681: MSTORE v1767e, vddc
    0x17682: v17682 = MLOAD v1767b(0x40)
    0x17686: v17686 = SUB v1767e, v17682
    0x17687: v17687(0x20) = CONST 
    0x17689: v17689 = ADD v17687(0x20), v17686
    0x1768b: RETURN v17682, v17689

}

function ethfee()() public {
    Begin block 0x4ab
    prev=[], succ=[0x4b3, 0x4b7]
    =================================
    0x4ac: v4ac = CALLVALUE 
    0x4ae: v4ae = ISZERO v4ac
    0x4af: v4af(0x4b7) = CONST 
    0x4b2: JUMPI v4af(0x4b7), v4ae

    Begin block 0x4b3
    prev=[0x4ab], succ=[]
    =================================
    0x4b3: v4b3(0x0) = CONST 
    0x4b6: REVERT v4b3(0x0), v4b3(0x0)

    Begin block 0x4b7
    prev=[0x4ab], succ=[0xddf]
    =================================
    0x4b9: v4b9(0x176ab) = CONST 
    0x4bc: v4bc(0xddf) = CONST 
    0x4bf: JUMP v4bc(0xddf)

    Begin block 0xddf
    prev=[0x4b7], succ=[0x176ab]
    =================================
    0xde0: vde0(0x5) = CONST 
    0xde2: vde2 = SLOAD vde0(0x5)
    0xde4: JUMP v4b9(0x176ab)

    Begin block 0x176ab
    prev=[0xddf], succ=[]
    =================================
    0x176ac: v176ac(0x40) = CONST 
    0x176af: v176af = MLOAD v176ac(0x40)
    0x176b2: MSTORE v176af, vde2
    0x176b3: v176b3 = MLOAD v176ac(0x40)
    0x176b7: v176b7 = SUB v176af, v176b3
    0x176b8: v176b8(0x20) = CONST 
    0x176ba: v176ba = ADD v176b8(0x20), v176b7
    0x176bc: RETURN v176b3, v176ba

}

function updateSystemNumber(uint256)() public {
    Begin block 0x4c0
    prev=[], succ=[0x4c8, 0x4cc]
    =================================
    0x4c1: v4c1 = CALLVALUE 
    0x4c3: v4c3 = ISZERO v4c1
    0x4c4: v4c4(0x4cc) = CONST 
    0x4c7: JUMPI v4c4(0x4cc), v4c3

    Begin block 0x4c8
    prev=[0x4c0], succ=[]
    =================================
    0x4c8: v4c8(0x0) = CONST 
    0x4cb: REVERT v4c8(0x0), v4c8(0x0)

    Begin block 0x4cc
    prev=[0x4c0], succ=[0x4df, 0x4e3]
    =================================
    0x4ce: v4ce(0x176dc) = CONST 
    0x4d1: v4d1(0x4) = CONST 
    0x4d4: v4d4 = CALLDATASIZE 
    0x4d5: v4d5 = SUB v4d4, v4d1(0x4)
    0x4d6: v4d6(0x20) = CONST 
    0x4d9: v4d9 = LT v4d5, v4d6(0x20)
    0x4da: v4da = ISZERO v4d9
    0x4db: v4db(0x4e3) = CONST 
    0x4de: JUMPI v4db(0x4e3), v4da

    Begin block 0x4df
    prev=[0x4cc], succ=[]
    =================================
    0x4df: v4df(0x0) = CONST 
    0x4e2: REVERT v4df(0x0), v4df(0x0)

    Begin block 0x4e3
    prev=[0x4cc], succ=[0x176dc]
    =================================
    0x4e5: v4e5 = CALLDATALOAD v4d1(0x4)
    0x4e6: v4e6(0xde5) = CONST 
    0x4e9: CALLPRIVATE v4e6(0xde5), v4e5, v4ce(0x176dc)

    Begin block 0x176dc
    prev=[0x4e3], succ=[]
    =================================
    0x176dd: STOP 

}

function updateMaxNumber(uint256)() public {
    Begin block 0x4ea
    prev=[], succ=[0x4f2, 0x4f6]
    =================================
    0x4eb: v4eb = CALLVALUE 
    0x4ed: v4ed = ISZERO v4eb
    0x4ee: v4ee(0x4f6) = CONST 
    0x4f1: JUMPI v4ee(0x4f6), v4ed

    Begin block 0x4f2
    prev=[0x4ea], succ=[]
    =================================
    0x4f2: v4f2(0x0) = CONST 
    0x4f5: REVERT v4f2(0x0), v4f2(0x0)

    Begin block 0x4f6
    prev=[0x4ea], succ=[0x509, 0x50d]
    =================================
    0x4f8: v4f8(0x176fd) = CONST 
    0x4fb: v4fb(0x4) = CONST 
    0x4fe: v4fe = CALLDATASIZE 
    0x4ff: v4ff = SUB v4fe, v4fb(0x4)
    0x500: v500(0x20) = CONST 
    0x503: v503 = LT v4ff, v500(0x20)
    0x504: v504 = ISZERO v503
    0x505: v505(0x50d) = CONST 
    0x508: JUMPI v505(0x50d), v504

    Begin block 0x509
    prev=[0x4f6], succ=[]
    =================================
    0x509: v509(0x0) = CONST 
    0x50c: REVERT v509(0x0), v509(0x0)

    Begin block 0x50d
    prev=[0x4f6], succ=[0x176fd]
    =================================
    0x50f: v50f = CALLDATALOAD v4fb(0x4)
    0x510: v510(0xe02) = CONST 
    0x513: CALLPRIVATE v510(0xe02), v50f, v4f8(0x176fd)

    Begin block 0x176fd
    prev=[0x50d], succ=[]
    =================================
    0x176fe: STOP 

}

function rng()() public {
    Begin block 0x514
    prev=[], succ=[0x51c, 0x520]
    =================================
    0x515: v515 = CALLVALUE 
    0x517: v517 = ISZERO v515
    0x518: v518(0x520) = CONST 
    0x51b: JUMPI v518(0x520), v517

    Begin block 0x51c
    prev=[0x514], succ=[]
    =================================
    0x51c: v51c(0x0) = CONST 
    0x51f: REVERT v51c(0x0), v51c(0x0)

    Begin block 0x520
    prev=[0x514], succ=[0xe1f]
    =================================
    0x522: v522(0x1771e) = CONST 
    0x525: v525(0xe1f) = CONST 
    0x528: JUMP v525(0xe1f)

    Begin block 0xe1f
    prev=[0x520], succ=[0x1771e]
    =================================
    0xe20: ve20(0x1) = CONST 
    0xe22: ve22 = SLOAD ve20(0x1)
    0xe23: ve23(0x1) = CONST 
    0xe25: ve25(0x1) = CONST 
    0xe27: ve27(0xa0) = CONST 
    0xe29: ve29(0x10000000000000000000000000000000000000000) = SHL ve27(0xa0), ve25(0x1)
    0xe2a: ve2a(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve29(0x10000000000000000000000000000000000000000), ve23(0x1)
    0xe2b: ve2b = AND ve2a(0xffffffffffffffffffffffffffffffffffffffff), ve22
    0xe2d: JUMP v522(0x1771e)

    Begin block 0x1771e
    prev=[0xe1f], succ=[]
    =================================
    0x1771f: v1771f(0x40) = CONST 
    0x17722: v17722 = MLOAD v1771f(0x40)
    0x17723: v17723(0x1) = CONST 
    0x17725: v17725(0x1) = CONST 
    0x17727: v17727(0xa0) = CONST 
    0x17729: v17729(0x10000000000000000000000000000000000000000) = SHL v17727(0xa0), v17725(0x1)
    0x1772a: v1772a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17729(0x10000000000000000000000000000000000000000), v17723(0x1)
    0x1772d: v1772d = AND ve2b, v1772a(0xffffffffffffffffffffffffffffffffffffffff)
    0x1772f: MSTORE v17722, v1772d
    0x17730: v17730 = MLOAD v1771f(0x40)
    0x17734: v17734 = SUB v17722, v17730
    0x17735: v17735(0x20) = CONST 
    0x17737: v17737 = ADD v17735(0x20), v17734
    0x17739: RETURN v17730, v17737

}

function winnerTickets(uint256)() public {
    Begin block 0x529
    prev=[], succ=[0x531, 0x535]
    =================================
    0x52a: v52a = CALLVALUE 
    0x52c: v52c = ISZERO v52a
    0x52d: v52d(0x535) = CONST 
    0x530: JUMPI v52d(0x535), v52c

    Begin block 0x531
    prev=[0x529], succ=[]
    =================================
    0x531: v531(0x0) = CONST 
    0x534: REVERT v531(0x0), v531(0x0)

    Begin block 0x535
    prev=[0x529], succ=[0x548, 0x54c]
    =================================
    0x537: v537(0x17759) = CONST 
    0x53a: v53a(0x4) = CONST 
    0x53d: v53d = CALLDATASIZE 
    0x53e: v53e = SUB v53d, v53a(0x4)
    0x53f: v53f(0x20) = CONST 
    0x542: v542 = LT v53e, v53f(0x20)
    0x543: v543 = ISZERO v542
    0x544: v544(0x54c) = CONST 
    0x547: JUMPI v544(0x54c), v543

    Begin block 0x548
    prev=[0x535], succ=[]
    =================================
    0x548: v548(0x0) = CONST 
    0x54b: REVERT v548(0x0), v548(0x0)

    Begin block 0x54c
    prev=[0x535], succ=[0xe2e]
    =================================
    0x54e: v54e = CALLDATALOAD v53a(0x4)
    0x54f: v54f(0xe2e) = CONST 
    0x552: JUMP v54f(0xe2e)

    Begin block 0xe2e
    prev=[0x54c], succ=[0xe3a, 0x17962]
    =================================
    0xe2f: ve2f(0xe) = CONST 
    0xe33: ve33 = SLOAD ve2f(0xe)
    0xe35: ve35 = LT v54e, ve33
    0xe36: ve36(0x17962) = CONST 
    0xe39: JUMPI ve36(0x17962), ve35

    Begin block 0xe3a
    prev=[0xe2e], succ=[]
    =================================
    0xe3a: THROW 

    Begin block 0x17962
    prev=[0xe2e], succ=[0x17759]
    =================================
    0x17963: v17963(0x0) = CONST 
    0x17967: MSTORE v17963(0x0), ve2f(0xe)
    0x17968: v17968(0x20) = CONST 
    0x1796c: v1796c = SHA3 v17963(0x0), v17968(0x20)
    0x1796d: v1796d = ADD v1796c, v54e
    0x1796e: v1796e = SLOAD v1796d
    0x17972: JUMP v537(0x17759)

    Begin block 0x17759
    prev=[0x17962], succ=[]
    =================================
    0x1775a: v1775a(0x40) = CONST 
    0x1775d: v1775d = MLOAD v1775a(0x40)
    0x17760: MSTORE v1775d, v1796e
    0x17761: v17761 = MLOAD v1775a(0x40)
    0x17765: v17765 = SUB v1775d, v17761
    0x17766: v17766(0x20) = CONST 
    0x17768: v17768 = ADD v17766(0x20), v17765
    0x1776a: RETURN v17761, v17768

}

function stakeHoldersfee()() public {
    Begin block 0x553
    prev=[], succ=[0x55b, 0x55f]
    =================================
    0x554: v554 = CALLVALUE 
    0x556: v556 = ISZERO v554
    0x557: v557(0x55f) = CONST 
    0x55a: JUMPI v557(0x55f), v556

    Begin block 0x55b
    prev=[0x553], succ=[]
    =================================
    0x55b: v55b(0x0) = CONST 
    0x55e: REVERT v55b(0x0), v55b(0x0)

    Begin block 0x55f
    prev=[0x553], succ=[0xe3b]
    =================================
    0x561: v561(0x1778a) = CONST 
    0x564: v564(0xe3b) = CONST 
    0x567: JUMP v564(0xe3b)

    Begin block 0xe3b
    prev=[0x55f], succ=[0x1778a]
    =================================
    0xe3c: ve3c(0x2) = CONST 
    0xe3e: ve3e = SLOAD ve3c(0x2)
    0xe40: JUMP v561(0x1778a)

    Begin block 0x1778a
    prev=[0xe3b], succ=[]
    =================================
    0x1778b: v1778b(0x40) = CONST 
    0x1778e: v1778e = MLOAD v1778b(0x40)
    0x17791: MSTORE v1778e, ve3e
    0x17792: v17792 = MLOAD v1778b(0x40)
    0x17796: v17796 = SUB v1778e, v17792
    0x17797: v17797(0x20) = CONST 
    0x17799: v17799 = ADD v17797(0x20), v17796
    0x1779b: RETURN v17792, v17799

}

function previousEndPeriod()() public {
    Begin block 0x568
    prev=[], succ=[0x570, 0x574]
    =================================
    0x569: v569 = CALLVALUE 
    0x56b: v56b = ISZERO v569
    0x56c: v56c(0x574) = CONST 
    0x56f: JUMPI v56c(0x574), v56b

    Begin block 0x570
    prev=[0x568], succ=[]
    =================================
    0x570: v570(0x0) = CONST 
    0x573: REVERT v570(0x0), v570(0x0)

    Begin block 0x574
    prev=[0x568], succ=[0xe41]
    =================================
    0x576: v576(0x177bb) = CONST 
    0x579: v579(0xe41) = CONST 
    0x57c: JUMP v579(0xe41)

    Begin block 0xe41
    prev=[0x574], succ=[0x177bb]
    =================================
    0xe42: ve42(0xc) = CONST 
    0xe44: ve44 = SLOAD ve42(0xc)
    0xe46: JUMP v576(0x177bb)

    Begin block 0x177bb
    prev=[0xe41], succ=[]
    =================================
    0x177bc: v177bc(0x40) = CONST 
    0x177bf: v177bf = MLOAD v177bc(0x40)
    0x177c2: MSTORE v177bf, ve44
    0x177c3: v177c3 = MLOAD v177bc(0x40)
    0x177c7: v177c7 = SUB v177bf, v177c3
    0x177c8: v177c8(0x20) = CONST 
    0x177ca: v177ca = ADD v177c8(0x20), v177c7
    0x177cc: RETURN v177c3, v177ca

}

function 0x5d1(v5d1arg0) private {
    Begin block 0x5d1
    prev=[], succ=[0x5e5, 0x252c]
    =================================
    0x5d2: v5d2(0x9) = CONST 
    0x5d4: v5d4 = SLOAD v5d2(0x9)
    0x5d5: v5d5(0x1) = CONST 
    0x5d7: v5d7(0x1) = CONST 
    0x5d9: v5d9(0xa0) = CONST 
    0x5db: v5db(0x10000000000000000000000000000000000000000) = SHL v5d9(0xa0), v5d7(0x1)
    0x5dc: v5dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5db(0x10000000000000000000000000000000000000000), v5d5(0x1)
    0x5dd: v5dd = AND v5dc(0xffffffffffffffffffffffffffffffffffffffff), v5d4
    0x5de: v5de = CALLER 
    0x5df: v5df = EQ v5de, v5dd
    0x5e0: v5e0 = ISZERO v5df
    0x5e1: v5e1(0x252c) = CONST 
    0x5e4: JUMPI v5e1(0x252c), v5e0

    Begin block 0x5e5
    prev=[0x5d1], succ=[0x609, 0x655]
    =================================
    0x5e5: v5e5(0x40) = CONST 
    0x5e7: v5e7 = MLOAD v5e5(0x40)
    0x5e8: v5e8 = CALLER 
    0x5ea: v5ea = SELFBALANCE 
    0x5ef: v5ef = ISZERO v5ea
    0x5f0: v5f0(0x8fc) = CONST 
    0x5f3: v5f3 = MUL v5f0(0x8fc), v5ef
    0x5f7: v5f7(0x0) = CONST 
    0x5ff: v5ff = CALL v5f3, v5e8, v5ea, v5e7, v5f7(0x0), v5e7, v5f7(0x0)
    0x605: v605(0x655) = CONST 
    0x608: JUMPI v605(0x655), v5ff

    Begin block 0x609
    prev=[0x5e5], succ=[]
    =================================
    0x609: v609(0x40) = CONST 
    0x60c: v60c = MLOAD v609(0x40)
    0x60d: v60d(0x461bcd) = CONST 
    0x611: v611(0xe5) = CONST 
    0x613: v613(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL v611(0xe5), v60d(0x461bcd)
    0x615: MSTORE v60c, v613(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x616: v616(0x20) = CONST 
    0x618: v618(0x4) = CONST 
    0x61b: v61b = ADD v60c, v618(0x4)
    0x61c: MSTORE v61b, v616(0x20)
    0x61d: v61d(0x1e) = CONST 
    0x61f: v61f(0x24) = CONST 
    0x622: v622 = ADD v60c, v61f(0x24)
    0x623: MSTORE v622, v61d(0x1e)
    0x624: v624(0x4572726f72205768696c6520457865637574696e67205061796d656e742e0000) = CONST 
    0x645: v645(0x44) = CONST 
    0x648: v648 = ADD v60c, v645(0x44)
    0x649: MSTORE v648, v624(0x4572726f72205768696c6520457865637574696e67205061796d656e742e0000)
    0x64b: v64b = MLOAD v609(0x40)
    0x64f: v64f = SUB v60c, v64b
    0x650: v650(0x64) = CONST 
    0x652: v652 = ADD v650(0x64), v64f
    0x654: REVERT v64b, v652

    Begin block 0x655
    prev=[0x5e5], succ=[]
    =================================
    0x658: RETURNPRIVATE v5d1arg0

    Begin block 0x252c
    prev=[0x5d1], succ=[]
    =================================
    0x252d: v252d(0x0) = CONST 
    0x2530: REVERT v252d(0x0), v252d(0x0)

}

function 0xd8b(vd8barg0, vd8barg1) private {
    Begin block 0xd8b
    prev=[], succ=[0xd9f, 0x2550]
    =================================
    0xd8c: vd8c(0x9) = CONST 
    0xd8e: vd8e = SLOAD vd8c(0x9)
    0xd8f: vd8f(0x1) = CONST 
    0xd91: vd91(0x1) = CONST 
    0xd93: vd93(0xa0) = CONST 
    0xd95: vd95(0x10000000000000000000000000000000000000000) = SHL vd93(0xa0), vd91(0x1)
    0xd96: vd96(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd95(0x10000000000000000000000000000000000000000), vd8f(0x1)
    0xd97: vd97 = AND vd96(0xffffffffffffffffffffffffffffffffffffffff), vd8e
    0xd98: vd98 = CALLER 
    0xd99: vd99 = EQ vd98, vd97
    0xd9a: vd9a = ISZERO vd99
    0xd9b: vd9b(0x2550) = CONST 
    0xd9e: JUMPI vd9b(0x2550), vd9a

    Begin block 0xd9f
    prev=[0xd8b], succ=[0x179cd]
    =================================
    0xd9f: vd9f(0x0) = CONST 
    0xda2: vda2 = SLOAD vd9f(0x0)
    0xda3: vda3(0x1) = CONST 
    0xda5: vda5(0x1) = CONST 
    0xda7: vda7(0xa0) = CONST 
    0xda9: vda9(0x10000000000000000000000000000000000000000) = SHL vda7(0xa0), vda5(0x1)
    0xdaa: vdaa(0xffffffffffffffffffffffffffffffffffffffff) = SUB vda9(0x10000000000000000000000000000000000000000), vda3(0x1)
    0xdab: vdab(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vdaa(0xffffffffffffffffffffffffffffffffffffffff)
    0xdac: vdac = AND vdab(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vda2
    0xdad: vdad(0x1) = CONST 
    0xdaf: vdaf(0x1) = CONST 
    0xdb1: vdb1(0xa0) = CONST 
    0xdb3: vdb3(0x10000000000000000000000000000000000000000) = SHL vdb1(0xa0), vdaf(0x1)
    0xdb4: vdb4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdb3(0x10000000000000000000000000000000000000000), vdad(0x1)
    0xdb6: vdb6 = AND vd8barg0, vdb4(0xffffffffffffffffffffffffffffffffffffffff)
    0xdb7: vdb7 = OR vdb6, vdac
    0xdb9: SSTORE vd9f(0x0), vdb7
    0x8758: v8758(0x179cd) = CONST 
    0x8778: JUMP v8758(0x179cd)

    Begin block 0x179cd
    prev=[0xd9f], succ=[]
    =================================
    0x179cf: RETURNPRIVATE vd8barg1

    Begin block 0x2550
    prev=[0xd8b], succ=[]
    =================================
    0x2551: v2551(0x0) = CONST 
    0x2554: REVERT v2551(0x0), v2551(0x0)

}

function 0xde5(vde5arg0, vde5arg1) private {
    Begin block 0xde5
    prev=[], succ=[0xdf9, 0x2574]
    =================================
    0xde6: vde6(0x9) = CONST 
    0xde8: vde8 = SLOAD vde6(0x9)
    0xde9: vde9(0x1) = CONST 
    0xdeb: vdeb(0x1) = CONST 
    0xded: vded(0xa0) = CONST 
    0xdef: vdef(0x10000000000000000000000000000000000000000) = SHL vded(0xa0), vdeb(0x1)
    0xdf0: vdf0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdef(0x10000000000000000000000000000000000000000), vde9(0x1)
    0xdf1: vdf1 = AND vdf0(0xffffffffffffffffffffffffffffffffffffffff), vde8
    0xdf2: vdf2 = CALLER 
    0xdf3: vdf3 = EQ vdf2, vdf1
    0xdf4: vdf4 = ISZERO vdf3
    0xdf5: vdf5(0x2574) = CONST 
    0xdf8: JUMPI vdf5(0x2574), vdf4

    Begin block 0xdf9
    prev=[0xde5], succ=[0x1791e]
    =================================
    0xdf9: vdf9(0xb) = CONST 
    0xdfd: SSTORE vdf9(0xb), vde5arg0
    0xdfe: vdfe(0x1791e) = CONST 
    0xe01: JUMP vdfe(0x1791e)

    Begin block 0x1791e
    prev=[0xdf9], succ=[]
    =================================
    0x17920: RETURNPRIVATE vde5arg1

    Begin block 0x2574
    prev=[0xde5], succ=[]
    =================================
    0x2575: v2575(0x0) = CONST 
    0x2578: REVERT v2575(0x0), v2575(0x0)

}

function 0xe02(ve02arg0, ve02arg1) private {
    Begin block 0xe02
    prev=[], succ=[0xe16, 0x2598]
    =================================
    0xe03: ve03(0x9) = CONST 
    0xe05: ve05 = SLOAD ve03(0x9)
    0xe06: ve06(0x1) = CONST 
    0xe08: ve08(0x1) = CONST 
    0xe0a: ve0a(0xa0) = CONST 
    0xe0c: ve0c(0x10000000000000000000000000000000000000000) = SHL ve0a(0xa0), ve08(0x1)
    0xe0d: ve0d(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve0c(0x10000000000000000000000000000000000000000), ve06(0x1)
    0xe0e: ve0e = AND ve0d(0xffffffffffffffffffffffffffffffffffffffff), ve05
    0xe0f: ve0f = CALLER 
    0xe10: ve10 = EQ ve0f, ve0e
    0xe11: ve11 = ISZERO ve10
    0xe12: ve12(0x2598) = CONST 
    0xe15: JUMPI ve12(0x2598), ve11

    Begin block 0xe16
    prev=[0xe02], succ=[0x17940]
    =================================
    0xe16: ve16(0xa) = CONST 
    0xe1a: SSTORE ve16(0xa), ve02arg0
    0xe1b: ve1b(0x17940) = CONST 
    0xe1e: JUMP ve1b(0x17940)

    Begin block 0x17940
    prev=[0xe16], succ=[]
    =================================
    0x17942: RETURNPRIVATE ve02arg1

    Begin block 0x2598
    prev=[0xe02], succ=[]
    =================================
    0x2599: v2599(0x0) = CONST 
    0x259c: REVERT v2599(0x0), v2599(0x0)

}

