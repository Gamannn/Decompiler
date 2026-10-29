// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1206
// Public functions (57):
//   BANCOR_CONVERTER_FACTORY()  [0x5a46f06c]
//   BANCOR_CONVERTER_UPGRADER()  [0xc87355e]
//   BANCOR_FORMULA()  [0x6d7bd3fc]
//   BANCOR_GAS_PRICE_LIMIT()  [0x9249993a]
//   BANCOR_NETWORK()  [0x9232494e]
//   BANCOR_X()  [0xc4a8598e]
//   BANCOR_X_UPGRADER()  [0xcc97b38f]
//   BNT_CONVERTER()  [0x62614ae6]
//   BNT_TOKEN()  [0x1d000b61]
//   CONTRACT_FEATURES()  [0x83315b6e]
//   CONTRACT_REGISTRY()  [0x25f9bfef]
//   acceptOwnership()  [0x79ba5097]
//   allowRegistryUpdate()  [0x20d7d367]
//   bntConverter()  [0x11857d0]
//   bntToken()  [0xaf6c0f60]
//   disableRegistryUpdate(bool)  [0xfa1c594e]
//   enableReporting(bool)  [0xed1d73a6]
//   enableXTransfers(bool)  [0xa5c670ca]
//   fallback()  [0x00000000]
//   getCurrentLockLimit()  [0x19967439]
//   getCurrentReleaseLimit()  [0x1e04a593]
//   getXTransferAmount(uint256,address)  [0xaafd6b76]
//   limitIncPerBlock()  [0x72f43d19]
//   maxLockLimit()  [0xa8c36a90]
//   maxReleaseLimit()  [0x52e94ce3]
//   minLimit()  [0x1fd8088d]
//   minRequiredReports()  [0xca27e011]
//   newOwner()  [0xd4ee1d90]
//   owner()  [0x8da5cb5b]
//   prevLockBlockNumber()  [0x1aff29eb]
//   prevLockLimit()  [0x16c76c27]
//   prevRegistry()  [0x61cd756e]
//   prevReleaseBlockNumber()  [0x4b3e475c]
//   prevReleaseLimit()  [0xf7385f76]
//   registry()  [0x7b103999]
//   reportTx(bytes32,uint256,address,uint256,uint256)  [0x6dc6a01b]
//   reportedTxs(uint256,address)  [0x8544c52d]
//   reporters(address)  [0x2cc1cd9e]
//   reportingEnabled()  [0x9390701c]
//   restoreRegistry()  [0xb4a176d3]
//   setBNTConverterAddress()  [0x4a453af1]
//   setLimitIncPerBlock(uint256)  [0xa50c326c]
//   setMaxLockLimit(uint256)  [0xaf2b9618]
//   setMaxReleaseLimit(uint256)  [0xbf28ece4]
//   setMinLimit(uint256)  [0x6ec6d4a6]
//   setMinRequiredReports(uint256)  [0xdf68ab02]
//   setReporter(address,bool)  [0xe1bb5133]
//   transactionIds(uint256)  [0xe36f8dc5]
//   transactions(uint256)  [0x9ace38c2]
//   transferOwnership(address)  [0xf2fde38b]
//   updateRegistry()  [0x49d10b64]
//   upgrade(address[])  [0x183592b]
//   version()  [0x54fd4d50]
//   withdrawTokens(address,address,uint256)  [0x5e35359e]
//   xTransfer(bytes32,bytes32,uint256)  [0x49282538]
//   xTransfer(bytes32,bytes32,uint256,uint256)  [0x427c0374]
//   xTransfersEnabled()  [0xfbb24692]
// Storage (23 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x1, bytes 20-21, width 2 bytes   [stor0x1_20_21]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-19, width 20 bytes (address-sized)   [stor0xb_0_19]
//   slot 0xc, bytes 0-19, width 20 bytes (address-sized)   [stor0xc_0_19]
//   slot 0xd, bytes 0-19, width 20 bytes (address-sized)   [stor0xd_0_19]
//   slot 0xe, bytes 0-19, width 20 bytes (address-sized)   [stor0xe_0_19]
//   slot 0xe, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0xe_20_20]
//   slot 0xe, bytes 21-21, width 1 byte (bool/uint8-sized)   [stor0xe_21_21]
//   slot 0xe, bytes 22-22, width 1 byte (bool/uint8-sized)   [stor0xe_22_22]
//   slot 0xf, type: mapping (uint256 => struct_673)   [from StorageOffset_Type]
//   slot 0x10, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x11, type: mapping (uint256 => mapping (uint256 => bool))   [from StorageOffset_Type]
//   slot 0x12, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (12):
//   disableRegistryUpdate(bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   enableReporting(bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   enableXTransfers(bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   restoreRegistry() guarded by stor0x0_0_19 [owner/access-guarded]
//   setBNTConverterAddress() guarded by stor0x0_0_19 [owner/access-guarded]
//   setLimitIncPerBlock(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setMaxLockLimit(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setMaxReleaseLimit(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setMinLimit(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setMinRequiredReports(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setReporter(address,bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   updateRegistry() guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x591fc]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x357fc: v357fc(0x591fc) = CONST 
    0x3581c: JUMPI v357fc(0x591fc), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x59bfc]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x11857d0) = CONST 
    0x3b: v3b = EQ v34, v35(0x11857d0)
    0x361fc: v361fc(0x59bfc) = CONST 
    0x3621c: JUMPI v361fc(0x59bfc), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x5a5fc]
    =================================
    0x41: v41(0x183592b) = CONST 
    0x46: v46 = EQ v41(0x183592b), v34
    0x36bfc: v36bfc(0x5a5fc) = CONST 
    0x36c1c: JUMPI v36bfc(0x5a5fc), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x5affc]
    =================================
    0x4c: v4c(0xc87355e) = CONST 
    0x51: v51 = EQ v4c(0xc87355e), v34
    0x375fc: v375fc(0x5affc) = CONST 
    0x3761c: JUMPI v375fc(0x5affc), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x5b9fc]
    =================================
    0x57: v57(0x16c76c27) = CONST 
    0x5c: v5c = EQ v57(0x16c76c27), v34
    0x37ffc: v37ffc(0x5b9fc) = CONST 
    0x3801c: JUMPI v37ffc(0x5b9fc), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x5c3fc]
    =================================
    0x62: v62(0x19967439) = CONST 
    0x67: v67 = EQ v62(0x19967439), v34
    0x389fc: v389fc(0x5c3fc) = CONST 
    0x38a1c: JUMPI v389fc(0x5c3fc), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x5cdfc]
    =================================
    0x6d: v6d(0x1aff29eb) = CONST 
    0x72: v72 = EQ v6d(0x1aff29eb), v34
    0x393fc: v393fc(0x5cdfc) = CONST 
    0x3941c: JUMPI v393fc(0x5cdfc), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x5d7fc]
    =================================
    0x78: v78(0x1d000b61) = CONST 
    0x7d: v7d = EQ v78(0x1d000b61), v34
    0x39dfc: v39dfc(0x5d7fc) = CONST 
    0x39e1c: JUMPI v39dfc(0x5d7fc), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x5e1fc]
    =================================
    0x83: v83(0x1e04a593) = CONST 
    0x88: v88 = EQ v83(0x1e04a593), v34
    0x3a7fc: v3a7fc(0x5e1fc) = CONST 
    0x3a81c: JUMPI v3a7fc(0x5e1fc), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x5ebfc]
    =================================
    0x8e: v8e(0x1fd8088d) = CONST 
    0x93: v93 = EQ v8e(0x1fd8088d), v34
    0x3b1fc: v3b1fc(0x5ebfc) = CONST 
    0x3b21c: JUMPI v3b1fc(0x5ebfc), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x5f5fc]
    =================================
    0x99: v99(0x20d7d367) = CONST 
    0x9e: v9e = EQ v99(0x20d7d367), v34
    0x3bbfc: v3bbfc(0x5f5fc) = CONST 
    0x3bc1c: JUMPI v3bbfc(0x5f5fc), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x5fffc]
    =================================
    0xa4: va4(0x25f9bfef) = CONST 
    0xa9: va9 = EQ va4(0x25f9bfef), v34
    0x3c5fc: v3c5fc(0x5fffc) = CONST 
    0x3c61c: JUMPI v3c5fc(0x5fffc), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x609fc]
    =================================
    0xaf: vaf(0x2cc1cd9e) = CONST 
    0xb4: vb4 = EQ vaf(0x2cc1cd9e), v34
    0x3cffc: v3cffc(0x609fc) = CONST 
    0x3d01c: JUMPI v3cffc(0x609fc), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x613fc]
    =================================
    0xba: vba(0x427c0374) = CONST 
    0xbf: vbf = EQ vba(0x427c0374), v34
    0x3d9fc: v3d9fc(0x613fc) = CONST 
    0x3da1c: JUMPI v3d9fc(0x613fc), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x61dfc]
    =================================
    0xc5: vc5(0x49282538) = CONST 
    0xca: vca = EQ vc5(0x49282538), v34
    0x3e3fc: v3e3fc(0x61dfc) = CONST 
    0x3e41c: JUMPI v3e3fc(0x61dfc), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x627fc]
    =================================
    0xd0: vd0(0x49d10b64) = CONST 
    0xd5: vd5 = EQ vd0(0x49d10b64), v34
    0x3edfc: v3edfc(0x627fc) = CONST 
    0x3ee1c: JUMPI v3edfc(0x627fc), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x631fc]
    =================================
    0xdb: vdb(0x4a453af1) = CONST 
    0xe0: ve0 = EQ vdb(0x4a453af1), v34
    0x3f7fc: v3f7fc(0x631fc) = CONST 
    0x3f81c: JUMPI v3f7fc(0x631fc), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x63bfc]
    =================================
    0xe6: ve6(0x4b3e475c) = CONST 
    0xeb: veb = EQ ve6(0x4b3e475c), v34
    0x401fc: v401fc(0x63bfc) = CONST 
    0x4021c: JUMPI v401fc(0x63bfc), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x645fc]
    =================================
    0xf1: vf1(0x52e94ce3) = CONST 
    0xf6: vf6 = EQ vf1(0x52e94ce3), v34
    0x40bfc: v40bfc(0x645fc) = CONST 
    0x40c1c: JUMPI v40bfc(0x645fc), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x64ffc]
    =================================
    0xfc: vfc(0x54fd4d50) = CONST 
    0x101: v101 = EQ vfc(0x54fd4d50), v34
    0x415fc: v415fc(0x64ffc) = CONST 
    0x4161c: JUMPI v415fc(0x64ffc), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x659fc]
    =================================
    0x107: v107(0x5a46f06c) = CONST 
    0x10c: v10c = EQ v107(0x5a46f06c), v34
    0x41ffc: v41ffc(0x659fc) = CONST 
    0x4201c: JUMPI v41ffc(0x659fc), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x663fc]
    =================================
    0x112: v112(0x5e35359e) = CONST 
    0x117: v117 = EQ v112(0x5e35359e), v34
    0x429fc: v429fc(0x663fc) = CONST 
    0x42a1c: JUMPI v429fc(0x663fc), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x66dfc]
    =================================
    0x11d: v11d(0x61cd756e) = CONST 
    0x122: v122 = EQ v11d(0x61cd756e), v34
    0x433fc: v433fc(0x66dfc) = CONST 
    0x4341c: JUMPI v433fc(0x66dfc), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x677fc]
    =================================
    0x128: v128(0x62614ae6) = CONST 
    0x12d: v12d = EQ v128(0x62614ae6), v34
    0x43dfc: v43dfc(0x677fc) = CONST 
    0x43e1c: JUMPI v43dfc(0x677fc), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x681fc]
    =================================
    0x133: v133(0x6d7bd3fc) = CONST 
    0x138: v138 = EQ v133(0x6d7bd3fc), v34
    0x447fc: v447fc(0x681fc) = CONST 
    0x4481c: JUMPI v447fc(0x681fc), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x148, 0x68bfc]
    =================================
    0x13e: v13e(0x6dc6a01b) = CONST 
    0x143: v143 = EQ v13e(0x6dc6a01b), v34
    0x451fc: v451fc(0x68bfc) = CONST 
    0x4521c: JUMPI v451fc(0x68bfc), v143

    Begin block 0x148
    prev=[0x13d], succ=[0x153, 0x695fc]
    =================================
    0x149: v149(0x6ec6d4a6) = CONST 
    0x14e: v14e = EQ v149(0x6ec6d4a6), v34
    0x45bfc: v45bfc(0x695fc) = CONST 
    0x45c1c: JUMPI v45bfc(0x695fc), v14e

    Begin block 0x153
    prev=[0x148], succ=[0x15e, 0x69ffc]
    =================================
    0x154: v154(0x72f43d19) = CONST 
    0x159: v159 = EQ v154(0x72f43d19), v34
    0x465fc: v465fc(0x69ffc) = CONST 
    0x4661c: JUMPI v465fc(0x69ffc), v159

    Begin block 0x15e
    prev=[0x153], succ=[0x169, 0x6a9fc]
    =================================
    0x15f: v15f(0x79ba5097) = CONST 
    0x164: v164 = EQ v15f(0x79ba5097), v34
    0x46ffc: v46ffc(0x6a9fc) = CONST 
    0x4701c: JUMPI v46ffc(0x6a9fc), v164

    Begin block 0x169
    prev=[0x15e], succ=[0x174, 0x6b3fc]
    =================================
    0x16a: v16a(0x7b103999) = CONST 
    0x16f: v16f = EQ v16a(0x7b103999), v34
    0x479fc: v479fc(0x6b3fc) = CONST 
    0x47a1c: JUMPI v479fc(0x6b3fc), v16f

    Begin block 0x174
    prev=[0x169], succ=[0x17f, 0x6bdfc]
    =================================
    0x175: v175(0x83315b6e) = CONST 
    0x17a: v17a = EQ v175(0x83315b6e), v34
    0x483fc: v483fc(0x6bdfc) = CONST 
    0x4841c: JUMPI v483fc(0x6bdfc), v17a

    Begin block 0x17f
    prev=[0x174], succ=[0x18a, 0x6c7fc]
    =================================
    0x180: v180(0x8544c52d) = CONST 
    0x185: v185 = EQ v180(0x8544c52d), v34
    0x48dfc: v48dfc(0x6c7fc) = CONST 
    0x48e1c: JUMPI v48dfc(0x6c7fc), v185

    Begin block 0x18a
    prev=[0x17f], succ=[0x195, 0x6d1fc]
    =================================
    0x18b: v18b(0x8da5cb5b) = CONST 
    0x190: v190 = EQ v18b(0x8da5cb5b), v34
    0x497fc: v497fc(0x6d1fc) = CONST 
    0x4981c: JUMPI v497fc(0x6d1fc), v190

    Begin block 0x195
    prev=[0x18a], succ=[0x1a0, 0x6dbfc]
    =================================
    0x196: v196(0x9232494e) = CONST 
    0x19b: v19b = EQ v196(0x9232494e), v34
    0x4a1fc: v4a1fc(0x6dbfc) = CONST 
    0x4a21c: JUMPI v4a1fc(0x6dbfc), v19b

    Begin block 0x1a0
    prev=[0x195], succ=[0x1ab, 0x6e5fc]
    =================================
    0x1a1: v1a1(0x9249993a) = CONST 
    0x1a6: v1a6 = EQ v1a1(0x9249993a), v34
    0x4abfc: v4abfc(0x6e5fc) = CONST 
    0x4ac1c: JUMPI v4abfc(0x6e5fc), v1a6

    Begin block 0x1ab
    prev=[0x1a0], succ=[0x1b6, 0x6effc]
    =================================
    0x1ac: v1ac(0x9390701c) = CONST 
    0x1b1: v1b1 = EQ v1ac(0x9390701c), v34
    0x4b5fc: v4b5fc(0x6effc) = CONST 
    0x4b61c: JUMPI v4b5fc(0x6effc), v1b1

    Begin block 0x1b6
    prev=[0x1ab], succ=[0x1c1, 0x6f9fc]
    =================================
    0x1b7: v1b7(0x9ace38c2) = CONST 
    0x1bc: v1bc = EQ v1b7(0x9ace38c2), v34
    0x4bffc: v4bffc(0x6f9fc) = CONST 
    0x4c01c: JUMPI v4bffc(0x6f9fc), v1bc

    Begin block 0x1c1
    prev=[0x1b6], succ=[0x1cc, 0x703fc]
    =================================
    0x1c2: v1c2(0xa50c326c) = CONST 
    0x1c7: v1c7 = EQ v1c2(0xa50c326c), v34
    0x4c9fc: v4c9fc(0x703fc) = CONST 
    0x4ca1c: JUMPI v4c9fc(0x703fc), v1c7

    Begin block 0x1cc
    prev=[0x1c1], succ=[0x1d7, 0x70dfc]
    =================================
    0x1cd: v1cd(0xa5c670ca) = CONST 
    0x1d2: v1d2 = EQ v1cd(0xa5c670ca), v34
    0x4d3fc: v4d3fc(0x70dfc) = CONST 
    0x4d41c: JUMPI v4d3fc(0x70dfc), v1d2

    Begin block 0x1d7
    prev=[0x1cc], succ=[0x1e2, 0x717fc]
    =================================
    0x1d8: v1d8(0xa8c36a90) = CONST 
    0x1dd: v1dd = EQ v1d8(0xa8c36a90), v34
    0x4ddfc: v4ddfc(0x717fc) = CONST 
    0x4de1c: JUMPI v4ddfc(0x717fc), v1dd

    Begin block 0x1e2
    prev=[0x1d7], succ=[0x1ed, 0x721fc]
    =================================
    0x1e3: v1e3(0xaafd6b76) = CONST 
    0x1e8: v1e8 = EQ v1e3(0xaafd6b76), v34
    0x4e7fc: v4e7fc(0x721fc) = CONST 
    0x4e81c: JUMPI v4e7fc(0x721fc), v1e8

    Begin block 0x1ed
    prev=[0x1e2], succ=[0x1f8, 0x72bfc]
    =================================
    0x1ee: v1ee(0xaf2b9618) = CONST 
    0x1f3: v1f3 = EQ v1ee(0xaf2b9618), v34
    0x4f1fc: v4f1fc(0x72bfc) = CONST 
    0x4f21c: JUMPI v4f1fc(0x72bfc), v1f3

    Begin block 0x1f8
    prev=[0x1ed], succ=[0x203, 0x735fc]
    =================================
    0x1f9: v1f9(0xaf6c0f60) = CONST 
    0x1fe: v1fe = EQ v1f9(0xaf6c0f60), v34
    0x4fbfc: v4fbfc(0x735fc) = CONST 
    0x4fc1c: JUMPI v4fbfc(0x735fc), v1fe

    Begin block 0x203
    prev=[0x1f8], succ=[0x20e, 0x73ffc]
    =================================
    0x204: v204(0xb4a176d3) = CONST 
    0x209: v209 = EQ v204(0xb4a176d3), v34
    0x505fc: v505fc(0x73ffc) = CONST 
    0x5061c: JUMPI v505fc(0x73ffc), v209

    Begin block 0x20e
    prev=[0x203], succ=[0x219, 0x749fc]
    =================================
    0x20f: v20f(0xbf28ece4) = CONST 
    0x214: v214 = EQ v20f(0xbf28ece4), v34
    0x50ffc: v50ffc(0x749fc) = CONST 
    0x5101c: JUMPI v50ffc(0x749fc), v214

    Begin block 0x219
    prev=[0x20e], succ=[0x224, 0x753fc]
    =================================
    0x21a: v21a(0xc4a8598e) = CONST 
    0x21f: v21f = EQ v21a(0xc4a8598e), v34
    0x519fc: v519fc(0x753fc) = CONST 
    0x51a1c: JUMPI v519fc(0x753fc), v21f

    Begin block 0x224
    prev=[0x219], succ=[0x22f, 0x75dfc]
    =================================
    0x225: v225(0xca27e011) = CONST 
    0x22a: v22a = EQ v225(0xca27e011), v34
    0x523fc: v523fc(0x75dfc) = CONST 
    0x5241c: JUMPI v523fc(0x75dfc), v22a

    Begin block 0x22f
    prev=[0x224], succ=[0x23a, 0x767fc]
    =================================
    0x230: v230(0xcc97b38f) = CONST 
    0x235: v235 = EQ v230(0xcc97b38f), v34
    0x52dfc: v52dfc(0x767fc) = CONST 
    0x52e1c: JUMPI v52dfc(0x767fc), v235

    Begin block 0x23a
    prev=[0x22f], succ=[0x245, 0x771fc]
    =================================
    0x23b: v23b(0xd4ee1d90) = CONST 
    0x240: v240 = EQ v23b(0xd4ee1d90), v34
    0x537fc: v537fc(0x771fc) = CONST 
    0x5381c: JUMPI v537fc(0x771fc), v240

    Begin block 0x245
    prev=[0x23a], succ=[0x250, 0x77bfc]
    =================================
    0x246: v246(0xdf68ab02) = CONST 
    0x24b: v24b = EQ v246(0xdf68ab02), v34
    0x541fc: v541fc(0x77bfc) = CONST 
    0x5421c: JUMPI v541fc(0x77bfc), v24b

    Begin block 0x250
    prev=[0x245], succ=[0x25b, 0x785fc]
    =================================
    0x251: v251(0xe1bb5133) = CONST 
    0x256: v256 = EQ v251(0xe1bb5133), v34
    0x54bfc: v54bfc(0x785fc) = CONST 
    0x54c1c: JUMPI v54bfc(0x785fc), v256

    Begin block 0x25b
    prev=[0x250], succ=[0x266, 0x78ffc]
    =================================
    0x25c: v25c(0xe36f8dc5) = CONST 
    0x261: v261 = EQ v25c(0xe36f8dc5), v34
    0x555fc: v555fc(0x78ffc) = CONST 
    0x5561c: JUMPI v555fc(0x78ffc), v261

    Begin block 0x266
    prev=[0x25b], succ=[0x271, 0x799fc]
    =================================
    0x267: v267(0xed1d73a6) = CONST 
    0x26c: v26c = EQ v267(0xed1d73a6), v34
    0x55ffc: v55ffc(0x799fc) = CONST 
    0x5601c: JUMPI v55ffc(0x799fc), v26c

    Begin block 0x271
    prev=[0x266], succ=[0x27c, 0x7a3fc]
    =================================
    0x272: v272(0xf2fde38b) = CONST 
    0x277: v277 = EQ v272(0xf2fde38b), v34
    0x569fc: v569fc(0x7a3fc) = CONST 
    0x56a1c: JUMPI v569fc(0x7a3fc), v277

    Begin block 0x27c
    prev=[0x271], succ=[0x287, 0x7adfc]
    =================================
    0x27d: v27d(0xf7385f76) = CONST 
    0x282: v282 = EQ v27d(0xf7385f76), v34
    0x573fc: v573fc(0x7adfc) = CONST 
    0x5741c: JUMPI v573fc(0x7adfc), v282

    Begin block 0x287
    prev=[0x27c], succ=[0x292, 0x7b7fc]
    =================================
    0x288: v288(0xfa1c594e) = CONST 
    0x28d: v28d = EQ v288(0xfa1c594e), v34
    0x57dfc: v57dfc(0x7b7fc) = CONST 
    0x57e1c: JUMPI v57dfc(0x7b7fc), v28d

    Begin block 0x292
    prev=[0x287], succ=[0x591fc, 0x7c1fc]
    =================================
    0x293: v293(0xfbb24692) = CONST 
    0x298: v298 = EQ v293(0xfbb24692), v34
    0x587fc: v587fc(0x7c1fc) = CONST 
    0x5881c: JUMPI v587fc(0x7c1fc), v298

    Begin block 0x591fc
    prev=[0x0, 0x292], succ=[]
    =================================
    0x5921c: v5921c(0x29d) = CONST 
    0x5923c: CALLPRIVATE v5921c(0x29d)

    Begin block 0x7c1fc
    prev=[0x292], succ=[]
    =================================
    0x7c21c: v7c21c(0x8a5) = CONST 
    0x7c23c: CALLPRIVATE v7c21c(0x8a5)

    Begin block 0x7b7fc
    prev=[0x287], succ=[]
    =================================
    0x7b81c: v7b81c(0x88b) = CONST 
    0x7b83c: CALLPRIVATE v7b81c(0x88b)

    Begin block 0x7adfc
    prev=[0x27c], succ=[]
    =================================
    0x7ae1c: v7ae1c(0x876) = CONST 
    0x7ae3c: CALLPRIVATE v7ae1c(0x876)

    Begin block 0x7a3fc
    prev=[0x271], succ=[]
    =================================
    0x7a41c: v7a41c(0x855) = CONST 
    0x7a43c: CALLPRIVATE v7a41c(0x855)

    Begin block 0x799fc
    prev=[0x266], succ=[]
    =================================
    0x79a1c: v79a1c(0x83b) = CONST 
    0x79a3c: CALLPRIVATE v79a1c(0x83b)

    Begin block 0x78ffc
    prev=[0x25b], succ=[]
    =================================
    0x7901c: v7901c(0x823) = CONST 
    0x7903c: CALLPRIVATE v7901c(0x823)

    Begin block 0x785fc
    prev=[0x250], succ=[]
    =================================
    0x7861c: v7861c(0x7fd) = CONST 
    0x7863c: CALLPRIVATE v7861c(0x7fd)

    Begin block 0x77bfc
    prev=[0x245], succ=[]
    =================================
    0x77c1c: v77c1c(0x7e5) = CONST 
    0x77c3c: CALLPRIVATE v77c1c(0x7e5)

    Begin block 0x771fc
    prev=[0x23a], succ=[]
    =================================
    0x7721c: v7721c(0x7d0) = CONST 
    0x7723c: CALLPRIVATE v7721c(0x7d0)

    Begin block 0x767fc
    prev=[0x22f], succ=[]
    =================================
    0x7681c: v7681c(0x7bb) = CONST 
    0x7683c: CALLPRIVATE v7681c(0x7bb)

    Begin block 0x75dfc
    prev=[0x224], succ=[]
    =================================
    0x75e1c: v75e1c(0x7a6) = CONST 
    0x75e3c: CALLPRIVATE v75e1c(0x7a6)

    Begin block 0x753fc
    prev=[0x219], succ=[]
    =================================
    0x7541c: v7541c(0x791) = CONST 
    0x7543c: CALLPRIVATE v7541c(0x791)

    Begin block 0x749fc
    prev=[0x20e], succ=[]
    =================================
    0x74a1c: v74a1c(0x779) = CONST 
    0x74a3c: CALLPRIVATE v74a1c(0x779)

    Begin block 0x73ffc
    prev=[0x203], succ=[]
    =================================
    0x7401c: v7401c(0x764) = CONST 
    0x7403c: CALLPRIVATE v7401c(0x764)

    Begin block 0x735fc
    prev=[0x1f8], succ=[]
    =================================
    0x7361c: v7361c(0x74f) = CONST 
    0x7363c: CALLPRIVATE v7361c(0x74f)

    Begin block 0x72bfc
    prev=[0x1ed], succ=[]
    =================================
    0x72c1c: v72c1c(0x737) = CONST 
    0x72c3c: CALLPRIVATE v72c1c(0x737)

    Begin block 0x721fc
    prev=[0x1e2], succ=[]
    =================================
    0x7221c: v7221c(0x713) = CONST 
    0x7223c: CALLPRIVATE v7221c(0x713)

    Begin block 0x717fc
    prev=[0x1d7], succ=[]
    =================================
    0x7181c: v7181c(0x6fe) = CONST 
    0x7183c: CALLPRIVATE v7181c(0x6fe)

    Begin block 0x70dfc
    prev=[0x1cc], succ=[]
    =================================
    0x70e1c: v70e1c(0x6e4) = CONST 
    0x70e3c: CALLPRIVATE v70e1c(0x6e4)

    Begin block 0x703fc
    prev=[0x1c1], succ=[]
    =================================
    0x7041c: v7041c(0x6cc) = CONST 
    0x7043c: CALLPRIVATE v7041c(0x6cc)

    Begin block 0x6f9fc
    prev=[0x1b6], succ=[]
    =================================
    0x6fa1c: v6fa1c(0x67c) = CONST 
    0x6fa3c: CALLPRIVATE v6fa1c(0x67c)

    Begin block 0x6effc
    prev=[0x1ab], succ=[]
    =================================
    0x6f01c: v6f01c(0x667) = CONST 
    0x6f03c: CALLPRIVATE v6f01c(0x667)

    Begin block 0x6e5fc
    prev=[0x1a0], succ=[]
    =================================
    0x6e61c: v6e61c(0x652) = CONST 
    0x6e63c: CALLPRIVATE v6e61c(0x652)

    Begin block 0x6dbfc
    prev=[0x195], succ=[]
    =================================
    0x6dc1c: v6dc1c(0x63d) = CONST 
    0x6dc3c: CALLPRIVATE v6dc1c(0x63d)

    Begin block 0x6d1fc
    prev=[0x18a], succ=[]
    =================================
    0x6d21c: v6d21c(0x628) = CONST 
    0x6d23c: CALLPRIVATE v6d21c(0x628)

    Begin block 0x6c7fc
    prev=[0x17f], succ=[]
    =================================
    0x6c81c: v6c81c(0x604) = CONST 
    0x6c83c: CALLPRIVATE v6c81c(0x604)

    Begin block 0x6bdfc
    prev=[0x174], succ=[]
    =================================
    0x6be1c: v6be1c(0x5ef) = CONST 
    0x6be3c: CALLPRIVATE v6be1c(0x5ef)

    Begin block 0x6b3fc
    prev=[0x169], succ=[]
    =================================
    0x6b41c: v6b41c(0x5da) = CONST 
    0x6b43c: CALLPRIVATE v6b41c(0x5da)

    Begin block 0x6a9fc
    prev=[0x15e], succ=[]
    =================================
    0x6aa1c: v6aa1c(0x5c5) = CONST 
    0x6aa3c: CALLPRIVATE v6aa1c(0x5c5)

    Begin block 0x69ffc
    prev=[0x153], succ=[]
    =================================
    0x6a01c: v6a01c(0x5b0) = CONST 
    0x6a03c: CALLPRIVATE v6a01c(0x5b0)

    Begin block 0x695fc
    prev=[0x148], succ=[]
    =================================
    0x6961c: v6961c(0x598) = CONST 
    0x6963c: CALLPRIVATE v6961c(0x598)

    Begin block 0x68bfc
    prev=[0x13d], succ=[]
    =================================
    0x68c1c: v68c1c(0x56b) = CONST 
    0x68c3c: CALLPRIVATE v68c1c(0x56b)

    Begin block 0x681fc
    prev=[0x132], succ=[]
    =================================
    0x6821c: v6821c(0x556) = CONST 
    0x6823c: CALLPRIVATE v6821c(0x556)

    Begin block 0x677fc
    prev=[0x127], succ=[]
    =================================
    0x6781c: v6781c(0x541) = CONST 
    0x6783c: CALLPRIVATE v6781c(0x541)

    Begin block 0x66dfc
    prev=[0x11c], succ=[]
    =================================
    0x66e1c: v66e1c(0x52c) = CONST 
    0x66e3c: CALLPRIVATE v66e1c(0x52c)

    Begin block 0x663fc
    prev=[0x111], succ=[]
    =================================
    0x6641c: v6641c(0x502) = CONST 
    0x6643c: CALLPRIVATE v6641c(0x502)

    Begin block 0x659fc
    prev=[0x106], succ=[]
    =================================
    0x65a1c: v65a1c(0x4ed) = CONST 
    0x65a3c: CALLPRIVATE v65a1c(0x4ed)

    Begin block 0x64ffc
    prev=[0xfb], succ=[]
    =================================
    0x6501c: v6501c(0x4c1) = CONST 
    0x6503c: CALLPRIVATE v6501c(0x4c1)

    Begin block 0x645fc
    prev=[0xf0], succ=[]
    =================================
    0x6461c: v6461c(0x4ac) = CONST 
    0x6463c: CALLPRIVATE v6461c(0x4ac)

    Begin block 0x63bfc
    prev=[0xe5], succ=[]
    =================================
    0x63c1c: v63c1c(0x497) = CONST 
    0x63c3c: CALLPRIVATE v63c1c(0x497)

    Begin block 0x631fc
    prev=[0xda], succ=[]
    =================================
    0x6321c: v6321c(0x482) = CONST 
    0x6323c: CALLPRIVATE v6321c(0x482)

    Begin block 0x627fc
    prev=[0xcf], succ=[]
    =================================
    0x6281c: v6281c(0x46d) = CONST 
    0x6283c: CALLPRIVATE v6281c(0x46d)

    Begin block 0x61dfc
    prev=[0xc4], succ=[]
    =================================
    0x61e1c: v61e1c(0x44f) = CONST 
    0x61e3c: CALLPRIVATE v61e1c(0x44f)

    Begin block 0x613fc
    prev=[0xb9], succ=[]
    =================================
    0x6141c: v6141c(0x42e) = CONST 
    0x6143c: CALLPRIVATE v6141c(0x42e)

    Begin block 0x609fc
    prev=[0xae], succ=[]
    =================================
    0x60a1c: v60a1c(0x40d) = CONST 
    0x60a3c: CALLPRIVATE v60a1c(0x40d)

    Begin block 0x5fffc
    prev=[0xa3], succ=[]
    =================================
    0x6001c: v6001c(0x3f8) = CONST 
    0x6003c: CALLPRIVATE v6001c(0x3f8)

    Begin block 0x5f5fc
    prev=[0x98], succ=[]
    =================================
    0x5f61c: v5f61c(0x3cf) = CONST 
    0x5f63c: CALLPRIVATE v5f61c(0x3cf)

    Begin block 0x5ebfc
    prev=[0x8d], succ=[]
    =================================
    0x5ec1c: v5ec1c(0x3ba) = CONST 
    0x5ec3c: CALLPRIVATE v5ec1c(0x3ba)

    Begin block 0x5e1fc
    prev=[0x82], succ=[]
    =================================
    0x5e21c: v5e21c(0x3a5) = CONST 
    0x5e23c: CALLPRIVATE v5e21c(0x3a5)

    Begin block 0x5d7fc
    prev=[0x77], succ=[]
    =================================
    0x5d81c: v5d81c(0x390) = CONST 
    0x5d83c: CALLPRIVATE v5d81c(0x390)

    Begin block 0x5cdfc
    prev=[0x6c], succ=[]
    =================================
    0x5ce1c: v5ce1c(0x37b) = CONST 
    0x5ce3c: CALLPRIVATE v5ce1c(0x37b)

    Begin block 0x5c3fc
    prev=[0x61], succ=[]
    =================================
    0x5c41c: v5c41c(0x366) = CONST 
    0x5c43c: CALLPRIVATE v5c41c(0x366)

    Begin block 0x5b9fc
    prev=[0x56], succ=[]
    =================================
    0x5ba1c: v5ba1c(0x351) = CONST 
    0x5ba3c: CALLPRIVATE v5ba1c(0x351)

    Begin block 0x5affc
    prev=[0x4b], succ=[]
    =================================
    0x5b01c: v5b01c(0x32a) = CONST 
    0x5b03c: CALLPRIVATE v5b01c(0x32a)

    Begin block 0x5a5fc
    prev=[0x40], succ=[]
    =================================
    0x5a61c: v5a61c(0x2d3) = CONST 
    0x5a63c: CALLPRIVATE v5a61c(0x2d3)

    Begin block 0x59bfc
    prev=[0xd], succ=[]
    =================================
    0x59c1c: v59c1c(0x2a2) = CONST 
    0x59c3c: CALLPRIVATE v59c1c(0x2a2)

}

function 0x112a(v112aarg0, v112aarg1, v112aarg2, v112aarg3, v112aarg4, v112aarg5) private {
    Begin block 0x112a
    prev=[], succ=[0x1144, 0x1148]
    =================================
    0x112b: v112b = CALLER 
    0x112c: v112c(0x0) = CONST 
    0x1130: MSTORE v112c(0x0), v112b
    0x1131: v1131(0x12) = CONST 
    0x1133: v1133(0x20) = CONST 
    0x1135: MSTORE v1133(0x20), v1131(0x12)
    0x1136: v1136(0x40) = CONST 
    0x1139: v1139 = SHA3 v112c(0x0), v1136(0x40)
    0x113a: v113a = SLOAD v1139
    0x113b: v113b(0xff) = CONST 
    0x113d: v113d = AND v113b(0xff), v113a
    0x113e: v113e = ISZERO v113d
    0x113f: v113f = ISZERO v113e
    0x1140: v1140(0x1148) = CONST 
    0x1143: JUMPI v1140(0x1148), v113f

    Begin block 0x1144
    prev=[0x112a], succ=[]
    =================================
    0x1144: v1144(0x0) = CONST 
    0x1147: REVERT v1144(0x0), v1144(0x0)

    Begin block 0x1148
    prev=[0x112a], succ=[0x115c, 0x1160]
    =================================
    0x1149: v1149(0xe) = CONST 
    0x114b: v114b = SLOAD v1149(0xe)
    0x114c: v114c(0xa8) = CONST 
    0x114e: v114e(0x2) = CONST 
    0x1150: v1150(0x1000000000000000000000000000000000000000000) = EXP v114e(0x2), v114c(0xa8)
    0x1152: v1152 = DIV v114b, v1150(0x1000000000000000000000000000000000000000000)
    0x1153: v1153(0xff) = CONST 
    0x1155: v1155 = AND v1153(0xff), v1152
    0x1156: v1156 = ISZERO v1155
    0x1157: v1157 = ISZERO v1156
    0x1158: v1158(0x1160) = CONST 
    0x115b: JUMPI v1158(0x1160), v1157

    Begin block 0x115c
    prev=[0x1148], succ=[]
    =================================
    0x115c: v115c(0x0) = CONST 
    0x115f: REVERT v115c(0x0), v115c(0x0)

    Begin block 0x1160
    prev=[0x1148], succ=[0x1183, 0x1187]
    =================================
    0x1161: v1161(0x0) = CONST 
    0x1165: MSTORE v1161(0x0), v112aarg3
    0x1166: v1166(0x11) = CONST 
    0x1168: v1168(0x20) = CONST 
    0x116c: MSTORE v1168(0x20), v1166(0x11)
    0x116d: v116d(0x40) = CONST 
    0x1171: v1171 = SHA3 v1161(0x0), v116d(0x40)
    0x1172: v1172 = CALLER 
    0x1174: MSTORE v1161(0x0), v1172
    0x1177: MSTORE v1168(0x20), v1171
    0x1179: v1179 = SHA3 v1161(0x0), v116d(0x40)
    0x117a: v117a = SLOAD v1179
    0x117b: v117b(0xff) = CONST 
    0x117d: v117d = AND v117b(0xff), v117a
    0x117e: v117e = ISZERO v117d
    0x117f: v117f(0x1187) = CONST 
    0x1182: JUMPI v117f(0x1187), v117e

    Begin block 0x1183
    prev=[0x1160], succ=[]
    =================================
    0x1183: v1183(0x0) = CONST 
    0x1186: REVERT v1183(0x0), v1183(0x0)

    Begin block 0x1187
    prev=[0x1160], succ=[0x11cc, 0x1235]
    =================================
    0x1189: v1189(0x0) = CONST 
    0x118d: MSTORE v1189(0x0), v112aarg3
    0x118e: v118e(0x11) = CONST 
    0x1190: v1190(0x20) = CONST 
    0x1194: MSTORE v1190(0x20), v118e(0x11)
    0x1195: v1195(0x40) = CONST 
    0x1199: v1199 = SHA3 v1189(0x0), v1195(0x40)
    0x119a: v119a = CALLER 
    0x119c: MSTORE v1189(0x0), v119a
    0x119e: MSTORE v1190(0x20), v1199
    0x11a1: v11a1 = SHA3 v1189(0x0), v1195(0x40)
    0x11a3: v11a3 = SLOAD v11a1
    0x11a4: v11a4(0xff) = CONST 
    0x11a6: v11a6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v11a4(0xff)
    0x11a7: v11a7 = AND v11a6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v11a3
    0x11a8: v11a8(0x1) = CONST 
    0x11aa: v11aa = OR v11a8(0x1), v11a7
    0x11ac: SSTORE v11a1, v11aa
    0x11af: MSTORE v1189(0x0), v112aarg3
    0x11b0: v11b0(0xf) = CONST 
    0x11b4: MSTORE v1190(0x20), v11b0(0xf)
    0x11b6: v11b6 = SHA3 v1189(0x0), v1195(0x40)
    0x11b7: v11b7(0x2) = CONST 
    0x11ba: v11ba = ADD v11b6, v11b7(0x2)
    0x11bb: v11bb = SLOAD v11ba
    0x11bc: v11bc(0xa0) = CONST 
    0x11be: v11be(0x2) = CONST 
    0x11c0: v11c0(0x10000000000000000000000000000000000000000) = EXP v11be(0x2), v11bc(0xa0)
    0x11c2: v11c2 = DIV v11bb, v11c0(0x10000000000000000000000000000000000000000)
    0x11c3: v11c3(0xff) = CONST 
    0x11c5: v11c5 = AND v11c3(0xff), v11c2
    0x11c6: v11c6 = ISZERO v11c5
    0x11c7: v11c7 = ISZERO v11c6
    0x11c8: v11c8(0x1235) = CONST 
    0x11cb: JUMPI v11c8(0x1235), v11c7

    Begin block 0x11cc
    prev=[0x1187], succ=[0x1206, 0x1230]
    =================================
    0x11cc: v11cc(0x2) = CONST 
    0x11cf: v11cf = ADD v11b6, v11cc(0x2)
    0x11d1: v11d1 = SLOAD v11cf
    0x11d2: v11d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11e7: v11e7(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v11d2(0xffffffffffffffffffffffffffffffffffffffff)
    0x11e8: v11e8 = AND v11e7(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v11d1
    0x11e9: v11e9(0x1) = CONST 
    0x11eb: v11eb(0xa0) = CONST 
    0x11ed: v11ed(0x2) = CONST 
    0x11ef: v11ef(0x10000000000000000000000000000000000000000) = EXP v11ed(0x2), v11eb(0xa0)
    0x11f0: v11f0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11ef(0x10000000000000000000000000000000000000000), v11e9(0x1)
    0x11f2: v11f2 = AND v112aarg2, v11f0(0xffffffffffffffffffffffffffffffffffffffff)
    0x11f3: v11f3 = OR v11f2, v11e8
    0x11f5: SSTORE v11cf, v11f3
    0x11f8: SSTORE v11b6, v112aarg1
    0x11f9: v11f9(0x1) = CONST 
    0x11fc: v11fc = ADD v11b6, v11f9(0x1)
    0x11ff: SSTORE v11fc, v112aarg4
    0x1201: v1201 = ISZERO v112aarg0
    0x1202: v1202(0x1230) = CONST 
    0x1205: JUMPI v1202(0x1230), v1201

    Begin block 0x1206
    prev=[0x11cc], succ=[0x121a, 0x121e]
    =================================
    0x1206: v1206(0x0) = CONST 
    0x120a: MSTORE v1206(0x0), v112aarg0
    0x120b: v120b(0x10) = CONST 
    0x120d: v120d(0x20) = CONST 
    0x120f: MSTORE v120d(0x20), v120b(0x10)
    0x1210: v1210(0x40) = CONST 
    0x1213: v1213 = SHA3 v1206(0x0), v1210(0x40)
    0x1214: v1214 = SLOAD v1213
    0x1215: v1215 = ISZERO v1214
    0x1216: v1216(0x121e) = CONST 
    0x1219: JUMPI v1216(0x121e), v1215

    Begin block 0x121a
    prev=[0x1206], succ=[]
    =================================
    0x121a: v121a(0x0) = CONST 
    0x121d: REVERT v121a(0x0), v121a(0x0)

    Begin block 0x121e
    prev=[0x1206], succ=[0x1230]
    =================================
    0x121f: v121f(0x0) = CONST 
    0x1223: MSTORE v121f(0x0), v112aarg0
    0x1224: v1224(0x10) = CONST 
    0x1226: v1226(0x20) = CONST 
    0x1228: MSTORE v1226(0x20), v1224(0x10)
    0x1229: v1229(0x40) = CONST 
    0x122c: v122c = SHA3 v121f(0x0), v1229(0x40)
    0x122f: SSTORE v122c, v112aarg3
    0x7264: v7264(0x1230) = CONST 
    0x7284: JUMP v7264(0x1230)

    Begin block 0x1230
    prev=[0x11cc, 0x121e], succ=[0x128e]
    =================================
    0x1231: v1231(0x128e) = CONST 
    0x1234: JUMP v1231(0x128e)

    Begin block 0x128e
    prev=[0x126e, 0x1275, 0x1230], succ=[0x1336, 0x1aabf]
    =================================
    0x128f: v128f(0x2) = CONST 
    0x1292: v1292 = ADD v11b6, v128f(0x2)
    0x1294: v1294 = SLOAD v1292
    0x1295: v1295(0x1) = CONST 
    0x1297: v1297(0xff) = CONST 
    0x1299: v1299(0xa0) = CONST 
    0x129b: v129b(0x2) = CONST 
    0x129d: v129d(0x10000000000000000000000000000000000000000) = EXP v129b(0x2), v1299(0xa0)
    0x12a0: v12a0 = DIV v1294, v129d(0x10000000000000000000000000000000000000000)
    0x12a2: v12a2 = AND v1297(0xff), v12a0
    0x12a6: v12a6 = ADD v12a2, v1295(0x1)
    0x12a7: v12a7 = AND v12a6, v1297(0xff)
    0x12a8: v12a8 = MUL v12a7, v129d(0x10000000000000000000000000000000000000000)
    0x12a9: v12a9(0xff0000000000000000000000000000000000000000) = CONST 
    0x12bf: v12bf(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v12a9(0xff0000000000000000000000000000000000000000)
    0x12c2: v12c2 = AND v1294, v12bf(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff)
    0x12c3: v12c3 = OR v12c2, v12a8
    0x12c5: SSTORE v1292, v12c3
    0x12c6: v12c6(0x40) = CONST 
    0x12c9: v12c9 = MLOAD v12c6(0x40)
    0x12cc: MSTORE v12c9, v112aarg4
    0x12cd: v12cd(0x20) = CONST 
    0x12d0: v12d0 = ADD v12c9, v12cd(0x20)
    0x12d3: MSTORE v12d0, v112aarg3
    0x12d4: v12d4(0x1) = CONST 
    0x12d6: v12d6(0xa0) = CONST 
    0x12d8: v12d8(0x2) = CONST 
    0x12da: v12da(0x10000000000000000000000000000000000000000) = EXP v12d8(0x2), v12d6(0xa0)
    0x12db: v12db(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12da(0x10000000000000000000000000000000000000000), v12d4(0x1)
    0x12dd: v12dd = AND v112aarg2, v12db(0xffffffffffffffffffffffffffffffffffffffff)
    0x12e0: v12e0 = ADD v12c6(0x40), v12c9
    0x12e1: MSTORE v12e0, v12dd
    0x12e2: v12e2(0x60) = CONST 
    0x12e5: v12e5 = ADD v12c9, v12e2(0x60)
    0x12e8: MSTORE v12e5, v112aarg1
    0x12e9: v12e9(0x80) = CONST 
    0x12ec: v12ec = ADD v12c9, v12e9(0x80)
    0x12ef: MSTORE v12ec, v112aarg0
    0x12f1: v12f1 = MLOAD v12c6(0x40)
    0x12f2: v12f2 = CALLER 
    0x12f4: v12f4(0x5e77831e701760f7f4a1e61a8e9834d773b52c45d91ba9006b7d2afb7a144739) = CONST 
    0x1319: v1319 = SUB v12c9, v12f1
    0x131a: v131a(0xa0) = CONST 
    0x131c: v131c = ADD v131a(0xa0), v1319
    0x131e: LOG2 v12f1, v131c, v12f4(0x5e77831e701760f7f4a1e61a8e9834d773b52c45d91ba9006b7d2afb7a144739), v12f2
    0x131f: v131f(0xa) = CONST 
    0x1321: v1321 = SLOAD v131f(0xa)
    0x1322: v1322(0x2) = CONST 
    0x1325: v1325 = ADD v11b6, v1322(0x2)
    0x1326: v1326 = SLOAD v1325
    0x1327: v1327(0xa0) = CONST 
    0x1329: v1329(0x2) = CONST 
    0x132b: v132b(0x10000000000000000000000000000000000000000) = EXP v1329(0x2), v1327(0xa0)
    0x132d: v132d = DIV v1326, v132b(0x10000000000000000000000000000000000000000)
    0x132e: v132e(0xff) = CONST 
    0x1330: v1330 = AND v132e(0xff), v132d
    0x1331: v1331 = LT v1330, v1321
    0x1332: v1332(0x1aabf) = CONST 
    0x1335: JUMPI v1332(0x1aabf), v1331

    Begin block 0x1336
    prev=[0x128e], succ=[0x1357, 0x135b]
    =================================
    0x1336: v1336(0x0) = CONST 
    0x133a: MSTORE v1336(0x0), v112aarg3
    0x133b: v133b(0xf) = CONST 
    0x133d: v133d(0x20) = CONST 
    0x133f: MSTORE v133d(0x20), v133b(0xf)
    0x1340: v1340(0x40) = CONST 
    0x1343: v1343 = SHA3 v1336(0x0), v1340(0x40)
    0x1344: v1344(0x2) = CONST 
    0x1346: v1346 = ADD v1344(0x2), v1343
    0x1347: v1347 = SLOAD v1346
    0x1348: v1348(0xa8) = CONST 
    0x134a: v134a(0x2) = CONST 
    0x134c: v134c(0x1000000000000000000000000000000000000000000) = EXP v134a(0x2), v1348(0xa8)
    0x134e: v134e = DIV v1347, v134c(0x1000000000000000000000000000000000000000000)
    0x134f: v134f(0xff) = CONST 
    0x1351: v1351 = AND v134f(0xff), v134e
    0x1352: v1352 = ISZERO v1351
    0x1353: v1353(0x135b) = CONST 
    0x1356: JUMPI v1353(0x135b), v1352

    Begin block 0x1357
    prev=[0x1336], succ=[]
    =================================
    0x1357: v1357(0x0) = CONST 
    0x135a: REVERT v1357(0x0), v1357(0x0)

    Begin block 0x135b
    prev=[0x1336], succ=[0x19d8]
    =================================
    0x135c: v135c(0x0) = CONST 
    0x1360: MSTORE v135c(0x0), v112aarg3
    0x1361: v1361(0xf) = CONST 
    0x1363: v1363(0x20) = CONST 
    0x1367: MSTORE v1363(0x20), v1361(0xf)
    0x1368: v1368(0x40) = CONST 
    0x136d: v136d = SHA3 v135c(0x0), v1368(0x40)
    0x136e: v136e(0x2) = CONST 
    0x1370: v1370 = ADD v136e(0x2), v136d
    0x1372: v1372 = SLOAD v1370
    0x1373: v1373(0xff000000000000000000000000000000000000000000) = CONST 
    0x138a: v138a(0xffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffff) = NOT v1373(0xff000000000000000000000000000000000000000000)
    0x138b: v138b = AND v138a(0xffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffff), v1372
    0x138c: v138c(0xa8) = CONST 
    0x138e: v138e(0x2) = CONST 
    0x1390: v1390(0x1000000000000000000000000000000000000000000) = EXP v138e(0x2), v138c(0xa8)
    0x1391: v1391 = OR v1390(0x1000000000000000000000000000000000000000000), v138b
    0x1393: SSTORE v1370, v1391
    0x1395: v1395 = MLOAD v1368(0x40)
    0x1396: v1396(0x1) = CONST 
    0x1398: v1398(0xa0) = CONST 
    0x139a: v139a(0x2) = CONST 
    0x139c: v139c(0x10000000000000000000000000000000000000000) = EXP v139a(0x2), v1398(0xa0)
    0x139d: v139d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v139c(0x10000000000000000000000000000000000000000), v1396(0x1)
    0x139f: v139f = AND v112aarg2, v139d(0xffffffffffffffffffffffffffffffffffffffff)
    0x13a1: MSTORE v1395, v139f
    0x13a4: v13a4 = ADD v1395, v1363(0x20)
    0x13a7: MSTORE v13a4, v112aarg0
    0x13a9: v13a9 = MLOAD v1368(0x40)
    0x13aa: v13aa(0xd87906b7fce534fc5e6dde30064e777d92d0aaf3a28c72315de8ef2e4134dfef) = CONST 
    0x13cf: v13cf = SUB v1395, v13a9
    0x13d2: v13d2 = ADD v1368(0x40), v13cf
    0x13d4: LOG1 v13a9, v13d2, v13aa(0xd87906b7fce534fc5e6dde30064e777d92d0aaf3a28c72315de8ef2e4134dfef)
    0x13d5: v13d5(0x1aae6) = CONST 
    0x13da: v13da(0x19d8) = CONST 
    0x13dd: JUMP v13da(0x19d8)

    Begin block 0x19d8
    prev=[0x135b], succ=[0x19e2]
    =================================
    0x19d9: v19d9(0x0) = CONST 
    0x19db: v19db(0x19e2) = CONST 
    0x19de: v19de(0xb22) = CONST 
    0x19e1: v19e1_0 = CALLPRIVATE v19de(0xb22), v19db(0x19e2)

    Begin block 0x19e2
    prev=[0x19d8], succ=[0x19f1, 0x19f6]
    =================================
    0x19e5: v19e5(0x4) = CONST 
    0x19e7: v19e7 = SLOAD v19e5(0x4)
    0x19e9: v19e9 = LT v112aarg1, v19e7
    0x19ea: v19ea = ISZERO v19e9
    0x19ec: v19ec = ISZERO v19ea
    0x19ed: v19ed(0x19f6) = CONST 
    0x19f0: JUMPI v19ed(0x19f6), v19ec

    Begin block 0x19f1
    prev=[0x19e2], succ=[0x19f6]
    =================================
    0x19f4: v19f4 = GT v112aarg1, v19e1_0
    0x19f5: v19f5 = ISZERO v19f4
    0x9a64: v9a64(0x19f6) = CONST 
    0x9a84: JUMP v9a64(0x19f6)

    Begin block 0x19f6
    prev=[0x19e2, 0x19f1], succ=[0x19fd, 0x1a01]
    =================================
    0x19f6_0x0: v19f6_0 = PHI v19ea, v19f5
    0x19f7: v19f7 = ISZERO v19f6_0
    0x19f8: v19f8 = ISZERO v19f7
    0x19f9: v19f9(0x1a01) = CONST 
    0x19fc: JUMPI v19f9(0x1a01), v19f8

    Begin block 0x19fd
    prev=[0x19f6], succ=[]
    =================================
    0x19fd: v19fd(0x0) = CONST 
    0x1a00: REVERT v19fd(0x0), v19fd(0x0)

    Begin block 0x1a01
    prev=[0x19f6], succ=[0x1a11]
    =================================
    0x1a02: v1a02(0x1a11) = CONST 
    0x1a07: v1a07(0xffffffff) = CONST 
    0x1a0c: v1a0c(0x18bf) = CONST 
    0x1a0f: v1a0f(0x18bf) = AND v1a0c(0x18bf), v1a07(0xffffffff)
    0x1a10: v1a10_0 = CALLPRIVATE v1a0f(0x18bf), v112aarg1, v19e1_0, v1a02(0x1a11)

    Begin block 0x1a11
    prev=[0x1a01], succ=[0x1a83, 0x1a87]
    =================================
    0x1a12: v1a12(0x6) = CONST 
    0x1a14: SSTORE v1a12(0x6), v1a10_0
    0x1a15: v1a15 = NUMBER 
    0x1a16: v1a16(0x9) = CONST 
    0x1a18: SSTORE v1a16(0x9), v1a15
    0x1a19: v1a19(0xe) = CONST 
    0x1a1b: v1a1b = SLOAD v1a19(0xe)
    0x1a1c: v1a1c(0x40) = CONST 
    0x1a1f: v1a1f = MLOAD v1a1c(0x40)
    0x1a20: v1a20(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = CONST 
    0x1a42: MSTORE v1a1f, v1a20(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x1a43: v1a43(0x1) = CONST 
    0x1a45: v1a45(0xa0) = CONST 
    0x1a47: v1a47(0x2) = CONST 
    0x1a49: v1a49(0x10000000000000000000000000000000000000000) = EXP v1a47(0x2), v1a45(0xa0)
    0x1a4a: v1a4a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a49(0x10000000000000000000000000000000000000000), v1a43(0x1)
    0x1a4d: v1a4d = AND v1a4a(0xffffffffffffffffffffffffffffffffffffffff), v112aarg2
    0x1a4e: v1a4e(0x4) = CONST 
    0x1a51: v1a51 = ADD v1a1f, v1a4e(0x4)
    0x1a52: MSTORE v1a51, v1a4d
    0x1a53: v1a53(0x24) = CONST 
    0x1a56: v1a56 = ADD v1a1f, v1a53(0x24)
    0x1a59: MSTORE v1a56, v112aarg1
    0x1a5b: v1a5b = MLOAD v1a1c(0x40)
    0x1a5f: v1a5f = AND v1a1b, v1a4a(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a61: v1a61(0xa9059cbb) = CONST 
    0x1a67: v1a67(0x44) = CONST 
    0x1a6b: v1a6b = ADD v1a1f, v1a67(0x44)
    0x1a6d: v1a6d(0x20) = CONST 
    0x1a74: v1a74 = SUB v1a1f, v1a5b
    0x1a75: v1a75 = ADD v1a74, v1a67(0x44)
    0x1a77: v1a77(0x0) = CONST 
    0x1a7b: v1a7b = EXTCODESIZE v1a5f
    0x1a7c: v1a7c = ISZERO v1a7b
    0x1a7e: v1a7e = ISZERO v1a7c
    0x1a7f: v1a7f(0x1a87) = CONST 
    0x1a82: JUMPI v1a7f(0x1a87), v1a7e

    Begin block 0x1a83
    prev=[0x1a11], succ=[]
    =================================
    0x1a83: v1a83(0x0) = CONST 
    0x1a86: REVERT v1a83(0x0), v1a83(0x0)

    Begin block 0x1a87
    prev=[0x1a11], succ=[0x1a92, 0x1a9b]
    =================================
    0x1a89: v1a89 = GAS 
    0x1a8a: v1a8a = CALL v1a89, v1a5f, v1a77(0x0), v1a5b, v1a75, v1a5b, v1a6d(0x20)
    0x1a8b: v1a8b = ISZERO v1a8a
    0x1a8d: v1a8d = ISZERO v1a8b
    0x1a8e: v1a8e(0x1a9b) = CONST 
    0x1a91: JUMPI v1a8e(0x1a9b), v1a8d

    Begin block 0x1a92
    prev=[0x1a87], succ=[]
    =================================
    0x1a92: v1a92 = RETURNDATASIZE 
    0x1a93: v1a93(0x0) = CONST 
    0x1a96: RETURNDATACOPY v1a93(0x0), v1a93(0x0), v1a92
    0x1a97: v1a97 = RETURNDATASIZE 
    0x1a98: v1a98(0x0) = CONST 
    0x1a9a: REVERT v1a98(0x0), v1a97

    Begin block 0x1a9b
    prev=[0x1a87], succ=[0x1aad, 0x1ab1]
    =================================
    0x1aa0: v1aa0(0x40) = CONST 
    0x1aa2: v1aa2 = MLOAD v1aa0(0x40)
    0x1aa3: v1aa3 = RETURNDATASIZE 
    0x1aa4: v1aa4(0x20) = CONST 
    0x1aa7: v1aa7 = LT v1aa3, v1aa4(0x20)
    0x1aa8: v1aa8 = ISZERO v1aa7
    0x1aa9: v1aa9(0x1ab1) = CONST 
    0x1aac: JUMPI v1aa9(0x1ab1), v1aa8

    Begin block 0x1aad
    prev=[0x1a9b], succ=[]
    =================================
    0x1aad: v1aad(0x0) = CONST 
    0x1ab0: REVERT v1aad(0x0), v1aad(0x0)

    Begin block 0x1ab1
    prev=[0x1a9b], succ=[0x1aae6]
    =================================
    0x1ab4: v1ab4(0x40) = CONST 
    0x1ab7: v1ab7 = MLOAD v1ab4(0x40)
    0x1aba: MSTORE v1ab7, v112aarg1
    0x1abc: v1abc = MLOAD v1ab4(0x40)
    0x1abd: v1abd(0x1) = CONST 
    0x1abf: v1abf(0xa0) = CONST 
    0x1ac1: v1ac1(0x2) = CONST 
    0x1ac3: v1ac3(0x10000000000000000000000000000000000000000) = EXP v1ac1(0x2), v1abf(0xa0)
    0x1ac4: v1ac4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ac3(0x10000000000000000000000000000000000000000), v1abd(0x1)
    0x1ac6: v1ac6 = AND v112aarg2, v1ac4(0xffffffffffffffffffffffffffffffffffffffff)
    0x1ac8: v1ac8(0xbfdc1f3c02b4715077e0be4a262f967d53d4d0fcd76c6987fa2ad6e2257d7c8f) = CONST 
    0x1aed: v1aed = SUB v1ab7, v1abc
    0x1aee: v1aee(0x20) = CONST 
    0x1af0: v1af0 = ADD v1aee(0x20), v1aed
    0x1af2: LOG2 v1abc, v1af0, v1ac8(0xbfdc1f3c02b4715077e0be4a262f967d53d4d0fcd76c6987fa2ad6e2257d7c8f), v1ac6
    0x1af6: JUMP v13d5(0x1aae6)

    Begin block 0x1aae6
    prev=[0x1ab1], succ=[]
    =================================
    0x1aaed: RETURNPRIVATE v112aarg5

    Begin block 0x1aabf
    prev=[0x128e], succ=[]
    =================================
    0x1aac6: RETURNPRIVATE v112aarg5

    Begin block 0x1235
    prev=[0x1187], succ=[0x124f, 0x1254]
    =================================
    0x1236: v1236(0x2) = CONST 
    0x1239: v1239 = ADD v11b6, v1236(0x2)
    0x123a: v123a = SLOAD v1239
    0x123b: v123b(0x1) = CONST 
    0x123d: v123d(0xa0) = CONST 
    0x123f: v123f(0x2) = CONST 
    0x1241: v1241(0x10000000000000000000000000000000000000000) = EXP v123f(0x2), v123d(0xa0)
    0x1242: v1242(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1241(0x10000000000000000000000000000000000000000), v123b(0x1)
    0x1245: v1245 = AND v1242(0xffffffffffffffffffffffffffffffffffffffff), v112aarg2
    0x1247: v1247 = AND v123a, v1242(0xffffffffffffffffffffffffffffffffffffffff)
    0x1248: v1248 = EQ v1247, v1245
    0x124a: v124a = ISZERO v1248
    0x124b: v124b(0x1254) = CONST 
    0x124e: JUMPI v124b(0x1254), v124a

    Begin block 0x124f
    prev=[0x1235], succ=[0x1254]
    =================================
    0x1251: v1251 = SLOAD v11b6
    0x1253: v1253 = EQ v112aarg1, v1251
    0x7c64: v7c64(0x1254) = CONST 
    0x7c84: JUMP v7c64(0x1254)

    Begin block 0x1254
    prev=[0x1235, 0x124f], succ=[0x125b, 0x1263]
    =================================
    0x1254_0x0: v1254_0 = PHI v1248, v1253
    0x1256: v1256 = ISZERO v1254_0
    0x1257: v1257(0x1263) = CONST 
    0x125a: JUMPI v1257(0x1263), v1256

    Begin block 0x125b
    prev=[0x1254], succ=[0x1263]
    =================================
    0x125c: v125c(0x1) = CONST 
    0x125f: v125f = ADD v11b6, v125c(0x1)
    0x1260: v1260 = SLOAD v125f
    0x1262: v1262 = EQ v112aarg4, v1260
    0x8664: v8664(0x1263) = CONST 
    0x8684: JUMP v8664(0x1263)

    Begin block 0x1263
    prev=[0x1254, 0x125b], succ=[0x126a, 0x126e]
    =================================
    0x1263_0x0: v1263_0 = PHI v1248, v1253, v1262
    0x1264: v1264 = ISZERO v1263_0
    0x1265: v1265 = ISZERO v1264
    0x1266: v1266(0x126e) = CONST 
    0x1269: JUMPI v1266(0x126e), v1265

    Begin block 0x126a
    prev=[0x1263], succ=[]
    =================================
    0x126a: v126a(0x0) = CONST 
    0x126d: REVERT v126a(0x0), v126a(0x0)

    Begin block 0x126e
    prev=[0x1263], succ=[0x1275, 0x128e]
    =================================
    0x1270: v1270 = ISZERO v112aarg0
    0x1271: v1271(0x128e) = CONST 
    0x1274: JUMPI v1271(0x128e), v1270

    Begin block 0x1275
    prev=[0x126e], succ=[0x128a, 0x128e]
    =================================
    0x1275: v1275(0x0) = CONST 
    0x1279: MSTORE v1275(0x0), v112aarg0
    0x127a: v127a(0x10) = CONST 
    0x127c: v127c(0x20) = CONST 
    0x127e: MSTORE v127c(0x20), v127a(0x10)
    0x127f: v127f(0x40) = CONST 
    0x1282: v1282 = SHA3 v1275(0x0), v127f(0x40)
    0x1283: v1283 = SLOAD v1282
    0x1285: v1285 = EQ v112aarg3, v1283
    0x1286: v1286(0x128e) = CONST 
    0x1289: JUMPI v1286(0x128e), v1285

    Begin block 0x128a
    prev=[0x1275], succ=[]
    =================================
    0x128a: v128a(0x0) = CONST 
    0x128d: REVERT v128a(0x0), v128a(0x0)

}

function 0x1400(v1400arg0) private {
    Begin block 0x1400
    prev=[], succ=[0x1413, 0x1417]
    =================================
    0x1401: v1401(0x1) = CONST 
    0x1403: v1403 = SLOAD v1401(0x1)
    0x1404: v1404(0x1) = CONST 
    0x1406: v1406(0xa0) = CONST 
    0x1408: v1408(0x2) = CONST 
    0x140a: v140a(0x10000000000000000000000000000000000000000) = EXP v1408(0x2), v1406(0xa0)
    0x140b: v140b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v140a(0x10000000000000000000000000000000000000000), v1404(0x1)
    0x140c: v140c = AND v140b(0xffffffffffffffffffffffffffffffffffffffff), v1403
    0x140d: v140d = CALLER 
    0x140e: v140e = EQ v140d, v140c
    0x140f: v140f(0x1417) = CONST 
    0x1412: JUMPI v140f(0x1417), v140e

    Begin block 0x1413
    prev=[0x1400], succ=[]
    =================================
    0x1413: v1413(0x0) = CONST 
    0x1416: REVERT v1413(0x0), v1413(0x0)

    Begin block 0x1417
    prev=[0x1400], succ=[]
    =================================
    0x1418: v1418(0x1) = CONST 
    0x141a: v141a = SLOAD v1418(0x1)
    0x141b: v141b(0x0) = CONST 
    0x141e: v141e = SLOAD v141b(0x0)
    0x141f: v141f(0x40) = CONST 
    0x1421: v1421 = MLOAD v141f(0x40)
    0x1422: v1422(0x1) = CONST 
    0x1424: v1424(0xa0) = CONST 
    0x1426: v1426(0x2) = CONST 
    0x1428: v1428(0x10000000000000000000000000000000000000000) = EXP v1426(0x2), v1424(0xa0)
    0x1429: v1429(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1428(0x10000000000000000000000000000000000000000), v1422(0x1)
    0x142c: v142c = AND v1429(0xffffffffffffffffffffffffffffffffffffffff), v141a
    0x1430: v1430 = AND v141e, v1429(0xffffffffffffffffffffffffffffffffffffffff)
    0x1432: v1432(0x343765429aea5a34b3ff6a3785a98a5abb2597aca87bfbb58632c173d585373a) = CONST 
    0x1454: LOG3 v1421, v141b(0x0), v1432(0x343765429aea5a34b3ff6a3785a98a5abb2597aca87bfbb58632c173d585373a), v1430, v142c
    0x1455: v1455(0x1) = CONST 
    0x1458: v1458 = SLOAD v1455(0x1)
    0x1459: v1459(0x0) = CONST 
    0x145c: v145c = SLOAD v1459(0x0)
    0x145d: v145d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1472: v1472(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v145d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1475: v1475 = AND v1472(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v145c
    0x1476: v1476(0x1) = CONST 
    0x1478: v1478(0xa0) = CONST 
    0x147a: v147a(0x2) = CONST 
    0x147c: v147c(0x10000000000000000000000000000000000000000) = EXP v147a(0x2), v1478(0xa0)
    0x147d: v147d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v147c(0x10000000000000000000000000000000000000000), v1476(0x1)
    0x147f: v147f = AND v1458, v147d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1480: v1480 = OR v147f, v1475
    0x1483: SSTORE v1459(0x0), v1480
    0x1484: v1484 = AND v1472(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1458
    0x1486: SSTORE v1455(0x1), v1484
    0x1487: RETURNPRIVATE v1400arg0

}

function 0x15ea(v15eaarg0, v15eaarg1, v15eaarg2) private {
    Begin block 0x15ea
    prev=[], succ=[0x161d, 0x1621]
    =================================
    0x15eb: v15eb(0x0) = CONST 
    0x15ef: MSTORE v15eb(0x0), v15eaarg1
    0x15f0: v15f0(0x10) = CONST 
    0x15f2: v15f2(0x20) = CONST 
    0x15f6: MSTORE v15f2(0x20), v15f0(0x10)
    0x15f7: v15f7(0x40) = CONST 
    0x15fb: v15fb = SHA3 v15eb(0x0), v15f7(0x40)
    0x15fc: v15fc = SLOAD v15fb
    0x15fe: MSTORE v15eb(0x0), v15fc
    0x15ff: v15ff(0xf) = CONST 
    0x1603: MSTORE v15f2(0x20), v15ff(0xf)
    0x1605: v1605 = SHA3 v15eb(0x0), v15f7(0x40)
    0x1606: v1606(0x2) = CONST 
    0x1609: v1609 = ADD v1605, v1606(0x2)
    0x160a: v160a = SLOAD v1609
    0x160b: v160b(0x1) = CONST 
    0x160d: v160d(0xa0) = CONST 
    0x160f: v160f(0x2) = CONST 
    0x1611: v1611(0x10000000000000000000000000000000000000000) = EXP v160f(0x2), v160d(0xa0)
    0x1612: v1612(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1611(0x10000000000000000000000000000000000000000), v160b(0x1)
    0x1615: v1615 = AND v1612(0xffffffffffffffffffffffffffffffffffffffff), v15eaarg0
    0x1617: v1617 = AND v160a, v1612(0xffffffffffffffffffffffffffffffffffffffff)
    0x1618: v1618 = EQ v1617, v1615
    0x1619: v1619(0x1621) = CONST 
    0x161c: JUMPI v1619(0x1621), v1618

    Begin block 0x161d
    prev=[0x15ea], succ=[]
    =================================
    0x161d: v161d(0x0) = CONST 
    0x1620: REVERT v161d(0x0), v161d(0x0)

    Begin block 0x1621
    prev=[0x15ea], succ=[0x1aba2]
    =================================
    0x1623: v1623 = SLOAD v1605
    0x9064: v9064(0x1aba2) = CONST 
    0x9084: JUMP v9064(0x1aba2)

    Begin block 0x1aba2
    prev=[0x1621], succ=[]
    =================================
    0x1aba8: RETURNPRIVATE v15eaarg2, v1623

}

function 0x17f0(v17f0arg0, v17f0arg1) private {
    Begin block 0x17f0
    prev=[], succ=[0x1803, 0x1807]
    =================================
    0x17f1: v17f1(0x0) = CONST 
    0x17f3: v17f3 = SLOAD v17f1(0x0)
    0x17f4: v17f4(0x1) = CONST 
    0x17f6: v17f6(0xa0) = CONST 
    0x17f8: v17f8(0x2) = CONST 
    0x17fa: v17fa(0x10000000000000000000000000000000000000000) = EXP v17f8(0x2), v17f6(0xa0)
    0x17fb: v17fb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17fa(0x10000000000000000000000000000000000000000), v17f4(0x1)
    0x17fc: v17fc = AND v17fb(0xffffffffffffffffffffffffffffffffffffffff), v17f3
    0x17fd: v17fd = CALLER 
    0x17fe: v17fe = EQ v17fd, v17fc
    0x17ff: v17ff(0x1807) = CONST 
    0x1802: JUMPI v17ff(0x1807), v17fe

    Begin block 0x1803
    prev=[0x17f0], succ=[]
    =================================
    0x1803: v1803(0x0) = CONST 
    0x1806: REVERT v1803(0x0), v1803(0x0)

    Begin block 0x1807
    prev=[0x17f0], succ=[0x181e, 0x1822]
    =================================
    0x1808: v1808(0x0) = CONST 
    0x180a: v180a = SLOAD v1808(0x0)
    0x180b: v180b(0x1) = CONST 
    0x180d: v180d(0xa0) = CONST 
    0x180f: v180f(0x2) = CONST 
    0x1811: v1811(0x10000000000000000000000000000000000000000) = EXP v180f(0x2), v180d(0xa0)
    0x1812: v1812(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1811(0x10000000000000000000000000000000000000000), v180b(0x1)
    0x1815: v1815 = AND v1812(0xffffffffffffffffffffffffffffffffffffffff), v17f0arg0
    0x1817: v1817 = AND v180a, v1812(0xffffffffffffffffffffffffffffffffffffffff)
    0x1818: v1818 = EQ v1817, v1815
    0x1819: v1819 = ISZERO v1818
    0x181a: v181a(0x1822) = CONST 
    0x181d: JUMPI v181a(0x1822), v1819

    Begin block 0x181e
    prev=[0x1807], succ=[]
    =================================
    0x181e: v181e(0x0) = CONST 
    0x1821: REVERT v181e(0x0), v181e(0x0)

    Begin block 0x1822
    prev=[0x1807], succ=[]
    =================================
    0x1823: v1823(0x1) = CONST 
    0x1826: v1826 = SLOAD v1823(0x1)
    0x1827: v1827(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x183c: v183c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1827(0xffffffffffffffffffffffffffffffffffffffff)
    0x183d: v183d = AND v183c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1826
    0x183e: v183e(0x1) = CONST 
    0x1840: v1840(0xa0) = CONST 
    0x1842: v1842(0x2) = CONST 
    0x1844: v1844(0x10000000000000000000000000000000000000000) = EXP v1842(0x2), v1840(0xa0)
    0x1845: v1845(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1844(0x10000000000000000000000000000000000000000), v183e(0x1)
    0x1849: v1849 = AND v1845(0xffffffffffffffffffffffffffffffffffffffff), v17f0arg0
    0x184d: v184d = OR v1849, v183d
    0x184f: SSTORE v1823(0x1), v184d
    0x1850: RETURNPRIVATE v17f0arg1

}

function 0x18bf(v18bfarg0, v18bfarg1, v18bfarg2) private {
    Begin block 0x18bf
    prev=[], succ=[0x18ca, 0x18ce]
    =================================
    0x18c0: v18c0(0x0) = CONST 
    0x18c4: v18c4 = LT v18bfarg1, v18bfarg0
    0x18c5: v18c5 = ISZERO v18c4
    0x18c6: v18c6(0x18ce) = CONST 
    0x18c9: JUMPI v18c6(0x18ce), v18c5

    Begin block 0x18ca
    prev=[0x18bf], succ=[]
    =================================
    0x18ca: v18ca(0x0) = CONST 
    0x18cd: REVERT v18ca(0x0), v18ca(0x0)

    Begin block 0x18ce
    prev=[0x18bf], succ=[]
    =================================
    0x18d1: v18d1 = SUB v18bfarg1, v18bfarg0
    0x18d3: RETURNPRIVATE v18bfarg2, v18d1

}

function 0x18d4(v18d4arg0, v18d4arg1, v18d4arg2) private {
    Begin block 0x18d4
    prev=[], succ=[0x18df, 0x18e7]
    =================================
    0x18d5: v18d5(0x0) = CONST 
    0x18d9: v18d9 = ISZERO v18d4arg1
    0x18da: v18da = ISZERO v18d9
    0x18db: v18db(0x18e7) = CONST 
    0x18de: JUMPI v18db(0x18e7), v18da

    Begin block 0x18df
    prev=[0x18d4], succ=[0x1ab0d]
    =================================
    0x18df: v18df(0x0) = CONST 
    0x18e3: v18e3(0x1ab0d) = CONST 
    0x18e6: JUMP v18e3(0x1ab0d)

    Begin block 0x1ab0d
    prev=[0x18df], succ=[]
    =================================
    0x1ab13: RETURNPRIVATE v18d4arg2, v18df(0x0)

    Begin block 0x18e7
    prev=[0x18d4], succ=[0x18f6, 0x18f7]
    =================================
    0x18eb: v18eb = MUL v18d4arg0, v18d4arg1
    0x18f0: v18f0 = ISZERO v18d4arg1
    0x18f1: v18f1 = ISZERO v18f0
    0x18f2: v18f2(0x18f7) = CONST 
    0x18f5: JUMPI v18f2(0x18f7), v18f1

    Begin block 0x18f6
    prev=[0x18e7], succ=[]
    =================================
    0x18f6: THROW 

    Begin block 0x18f7
    prev=[0x18e7], succ=[0x18fe, 0x1ab33]
    =================================
    0x18f8: v18f8 = DIV v18eb, v18d4arg1
    0x18f9: v18f9 = EQ v18f8, v18d4arg0
    0x18fa: v18fa(0x1ab33) = CONST 
    0x18fd: JUMPI v18fa(0x1ab33), v18f9

    Begin block 0x18fe
    prev=[0x18f7], succ=[]
    =================================
    0x18fe: v18fe(0x0) = CONST 
    0x1901: REVERT v18fe(0x0), v18fe(0x0)

    Begin block 0x1ab33
    prev=[0x18f7], succ=[]
    =================================
    0x1ab39: RETURNPRIVATE v18d4arg2, v18eb

}

function 0x1909(v1909arg0, v1909arg1, v1909arg2) private {
    Begin block 0x1909
    prev=[], succ=[0x1917, 0x1ab59]
    =================================
    0x190a: v190a(0x0) = CONST 
    0x190e: v190e = ADD v1909arg0, v1909arg1
    0x1911: v1911 = LT v190e, v1909arg1
    0x1912: v1912 = ISZERO v1911
    0x1913: v1913(0x1ab59) = CONST 
    0x1916: JUMPI v1913(0x1ab59), v1912

    Begin block 0x1917
    prev=[0x1909], succ=[]
    =================================
    0x1917: v1917(0x0) = CONST 
    0x191a: REVERT v1917(0x0), v1917(0x0)

    Begin block 0x1ab59
    prev=[0x1909], succ=[]
    =================================
    0x1ab5f: RETURNPRIVATE v1909arg2, v190e

}

function 0x191b(v191barg0, v191barg1) private {
    Begin block 0x191b
    prev=[], succ=[0x1983, 0x1987]
    =================================
    0x191c: v191c(0xd) = CONST 
    0x191e: v191e = SLOAD v191c(0xd)
    0x191f: v191f(0x40) = CONST 
    0x1922: v1922 = MLOAD v191f(0x40)
    0x1923: v1923(0xfe417fa500000000000000000000000000000000000000000000000000000000) = CONST 
    0x1945: MSTORE v1922, v1923(0xfe417fa500000000000000000000000000000000000000000000000000000000)
    0x1946: v1946 = CALLER 
    0x1947: v1947(0x4) = CONST 
    0x194a: v194a = ADD v1922, v1947(0x4)
    0x194b: MSTORE v194a, v1946
    0x194c: v194c(0x24) = CONST 
    0x194f: v194f = ADD v1922, v194c(0x24)
    0x1952: MSTORE v194f, v191barg0
    0x1954: v1954 = MLOAD v191f(0x40)
    0x1955: v1955(0x1) = CONST 
    0x1957: v1957(0xa0) = CONST 
    0x1959: v1959(0x2) = CONST 
    0x195b: v195b(0x10000000000000000000000000000000000000000) = EXP v1959(0x2), v1957(0xa0)
    0x195c: v195c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v195b(0x10000000000000000000000000000000000000000), v1955(0x1)
    0x195f: v195f = AND v191e, v195c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1961: v1961(0xfe417fa5) = CONST 
    0x1967: v1967(0x44) = CONST 
    0x196b: v196b = ADD v1922, v1967(0x44)
    0x196d: v196d(0x0) = CONST 
    0x1975: v1975 = SUB v1922, v1954
    0x1976: v1976 = ADD v1975, v1967(0x44)
    0x197b: v197b = EXTCODESIZE v195f
    0x197c: v197c = ISZERO v197b
    0x197e: v197e = ISZERO v197c
    0x197f: v197f(0x1987) = CONST 
    0x1982: JUMPI v197f(0x1987), v197e

    Begin block 0x1983
    prev=[0x191b], succ=[]
    =================================
    0x1983: v1983(0x0) = CONST 
    0x1986: REVERT v1983(0x0), v1983(0x0)

    Begin block 0x1987
    prev=[0x191b], succ=[0x1992, 0x199b]
    =================================
    0x1989: v1989 = GAS 
    0x198a: v198a = CALL v1989, v195f, v196d(0x0), v1954, v1976, v1954, v196d(0x0)
    0x198b: v198b = ISZERO v198a
    0x198d: v198d = ISZERO v198b
    0x198e: v198e(0x199b) = CONST 
    0x1991: JUMPI v198e(0x199b), v198d

    Begin block 0x1992
    prev=[0x1987], succ=[]
    =================================
    0x1992: v1992 = RETURNDATASIZE 
    0x1993: v1993(0x0) = CONST 
    0x1996: RETURNDATACOPY v1993(0x0), v1993(0x0), v1992
    0x1997: v1997 = RETURNDATASIZE 
    0x1998: v1998(0x0) = CONST 
    0x199a: REVERT v1998(0x0), v1997

    Begin block 0x199b
    prev=[0x1987], succ=[]
    =================================
    0x199e: v199e(0x40) = CONST 
    0x19a1: v19a1 = MLOAD v199e(0x40)
    0x19a4: MSTORE v19a1, v191barg0
    0x19a6: v19a6 = MLOAD v199e(0x40)
    0x19a7: v19a7 = CALLER 
    0x19aa: v19aa(0xf5d7535a395393675f56d066384113754ca9cf4abd37298469934e2e9c2ec902) = CONST 
    0x19d0: v19d0 = SUB v19a1, v19a6
    0x19d1: v19d1(0x20) = CONST 
    0x19d3: v19d3 = ADD v19d1(0x20), v19d0
    0x19d5: LOG2 v19a6, v19d3, v19aa(0xf5d7535a395393675f56d066384113754ca9cf4abd37298469934e2e9c2ec902), v19a7
    0x19d7: RETURNPRIVATE v191barg1

}

function fallback()() public {
    Begin block 0x29d
    prev=[], succ=[]
    =================================
    0x29e: v29e(0x0) = CONST 
    0x2a1: REVERT v29e(0x0), v29e(0x0)

}

function bntConverter()() public {
    Begin block 0x2a2
    prev=[], succ=[0x2aa, 0x2ae]
    =================================
    0x2a3: v2a3 = CALLVALUE 
    0x2a5: v2a5 = ISZERO v2a3
    0x2a6: v2a6(0x2ae) = CONST 
    0x2a9: JUMPI v2a6(0x2ae), v2a5

    Begin block 0x2aa
    prev=[0x2a2], succ=[]
    =================================
    0x2aa: v2aa(0x0) = CONST 
    0x2ad: REVERT v2aa(0x0), v2aa(0x0)

    Begin block 0x2ae
    prev=[0x2a2], succ=[0x8ba]
    =================================
    0x2b0: v2b0(0x13528) = CONST 
    0x2b3: v2b3(0x8ba) = CONST 
    0x2b6: JUMP v2b3(0x8ba)

    Begin block 0x8ba
    prev=[0x2ae], succ=[0x13528]
    =================================
    0x8bb: v8bb(0xd) = CONST 
    0x8bd: v8bd = SLOAD v8bb(0xd)
    0x8be: v8be(0x1) = CONST 
    0x8c0: v8c0(0xa0) = CONST 
    0x8c2: v8c2(0x2) = CONST 
    0x8c4: v8c4(0x10000000000000000000000000000000000000000) = EXP v8c2(0x2), v8c0(0xa0)
    0x8c5: v8c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8c4(0x10000000000000000000000000000000000000000), v8be(0x1)
    0x8c6: v8c6 = AND v8c5(0xffffffffffffffffffffffffffffffffffffffff), v8bd
    0x8c8: JUMP v2b0(0x13528)

    Begin block 0x13528
    prev=[0x8ba], succ=[]
    =================================
    0x13529: v13529(0x40) = CONST 
    0x1352c: v1352c = MLOAD v13529(0x40)
    0x1352d: v1352d(0x1) = CONST 
    0x1352f: v1352f(0xa0) = CONST 
    0x13531: v13531(0x2) = CONST 
    0x13533: v13533(0x10000000000000000000000000000000000000000) = EXP v13531(0x2), v1352f(0xa0)
    0x13534: v13534(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13533(0x10000000000000000000000000000000000000000), v1352d(0x1)
    0x13537: v13537 = AND v8c6, v13534(0xffffffffffffffffffffffffffffffffffffffff)
    0x13539: MSTORE v1352c, v13537
    0x1353a: v1353a = MLOAD v13529(0x40)
    0x1353e: v1353e = SUB v1352c, v1353a
    0x1353f: v1353f(0x20) = CONST 
    0x13541: v13541 = ADD v1353f(0x20), v1353e
    0x13543: RETURN v1353a, v13541

}

function upgrade(address[])() public {
    Begin block 0x2d3
    prev=[], succ=[0x2db, 0x2df]
    =================================
    0x2d4: v2d4 = CALLVALUE 
    0x2d6: v2d6 = ISZERO v2d4
    0x2d7: v2d7(0x2df) = CONST 
    0x2da: JUMPI v2d7(0x2df), v2d6

    Begin block 0x2db
    prev=[0x2d3], succ=[]
    =================================
    0x2db: v2db(0x0) = CONST 
    0x2de: REVERT v2db(0x0), v2db(0x0)

    Begin block 0x2df
    prev=[0x2d3], succ=[0x13563]
    =================================
    0x2e1: v2e1(0x40) = CONST 
    0x2e4: v2e4 = MLOAD v2e1(0x40)
    0x2e5: v2e5(0x20) = CONST 
    0x2e7: v2e7(0x4) = CONST 
    0x2ea: v2ea = CALLDATALOAD v2e7(0x4)
    0x2ed: v2ed = ADD v2e7(0x4), v2ea
    0x2ee: v2ee = CALLDATALOAD v2ed
    0x2f1: v2f1 = MUL v2ee, v2e5(0x20)
    0x2f4: v2f4 = ADD v2e4, v2f1
    0x2f6: v2f6 = ADD v2e5(0x20), v2f4
    0x2f9: MSTORE v2e1(0x40), v2f6
    0x2fc: MSTORE v2e4, v2ee
    0x2fd: v2fd(0x13563) = CONST 
    0x301: v301 = CALLDATASIZE 
    0x305: v305(0x24) = CONST 
    0x30a: v30a = ADD v305(0x24), v2ea
    0x310: v310 = ADD v2e4, v2e5(0x20)
    0x317: CALLDATACOPY v310, v30a, v2f1
    0x31c: v31c(0x8c9) = CONST 
    0x327: CALLPRIVATE v31c(0x8c9), v2e4, v2fd(0x13563)

    Begin block 0x13563
    prev=[0x2df], succ=[]
    =================================
    0x13564: STOP 

}

function BANCOR_CONVERTER_UPGRADER()() public {
    Begin block 0x32a
    prev=[], succ=[0x332, 0x336]
    =================================
    0x32b: v32b = CALLVALUE 
    0x32d: v32d = ISZERO v32b
    0x32e: v32e(0x336) = CONST 
    0x331: JUMPI v32e(0x336), v32d

    Begin block 0x332
    prev=[0x32a], succ=[]
    =================================
    0x332: v332(0x0) = CONST 
    0x335: REVERT v332(0x0), v332(0x0)

    Begin block 0x336
    prev=[0x32a], succ=[0xa74]
    =================================
    0x338: v338(0x13584) = CONST 
    0x33b: v33b(0xa74) = CONST 
    0x33e: JUMP v33b(0xa74)

    Begin block 0xa74
    prev=[0x336], succ=[0x13584]
    =================================
    0xa75: va75(0x42616e636f72436f6e7665727465725570677261646572000000000000000000) = CONST 
    0xa97: JUMP v338(0x13584)

    Begin block 0x13584
    prev=[0xa74], succ=[]
    =================================
    0x13585: v13585(0x40) = CONST 
    0x13588: v13588 = MLOAD v13585(0x40)
    0x1358b: MSTORE v13588, va75(0x42616e636f72436f6e7665727465725570677261646572000000000000000000)
    0x1358c: v1358c = MLOAD v13585(0x40)
    0x13590: v13590 = SUB v13588, v1358c
    0x13591: v13591(0x20) = CONST 
    0x13593: v13593 = ADD v13591(0x20), v13590
    0x13595: RETURN v1358c, v13593

}

function prevLockLimit()() public {
    Begin block 0x351
    prev=[], succ=[0x359, 0x35d]
    =================================
    0x352: v352 = CALLVALUE 
    0x354: v354 = ISZERO v352
    0x355: v355(0x35d) = CONST 
    0x358: JUMPI v355(0x35d), v354

    Begin block 0x359
    prev=[0x351], succ=[]
    =================================
    0x359: v359(0x0) = CONST 
    0x35c: REVERT v359(0x0), v359(0x0)

    Begin block 0x35d
    prev=[0x351], succ=[0xa98]
    =================================
    0x35f: v35f(0x135b5) = CONST 
    0x362: v362(0xa98) = CONST 
    0x365: JUMP v362(0xa98)

    Begin block 0xa98
    prev=[0x35d], succ=[0x135b5]
    =================================
    0xa99: va99(0x5) = CONST 
    0xa9b: va9b = SLOAD va99(0x5)
    0xa9d: JUMP v35f(0x135b5)

    Begin block 0x135b5
    prev=[0xa98], succ=[]
    =================================
    0x135b6: v135b6(0x40) = CONST 
    0x135b9: v135b9 = MLOAD v135b6(0x40)
    0x135bc: MSTORE v135b9, va9b
    0x135bd: v135bd = MLOAD v135b6(0x40)
    0x135c1: v135c1 = SUB v135b9, v135bd
    0x135c2: v135c2(0x20) = CONST 
    0x135c4: v135c4 = ADD v135c2(0x20), v135c1
    0x135c6: RETURN v135bd, v135c4

}

function getCurrentLockLimit()() public {
    Begin block 0x366
    prev=[], succ=[0x36e, 0x372]
    =================================
    0x367: v367 = CALLVALUE 
    0x369: v369 = ISZERO v367
    0x36a: v36a(0x372) = CONST 
    0x36d: JUMPI v36a(0x372), v369

    Begin block 0x36e
    prev=[0x366], succ=[]
    =================================
    0x36e: v36e(0x0) = CONST 
    0x371: REVERT v36e(0x0), v36e(0x0)

    Begin block 0x372
    prev=[0x366], succ=[0x135e6]
    =================================
    0x374: v374(0x135e6) = CONST 
    0x377: v377(0xa9e) = CONST 
    0x37a: v37a_0 = CALLPRIVATE v377(0xa9e), v374(0x135e6)

    Begin block 0x135e6
    prev=[0x372], succ=[]
    =================================
    0x135e7: v135e7(0x40) = CONST 
    0x135ea: v135ea = MLOAD v135e7(0x40)
    0x135ed: MSTORE v135ea, v37a_0
    0x135ee: v135ee = MLOAD v135e7(0x40)
    0x135f2: v135f2 = SUB v135ea, v135ee
    0x135f3: v135f3(0x20) = CONST 
    0x135f5: v135f5 = ADD v135f3(0x20), v135f2
    0x135f7: RETURN v135ee, v135f5

}

function prevLockBlockNumber()() public {
    Begin block 0x37b
    prev=[], succ=[0x383, 0x387]
    =================================
    0x37c: v37c = CALLVALUE 
    0x37e: v37e = ISZERO v37c
    0x37f: v37f(0x387) = CONST 
    0x382: JUMPI v37f(0x387), v37e

    Begin block 0x383
    prev=[0x37b], succ=[]
    =================================
    0x383: v383(0x0) = CONST 
    0x386: REVERT v383(0x0), v383(0x0)

    Begin block 0x387
    prev=[0x37b], succ=[0xaf8]
    =================================
    0x389: v389(0x13617) = CONST 
    0x38c: v38c(0xaf8) = CONST 
    0x38f: JUMP v38c(0xaf8)

    Begin block 0xaf8
    prev=[0x387], succ=[0x13617]
    =================================
    0xaf9: vaf9(0x8) = CONST 
    0xafb: vafb = SLOAD vaf9(0x8)
    0xafd: JUMP v389(0x13617)

    Begin block 0x13617
    prev=[0xaf8], succ=[]
    =================================
    0x13618: v13618(0x40) = CONST 
    0x1361b: v1361b = MLOAD v13618(0x40)
    0x1361e: MSTORE v1361b, vafb
    0x1361f: v1361f = MLOAD v13618(0x40)
    0x13623: v13623 = SUB v1361b, v1361f
    0x13624: v13624(0x20) = CONST 
    0x13626: v13626 = ADD v13624(0x20), v13623
    0x13628: RETURN v1361f, v13626

}

function BNT_TOKEN()() public {
    Begin block 0x390
    prev=[], succ=[0x398, 0x39c]
    =================================
    0x391: v391 = CALLVALUE 
    0x393: v393 = ISZERO v391
    0x394: v394(0x39c) = CONST 
    0x397: JUMPI v394(0x39c), v393

    Begin block 0x398
    prev=[0x390], succ=[]
    =================================
    0x398: v398(0x0) = CONST 
    0x39b: REVERT v398(0x0), v398(0x0)

    Begin block 0x39c
    prev=[0x390], succ=[0xafe]
    =================================
    0x39e: v39e(0x13648) = CONST 
    0x3a1: v3a1(0xafe) = CONST 
    0x3a4: JUMP v3a1(0xafe)

    Begin block 0xafe
    prev=[0x39c], succ=[0x13648]
    =================================
    0xaff: vaff(0x424e54546f6b656e000000000000000000000000000000000000000000000000) = CONST 
    0xb21: JUMP v39e(0x13648)

    Begin block 0x13648
    prev=[0xafe], succ=[]
    =================================
    0x13649: v13649(0x40) = CONST 
    0x1364c: v1364c = MLOAD v13649(0x40)
    0x1364f: MSTORE v1364c, vaff(0x424e54546f6b656e000000000000000000000000000000000000000000000000)
    0x13650: v13650 = MLOAD v13649(0x40)
    0x13654: v13654 = SUB v1364c, v13650
    0x13655: v13655(0x20) = CONST 
    0x13657: v13657 = ADD v13655(0x20), v13654
    0x13659: RETURN v13650, v13657

}

function getCurrentReleaseLimit()() public {
    Begin block 0x3a5
    prev=[], succ=[0x3ad, 0x3b1]
    =================================
    0x3a6: v3a6 = CALLVALUE 
    0x3a8: v3a8 = ISZERO v3a6
    0x3a9: v3a9(0x3b1) = CONST 
    0x3ac: JUMPI v3a9(0x3b1), v3a8

    Begin block 0x3ad
    prev=[0x3a5], succ=[]
    =================================
    0x3ad: v3ad(0x0) = CONST 
    0x3b0: REVERT v3ad(0x0), v3ad(0x0)

    Begin block 0x3b1
    prev=[0x3a5], succ=[0x13679]
    =================================
    0x3b3: v3b3(0x13679) = CONST 
    0x3b6: v3b6(0xb22) = CONST 
    0x3b9: v3b9_0 = CALLPRIVATE v3b6(0xb22), v3b3(0x13679)

    Begin block 0x13679
    prev=[0x3b1], succ=[]
    =================================
    0x1367a: v1367a(0x40) = CONST 
    0x1367d: v1367d = MLOAD v1367a(0x40)
    0x13680: MSTORE v1367d, v3b9_0
    0x13681: v13681 = MLOAD v1367a(0x40)
    0x13685: v13685 = SUB v1367d, v13681
    0x13686: v13686(0x20) = CONST 
    0x13688: v13688 = ADD v13686(0x20), v13685
    0x1368a: RETURN v13681, v13688

}

function minLimit()() public {
    Begin block 0x3ba
    prev=[], succ=[0x3c2, 0x3c6]
    =================================
    0x3bb: v3bb = CALLVALUE 
    0x3bd: v3bd = ISZERO v3bb
    0x3be: v3be(0x3c6) = CONST 
    0x3c1: JUMPI v3be(0x3c6), v3bd

    Begin block 0x3c2
    prev=[0x3ba], succ=[]
    =================================
    0x3c2: v3c2(0x0) = CONST 
    0x3c5: REVERT v3c2(0x0), v3c2(0x0)

    Begin block 0x3c6
    prev=[0x3ba], succ=[0xb68]
    =================================
    0x3c8: v3c8(0x136aa) = CONST 
    0x3cb: v3cb(0xb68) = CONST 
    0x3ce: JUMP v3cb(0xb68)

    Begin block 0xb68
    prev=[0x3c6], succ=[0x136aa]
    =================================
    0xb69: vb69(0x4) = CONST 
    0xb6b: vb6b = SLOAD vb69(0x4)
    0xb6d: JUMP v3c8(0x136aa)

    Begin block 0x136aa
    prev=[0xb68], succ=[]
    =================================
    0x136ab: v136ab(0x40) = CONST 
    0x136ae: v136ae = MLOAD v136ab(0x40)
    0x136b1: MSTORE v136ae, vb6b
    0x136b2: v136b2 = MLOAD v136ab(0x40)
    0x136b6: v136b6 = SUB v136ae, v136b2
    0x136b7: v136b7(0x20) = CONST 
    0x136b9: v136b9 = ADD v136b7(0x20), v136b6
    0x136bb: RETURN v136b2, v136b9

}

function allowRegistryUpdate()() public {
    Begin block 0x3cf
    prev=[], succ=[0x3d7, 0x3db]
    =================================
    0x3d0: v3d0 = CALLVALUE 
    0x3d2: v3d2 = ISZERO v3d0
    0x3d3: v3d3(0x3db) = CONST 
    0x3d6: JUMPI v3d3(0x3db), v3d2

    Begin block 0x3d7
    prev=[0x3cf], succ=[]
    =================================
    0x3d7: v3d7(0x0) = CONST 
    0x3da: REVERT v3d7(0x0), v3d7(0x0)

    Begin block 0x3db
    prev=[0x3cf], succ=[0xb6e]
    =================================
    0x3dd: v3dd(0x136db) = CONST 
    0x3e0: v3e0(0xb6e) = CONST 
    0x3e3: JUMP v3e0(0xb6e)

    Begin block 0xb6e
    prev=[0x3db], succ=[0x136db]
    =================================
    0xb6f: vb6f(0xe) = CONST 
    0xb71: vb71 = SLOAD vb6f(0xe)
    0xb72: vb72(0x100000000000000000000000000000000000000000000) = CONST 
    0xb8b: vb8b = DIV vb71, vb72(0x100000000000000000000000000000000000000000000)
    0xb8c: vb8c(0xff) = CONST 
    0xb8e: vb8e = AND vb8c(0xff), vb8b
    0xb90: JUMP v3dd(0x136db)

    Begin block 0x136db
    prev=[0xb6e], succ=[]
    =================================
    0x136dc: v136dc(0x40) = CONST 
    0x136df: v136df = MLOAD v136dc(0x40)
    0x136e1: v136e1 = ISZERO vb8e
    0x136e2: v136e2 = ISZERO v136e1
    0x136e4: MSTORE v136df, v136e2
    0x136e5: v136e5 = MLOAD v136dc(0x40)
    0x136e9: v136e9 = SUB v136df, v136e5
    0x136ea: v136ea(0x20) = CONST 
    0x136ec: v136ec = ADD v136ea(0x20), v136e9
    0x136ee: RETURN v136e5, v136ec

}

function CONTRACT_REGISTRY()() public {
    Begin block 0x3f8
    prev=[], succ=[0x400, 0x404]
    =================================
    0x3f9: v3f9 = CALLVALUE 
    0x3fb: v3fb = ISZERO v3f9
    0x3fc: v3fc(0x404) = CONST 
    0x3ff: JUMPI v3fc(0x404), v3fb

    Begin block 0x400
    prev=[0x3f8], succ=[]
    =================================
    0x400: v400(0x0) = CONST 
    0x403: REVERT v400(0x0), v400(0x0)

    Begin block 0x404
    prev=[0x3f8], succ=[0xb91]
    =================================
    0x406: v406(0x1370e) = CONST 
    0x409: v409(0xb91) = CONST 
    0x40c: JUMP v409(0xb91)

    Begin block 0xb91
    prev=[0x404], succ=[0x1370e]
    =================================
    0xb92: vb92(0x436f6e7472616374526567697374727900000000000000000000000000000000) = CONST 
    0xbb4: JUMP v406(0x1370e)

    Begin block 0x1370e
    prev=[0xb91], succ=[]
    =================================
    0x1370f: v1370f(0x40) = CONST 
    0x13712: v13712 = MLOAD v1370f(0x40)
    0x13715: MSTORE v13712, vb92(0x436f6e7472616374526567697374727900000000000000000000000000000000)
    0x13716: v13716 = MLOAD v1370f(0x40)
    0x1371a: v1371a = SUB v13712, v13716
    0x1371b: v1371b(0x20) = CONST 
    0x1371d: v1371d = ADD v1371b(0x20), v1371a
    0x1371f: RETURN v13716, v1371d

}

function reporters(address)() public {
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
    prev=[0x40d], succ=[0xbb5]
    =================================
    0x41b: v41b(0x1373f) = CONST 
    0x41e: v41e(0x1) = CONST 
    0x420: v420(0xa0) = CONST 
    0x422: v422(0x2) = CONST 
    0x424: v424(0x10000000000000000000000000000000000000000) = EXP v422(0x2), v420(0xa0)
    0x425: v425(0xffffffffffffffffffffffffffffffffffffffff) = SUB v424(0x10000000000000000000000000000000000000000), v41e(0x1)
    0x426: v426(0x4) = CONST 
    0x428: v428 = CALLDATALOAD v426(0x4)
    0x429: v429 = AND v428, v425(0xffffffffffffffffffffffffffffffffffffffff)
    0x42a: v42a(0xbb5) = CONST 
    0x42d: JUMP v42a(0xbb5)

    Begin block 0xbb5
    prev=[0x419], succ=[0x1373f]
    =================================
    0xbb6: vbb6(0x12) = CONST 
    0xbb8: vbb8(0x20) = CONST 
    0xbba: MSTORE vbb8(0x20), vbb6(0x12)
    0xbbb: vbbb(0x0) = CONST 
    0xbbf: MSTORE vbbb(0x0), v429
    0xbc0: vbc0(0x40) = CONST 
    0xbc3: vbc3 = SHA3 vbbb(0x0), vbc0(0x40)
    0xbc4: vbc4 = SLOAD vbc3
    0xbc5: vbc5(0xff) = CONST 
    0xbc7: vbc7 = AND vbc5(0xff), vbc4
    0xbc9: JUMP v41b(0x1373f)

    Begin block 0x1373f
    prev=[0xbb5], succ=[]
    =================================
    0x13740: v13740(0x40) = CONST 
    0x13743: v13743 = MLOAD v13740(0x40)
    0x13745: v13745 = ISZERO vbc7
    0x13746: v13746 = ISZERO v13745
    0x13748: MSTORE v13743, v13746
    0x13749: v13749 = MLOAD v13740(0x40)
    0x1374d: v1374d = SUB v13743, v13749
    0x1374e: v1374e(0x20) = CONST 
    0x13750: v13750 = ADD v1374e(0x20), v1374d
    0x13752: RETURN v13749, v13750

}

function xTransfer(bytes32,bytes32,uint256,uint256)() public {
    Begin block 0x42e
    prev=[], succ=[0x436, 0x43a]
    =================================
    0x42f: v42f = CALLVALUE 
    0x431: v431 = ISZERO v42f
    0x432: v432(0x43a) = CONST 
    0x435: JUMPI v432(0x43a), v431

    Begin block 0x436
    prev=[0x42e], succ=[]
    =================================
    0x436: v436(0x0) = CONST 
    0x439: REVERT v436(0x0), v436(0x0)

    Begin block 0x43a
    prev=[0x42e], succ=[0xbca]
    =================================
    0x43c: v43c(0x13772) = CONST 
    0x43f: v43f(0x4) = CONST 
    0x441: v441 = CALLDATALOAD v43f(0x4)
    0x442: v442(0x24) = CONST 
    0x444: v444 = CALLDATALOAD v442(0x24)
    0x445: v445(0x44) = CONST 
    0x447: v447 = CALLDATALOAD v445(0x44)
    0x448: v448(0x64) = CONST 
    0x44a: v44a = CALLDATALOAD v448(0x64)
    0x44b: v44b(0xbca) = CONST 
    0x44e: JUMP v44b(0xbca)

    Begin block 0xbca
    prev=[0x43a], succ=[0xbe1, 0xbe5]
    =================================
    0xbcb: vbcb(0xe) = CONST 
    0xbcd: vbcd = SLOAD vbcb(0xe)
    0xbce: vbce(0x0) = CONST 
    0xbd1: vbd1(0xa0) = CONST 
    0xbd3: vbd3(0x2) = CONST 
    0xbd5: vbd5(0x10000000000000000000000000000000000000000) = EXP vbd3(0x2), vbd1(0xa0)
    0xbd7: vbd7 = DIV vbcd, vbd5(0x10000000000000000000000000000000000000000)
    0xbd8: vbd8(0xff) = CONST 
    0xbda: vbda = AND vbd8(0xff), vbd7
    0xbdb: vbdb = ISZERO vbda
    0xbdc: vbdc = ISZERO vbdb
    0xbdd: vbdd(0xbe5) = CONST 
    0xbe0: JUMPI vbdd(0xbe5), vbdc

    Begin block 0xbe1
    prev=[0xbca], succ=[]
    =================================
    0xbe1: vbe1(0x0) = CONST 
    0xbe4: REVERT vbe1(0x0), vbe1(0x0)

    Begin block 0xbe5
    prev=[0xbca], succ=[0xbed]
    =================================
    0xbe6: vbe6(0xbed) = CONST 
    0xbe9: vbe9(0xa9e) = CONST 
    0xbec: vbec_0 = CALLPRIVATE vbe9(0xa9e), vbe6(0xbed)

    Begin block 0xbed
    prev=[0xbe5], succ=[0xbfc, 0xc01]
    =================================
    0xbf0: vbf0(0x4) = CONST 
    0xbf2: vbf2 = SLOAD vbf0(0x4)
    0xbf4: vbf4 = LT v447, vbf2
    0xbf5: vbf5 = ISZERO vbf4
    0xbf7: vbf7 = ISZERO vbf5
    0xbf8: vbf8(0xc01) = CONST 
    0xbfb: JUMPI vbf8(0xc01), vbf7

    Begin block 0xbfc
    prev=[0xbed], succ=[0xc01]
    =================================
    0xbff: vbff = GT v447, vbec_0
    0xc00: vc00 = ISZERO vbff
    0x4a64: v4a64(0xc01) = CONST 
    0x4a84: JUMP v4a64(0xc01)

    Begin block 0xc01
    prev=[0xbed, 0xbfc], succ=[0xc08, 0xc0c]
    =================================
    0xc01_0x0: vc01_0 = PHI vbf5, vc00
    0xc02: vc02 = ISZERO vc01_0
    0xc03: vc03 = ISZERO vc02
    0xc04: vc04(0xc0c) = CONST 
    0xc07: JUMPI vc04(0xc0c), vc03

    Begin block 0xc08
    prev=[0xc01], succ=[]
    =================================
    0xc08: vc08(0x0) = CONST 
    0xc0b: REVERT vc08(0x0), vc08(0x0)

    Begin block 0xc0c
    prev=[0xc01], succ=[0xc15]
    =================================
    0xc0d: vc0d(0xc15) = CONST 
    0xc11: vc11(0x191b) = CONST 
    0xc14: CALLPRIVATE vc11(0x191b), v447, vc0d(0xc15)

    Begin block 0xc15
    prev=[0xc0c], succ=[0xc25]
    =================================
    0xc16: vc16(0xc25) = CONST 
    0xc1b: vc1b(0xffffffff) = CONST 
    0xc20: vc20(0x18bf) = CONST 
    0xc23: vc23(0x18bf) = AND vc20(0x18bf), vc1b(0xffffffff)
    0xc24: vc24_0 = CALLPRIVATE vc23(0x18bf), v447, vbec_0, vc16(0xc25)

    Begin block 0xc25
    prev=[0xc15], succ=[0x13772]
    =================================
    0xc26: vc26(0x5) = CONST 
    0xc28: SSTORE vc26(0x5), vc24_0
    0xc29: vc29 = NUMBER 
    0xc2a: vc2a(0x8) = CONST 
    0xc2c: SSTORE vc2a(0x8), vc29
    0xc2d: vc2d(0x40) = CONST 
    0xc30: vc30 = MLOAD vc2d(0x40)
    0xc33: MSTORE vc30, v441
    0xc34: vc34(0x20) = CONST 
    0xc37: vc37 = ADD vc30, vc34(0x20)
    0xc3a: MSTORE vc37, v447
    0xc3d: vc3d = ADD vc2d(0x40), vc30
    0xc40: MSTORE vc3d, v44a
    0xc42: vc42 = MLOAD vc2d(0x40)
    0xc45: vc45 = CALLER 
    0xc47: vc47(0x4780f3edc9124597ede658e04ed3d8887b58c86943b2a805dc961cf512570b62) = CONST 
    0xc6b: vc6b = SUB vc30, vc42
    0xc6c: vc6c(0x60) = CONST 
    0xc6e: vc6e = ADD vc6c(0x60), vc6b
    0xc70: LOG3 vc42, vc6e, vc47(0x4780f3edc9124597ede658e04ed3d8887b58c86943b2a805dc961cf512570b62), vc45, v444
    0xc76: JUMP v43c(0x13772)

    Begin block 0x13772
    prev=[0xc25], succ=[]
    =================================
    0x13773: STOP 

}

function xTransfer(bytes32,bytes32,uint256)() public {
    Begin block 0x44f
    prev=[], succ=[0x457, 0x45b]
    =================================
    0x450: v450 = CALLVALUE 
    0x452: v452 = ISZERO v450
    0x453: v453(0x45b) = CONST 
    0x456: JUMPI v453(0x45b), v452

    Begin block 0x457
    prev=[0x44f], succ=[]
    =================================
    0x457: v457(0x0) = CONST 
    0x45a: REVERT v457(0x0), v457(0x0)

    Begin block 0x45b
    prev=[0x44f], succ=[0xc77]
    =================================
    0x45d: v45d(0x13793) = CONST 
    0x460: v460(0x4) = CONST 
    0x462: v462 = CALLDATALOAD v460(0x4)
    0x463: v463(0x24) = CONST 
    0x465: v465 = CALLDATALOAD v463(0x24)
    0x466: v466(0x44) = CONST 
    0x468: v468 = CALLDATALOAD v466(0x44)
    0x469: v469(0xc77) = CONST 
    0x46c: JUMP v469(0xc77)

    Begin block 0xc77
    prev=[0x45b], succ=[0xc8e, 0xc92]
    =================================
    0xc78: vc78(0xe) = CONST 
    0xc7a: vc7a = SLOAD vc78(0xe)
    0xc7b: vc7b(0x0) = CONST 
    0xc7e: vc7e(0xa0) = CONST 
    0xc80: vc80(0x2) = CONST 
    0xc82: vc82(0x10000000000000000000000000000000000000000) = EXP vc80(0x2), vc7e(0xa0)
    0xc84: vc84 = DIV vc7a, vc82(0x10000000000000000000000000000000000000000)
    0xc85: vc85(0xff) = CONST 
    0xc87: vc87 = AND vc85(0xff), vc84
    0xc88: vc88 = ISZERO vc87
    0xc89: vc89 = ISZERO vc88
    0xc8a: vc8a(0xc92) = CONST 
    0xc8d: JUMPI vc8a(0xc92), vc89

    Begin block 0xc8e
    prev=[0xc77], succ=[]
    =================================
    0xc8e: vc8e(0x0) = CONST 
    0xc91: REVERT vc8e(0x0), vc8e(0x0)

    Begin block 0xc92
    prev=[0xc77], succ=[0xc9a]
    =================================
    0xc93: vc93(0xc9a) = CONST 
    0xc96: vc96(0xa9e) = CONST 
    0xc99: vc99_0 = CALLPRIVATE vc96(0xa9e), vc93(0xc9a)

    Begin block 0xc9a
    prev=[0xc92], succ=[0xca9, 0xcae]
    =================================
    0xc9d: vc9d(0x4) = CONST 
    0xc9f: vc9f = SLOAD vc9d(0x4)
    0xca1: vca1 = LT v468, vc9f
    0xca2: vca2 = ISZERO vca1
    0xca4: vca4 = ISZERO vca2
    0xca5: vca5(0xcae) = CONST 
    0xca8: JUMPI vca5(0xcae), vca4

    Begin block 0xca9
    prev=[0xc9a], succ=[0xcae]
    =================================
    0xcac: vcac = GT v468, vc99_0
    0xcad: vcad = ISZERO vcac
    0x5464: v5464(0xcae) = CONST 
    0x5484: JUMP v5464(0xcae)

    Begin block 0xcae
    prev=[0xc9a, 0xca9], succ=[0xcb5, 0xcb9]
    =================================
    0xcae_0x0: vcae_0 = PHI vca2, vcad
    0xcaf: vcaf = ISZERO vcae_0
    0xcb0: vcb0 = ISZERO vcaf
    0xcb1: vcb1(0xcb9) = CONST 
    0xcb4: JUMPI vcb1(0xcb9), vcb0

    Begin block 0xcb5
    prev=[0xcae], succ=[]
    =================================
    0xcb5: vcb5(0x0) = CONST 
    0xcb8: REVERT vcb5(0x0), vcb5(0x0)

    Begin block 0xcb9
    prev=[0xcae], succ=[0xcc2]
    =================================
    0xcba: vcba(0xcc2) = CONST 
    0xcbe: vcbe(0x191b) = CONST 
    0xcc1: CALLPRIVATE vcbe(0x191b), v468, vcba(0xcc2)

    Begin block 0xcc2
    prev=[0xcb9], succ=[0xcd2]
    =================================
    0xcc3: vcc3(0xcd2) = CONST 
    0xcc8: vcc8(0xffffffff) = CONST 
    0xccd: vccd(0x18bf) = CONST 
    0xcd0: vcd0(0x18bf) = AND vccd(0x18bf), vcc8(0xffffffff)
    0xcd1: vcd1_0 = CALLPRIVATE vcd0(0x18bf), v468, vc99_0, vcc3(0xcd2)

    Begin block 0xcd2
    prev=[0xcc2], succ=[0x13793]
    =================================
    0xcd3: vcd3(0x5) = CONST 
    0xcd5: SSTORE vcd3(0x5), vcd1_0
    0xcd6: vcd6 = NUMBER 
    0xcd7: vcd7(0x8) = CONST 
    0xcd9: SSTORE vcd7(0x8), vcd6
    0xcda: vcda(0x40) = CONST 
    0xcdd: vcdd = MLOAD vcda(0x40)
    0xce0: MSTORE vcdd, v462
    0xce1: vce1(0x20) = CONST 
    0xce4: vce4 = ADD vcdd, vce1(0x20)
    0xce7: MSTORE vce4, v468
    0xce8: vce8(0x0) = CONST 
    0xcec: vcec = ADD vcda(0x40), vcdd
    0xced: MSTORE vcec, vce8(0x0)
    0xcef: vcef = MLOAD vcda(0x40)
    0xcf2: vcf2 = CALLER 
    0xcf4: vcf4(0x4780f3edc9124597ede658e04ed3d8887b58c86943b2a805dc961cf512570b62) = CONST 
    0xd18: vd18 = SUB vcdd, vcef
    0xd19: vd19(0x60) = CONST 
    0xd1b: vd1b = ADD vd19(0x60), vd18
    0xd1d: LOG3 vcef, vd1b, vcf4(0x4780f3edc9124597ede658e04ed3d8887b58c86943b2a805dc961cf512570b62), vcf2, v465
    0xd22: JUMP v45d(0x13793)

    Begin block 0x13793
    prev=[0xcd2], succ=[]
    =================================
    0x13794: STOP 

}

function updateRegistry()() public {
    Begin block 0x46d
    prev=[], succ=[0x475, 0x479]
    =================================
    0x46e: v46e = CALLVALUE 
    0x470: v470 = ISZERO v46e
    0x471: v471(0x479) = CONST 
    0x474: JUMPI v471(0x479), v470

    Begin block 0x475
    prev=[0x46d], succ=[]
    =================================
    0x475: v475(0x0) = CONST 
    0x478: REVERT v475(0x0), v475(0x0)

    Begin block 0x479
    prev=[0x46d], succ=[0xd23]
    =================================
    0x47b: v47b(0x137b4) = CONST 
    0x47e: v47e(0xd23) = CONST 
    0x481: JUMP v47e(0xd23)

    Begin block 0xd23
    prev=[0x479], succ=[0xd4c, 0xd5b]
    =================================
    0xd24: vd24(0xe) = CONST 
    0xd26: vd26 = SLOAD vd24(0xe)
    0xd27: vd27(0x0) = CONST 
    0xd2a: vd2a(0x100000000000000000000000000000000000000000000) = CONST 
    0xd43: vd43 = DIV vd26, vd2a(0x100000000000000000000000000000000000000000000)
    0xd44: vd44(0xff) = CONST 
    0xd46: vd46 = AND vd44(0xff), vd43
    0xd48: vd48(0xd5b) = CONST 
    0xd4b: JUMPI vd48(0xd5b), vd46

    Begin block 0xd4c
    prev=[0xd23], succ=[0xd5b]
    =================================
    0xd4d: vd4d(0x0) = CONST 
    0xd4f: vd4f = SLOAD vd4d(0x0)
    0xd50: vd50(0x1) = CONST 
    0xd52: vd52(0xa0) = CONST 
    0xd54: vd54(0x2) = CONST 
    0xd56: vd56(0x10000000000000000000000000000000000000000) = EXP vd54(0x2), vd52(0xa0)
    0xd57: vd57(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd56(0x10000000000000000000000000000000000000000), vd50(0x1)
    0xd58: vd58 = AND vd57(0xffffffffffffffffffffffffffffffffffffffff), vd4f
    0xd59: vd59 = CALLER 
    0xd5a: vd5a = EQ vd59, vd58
    0x5e64: v5e64(0xd5b) = CONST 
    0x5e84: JUMP v5e64(0xd5b)

    Begin block 0xd5b
    prev=[0xd23, 0xd4c], succ=[0xd62, 0xd66]
    =================================
    0xd5b_0x0: vd5b_0 = PHI vd46, vd5a
    0xd5c: vd5c = ISZERO vd5b_0
    0xd5d: vd5d = ISZERO vd5c
    0xd5e: vd5e(0xd66) = CONST 
    0xd61: JUMPI vd5e(0xd66), vd5d

    Begin block 0xd62
    prev=[0xd5b], succ=[]
    =================================
    0xd62: vd62(0x0) = CONST 
    0xd65: REVERT vd62(0x0), vd62(0x0)

    Begin block 0xd66
    prev=[0xd5b], succ=[0xde8, 0xdec]
    =================================
    0xd67: vd67(0xb) = CONST 
    0xd69: vd69 = SLOAD vd67(0xb)
    0xd6a: vd6a(0x40) = CONST 
    0xd6d: vd6d = MLOAD vd6a(0x40)
    0xd6e: vd6e(0xbb34534c00000000000000000000000000000000000000000000000000000000) = CONST 
    0xd90: MSTORE vd6d, vd6e(0xbb34534c00000000000000000000000000000000000000000000000000000000)
    0xd91: vd91(0x436f6e7472616374526567697374727900000000000000000000000000000000) = CONST 
    0xdb2: vdb2(0x4) = CONST 
    0xdb5: vdb5 = ADD vd6d, vdb2(0x4)
    0xdb6: MSTORE vdb5, vd91(0x436f6e7472616374526567697374727900000000000000000000000000000000)
    0xdb8: vdb8 = MLOAD vd6a(0x40)
    0xdb9: vdb9(0x1) = CONST 
    0xdbb: vdbb(0xa0) = CONST 
    0xdbd: vdbd(0x2) = CONST 
    0xdbf: vdbf(0x10000000000000000000000000000000000000000) = EXP vdbd(0x2), vdbb(0xa0)
    0xdc0: vdc0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdbf(0x10000000000000000000000000000000000000000), vdb9(0x1)
    0xdc3: vdc3 = AND vd69, vdc0(0xffffffffffffffffffffffffffffffffffffffff)
    0xdc5: vdc5(0xbb34534c) = CONST 
    0xdcb: vdcb(0x24) = CONST 
    0xdcf: vdcf = ADD vd6d, vdcb(0x24)
    0xdd1: vdd1(0x20) = CONST 
    0xdd9: vdd9 = SUB vd6d, vdb8
    0xdda: vdda = ADD vdd9, vdcb(0x24)
    0xddc: vddc(0x0) = CONST 
    0xde0: vde0 = EXTCODESIZE vdc3
    0xde1: vde1 = ISZERO vde0
    0xde3: vde3 = ISZERO vde1
    0xde4: vde4(0xdec) = CONST 
    0xde7: JUMPI vde4(0xdec), vde3

    Begin block 0xde8
    prev=[0xd66], succ=[]
    =================================
    0xde8: vde8(0x0) = CONST 
    0xdeb: REVERT vde8(0x0), vde8(0x0)

    Begin block 0xdec
    prev=[0xd66], succ=[0xdf7, 0xe00]
    =================================
    0xdee: vdee = GAS 
    0xdef: vdef = CALL vdee, vdc3, vddc(0x0), vdb8, vdda, vdb8, vdd1(0x20)
    0xdf0: vdf0 = ISZERO vdef
    0xdf2: vdf2 = ISZERO vdf0
    0xdf3: vdf3(0xe00) = CONST 
    0xdf6: JUMPI vdf3(0xe00), vdf2

    Begin block 0xdf7
    prev=[0xdec], succ=[]
    =================================
    0xdf7: vdf7 = RETURNDATASIZE 
    0xdf8: vdf8(0x0) = CONST 
    0xdfb: RETURNDATACOPY vdf8(0x0), vdf8(0x0), vdf7
    0xdfc: vdfc = RETURNDATASIZE 
    0xdfd: vdfd(0x0) = CONST 
    0xdff: REVERT vdfd(0x0), vdfc

    Begin block 0xe00
    prev=[0xdec], succ=[0xe12, 0xe16]
    =================================
    0xe05: ve05(0x40) = CONST 
    0xe07: ve07 = MLOAD ve05(0x40)
    0xe08: ve08 = RETURNDATASIZE 
    0xe09: ve09(0x20) = CONST 
    0xe0c: ve0c = LT ve08, ve09(0x20)
    0xe0d: ve0d = ISZERO ve0c
    0xe0e: ve0e(0xe16) = CONST 
    0xe11: JUMPI ve0e(0xe16), ve0d

    Begin block 0xe12
    prev=[0xe00], succ=[]
    =================================
    0xe12: ve12(0x0) = CONST 
    0xe15: REVERT ve12(0x0), ve12(0x0)

    Begin block 0xe16
    prev=[0xe00], succ=[0xe34, 0xe41]
    =================================
    0xe18: ve18 = MLOAD ve07
    0xe19: ve19(0xb) = CONST 
    0xe1b: ve1b = SLOAD ve19(0xb)
    0xe1f: ve1f(0x1) = CONST 
    0xe21: ve21(0xa0) = CONST 
    0xe23: ve23(0x2) = CONST 
    0xe25: ve25(0x10000000000000000000000000000000000000000) = EXP ve23(0x2), ve21(0xa0)
    0xe26: ve26(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve25(0x10000000000000000000000000000000000000000), ve1f(0x1)
    0xe29: ve29 = AND ve18, ve26(0xffffffffffffffffffffffffffffffffffffffff)
    0xe2b: ve2b = AND ve1b, ve26(0xffffffffffffffffffffffffffffffffffffffff)
    0xe2c: ve2c = EQ ve2b, ve29
    0xe2e: ve2e = ISZERO ve2c
    0xe30: ve30(0xe41) = CONST 
    0xe33: JUMPI ve30(0xe41), ve2c

    Begin block 0xe34
    prev=[0xe16], succ=[0xe41]
    =================================
    0xe35: ve35(0x1) = CONST 
    0xe37: ve37(0xa0) = CONST 
    0xe39: ve39(0x2) = CONST 
    0xe3b: ve3b(0x10000000000000000000000000000000000000000) = EXP ve39(0x2), ve37(0xa0)
    0xe3c: ve3c(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve3b(0x10000000000000000000000000000000000000000), ve35(0x1)
    0xe3e: ve3e = AND ve18, ve3c(0xffffffffffffffffffffffffffffffffffffffff)
    0xe3f: ve3f = ISZERO ve3e
    0xe40: ve40 = ISZERO ve3f
    0x6864: v6864(0xe41) = CONST 
    0x6884: JUMP v6864(0xe41)

    Begin block 0xe41
    prev=[0xe16, 0xe34], succ=[0xe48, 0xe4c]
    =================================
    0xe41_0x0: ve41_0 = PHI ve2e, ve40
    0xe42: ve42 = ISZERO ve41_0
    0xe43: ve43 = ISZERO ve42
    0xe44: ve44(0xe4c) = CONST 
    0xe47: JUMPI ve44(0xe4c), ve43

    Begin block 0xe48
    prev=[0xe41], succ=[]
    =================================
    0xe48: ve48(0x0) = CONST 
    0xe4b: REVERT ve48(0x0), ve48(0x0)

    Begin block 0xe4c
    prev=[0xe41], succ=[0x137b4]
    =================================
    0xe4d: ve4d(0xb) = CONST 
    0xe50: ve50 = SLOAD ve4d(0xb)
    0xe51: ve51(0xc) = CONST 
    0xe54: ve54 = SLOAD ve51(0xc)
    0xe55: ve55(0x1) = CONST 
    0xe57: ve57(0xa0) = CONST 
    0xe59: ve59(0x2) = CONST 
    0xe5b: ve5b(0x10000000000000000000000000000000000000000) = EXP ve59(0x2), ve57(0xa0)
    0xe5c: ve5c(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve5b(0x10000000000000000000000000000000000000000), ve55(0x1)
    0xe5f: ve5f = AND ve50, ve5c(0xffffffffffffffffffffffffffffffffffffffff)
    0xe60: ve60(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe75: ve75(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT ve60(0xffffffffffffffffffffffffffffffffffffffff)
    0xe78: ve78 = AND ve75(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), ve54
    0xe79: ve79 = OR ve78, ve5f
    0xe7c: SSTORE ve51(0xc), ve79
    0xe7f: ve7f = AND ve50, ve75(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0xe81: ve81 = AND ve18, ve5c(0xffffffffffffffffffffffffffffffffffffffff)
    0xe85: ve85 = OR ve81, ve7f
    0xe87: SSTORE ve4d(0xb), ve85
    0xe88: JUMP v47b(0x137b4)

    Begin block 0x137b4
    prev=[0xe4c], succ=[]
    =================================
    0x137b5: STOP 

}

function setBNTConverterAddress()() public {
    Begin block 0x482
    prev=[], succ=[0x48a, 0x48e]
    =================================
    0x483: v483 = CALLVALUE 
    0x485: v485 = ISZERO v483
    0x486: v486(0x48e) = CONST 
    0x489: JUMPI v486(0x48e), v485

    Begin block 0x48a
    prev=[0x482], succ=[]
    =================================
    0x48a: v48a(0x0) = CONST 
    0x48d: REVERT v48a(0x0), v48a(0x0)

    Begin block 0x48e
    prev=[0x482], succ=[0xe89]
    =================================
    0x490: v490(0x137d5) = CONST 
    0x493: v493(0xe89) = CONST 
    0x496: JUMP v493(0xe89)

    Begin block 0xe89
    prev=[0x48e], succ=[0xe9c, 0xea0]
    =================================
    0xe8a: ve8a(0x0) = CONST 
    0xe8c: ve8c = SLOAD ve8a(0x0)
    0xe8d: ve8d(0x1) = CONST 
    0xe8f: ve8f(0xa0) = CONST 
    0xe91: ve91(0x2) = CONST 
    0xe93: ve93(0x10000000000000000000000000000000000000000) = EXP ve91(0x2), ve8f(0xa0)
    0xe94: ve94(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve93(0x10000000000000000000000000000000000000000), ve8d(0x1)
    0xe95: ve95 = AND ve94(0xffffffffffffffffffffffffffffffffffffffff), ve8c
    0xe96: ve96 = CALLER 
    0xe97: ve97 = EQ ve96, ve95
    0xe98: ve98(0xea0) = CONST 
    0xe9b: JUMPI ve98(0xea0), ve97

    Begin block 0xe9c
    prev=[0xe89], succ=[]
    =================================
    0xe9c: ve9c(0x0) = CONST 
    0xe9f: REVERT ve9c(0x0), ve9c(0x0)

    Begin block 0xea0
    prev=[0xe89], succ=[0xf22, 0xf26]
    =================================
    0xea1: vea1(0xb) = CONST 
    0xea3: vea3 = SLOAD vea1(0xb)
    0xea4: vea4(0x40) = CONST 
    0xea7: vea7 = MLOAD vea4(0x40)
    0xea8: vea8(0xbb34534c00000000000000000000000000000000000000000000000000000000) = CONST 
    0xeca: MSTORE vea7, vea8(0xbb34534c00000000000000000000000000000000000000000000000000000000)
    0xecb: vecb(0x424e54436f6e7665727465720000000000000000000000000000000000000000) = CONST 
    0xeec: veec(0x4) = CONST 
    0xeef: veef = ADD vea7, veec(0x4)
    0xef0: MSTORE veef, vecb(0x424e54436f6e7665727465720000000000000000000000000000000000000000)
    0xef2: vef2 = MLOAD vea4(0x40)
    0xef3: vef3(0x1) = CONST 
    0xef5: vef5(0xa0) = CONST 
    0xef7: vef7(0x2) = CONST 
    0xef9: vef9(0x10000000000000000000000000000000000000000) = EXP vef7(0x2), vef5(0xa0)
    0xefa: vefa(0xffffffffffffffffffffffffffffffffffffffff) = SUB vef9(0x10000000000000000000000000000000000000000), vef3(0x1)
    0xefd: vefd = AND vea3, vefa(0xffffffffffffffffffffffffffffffffffffffff)
    0xeff: veff(0xbb34534c) = CONST 
    0xf05: vf05(0x24) = CONST 
    0xf09: vf09 = ADD vea7, vf05(0x24)
    0xf0b: vf0b(0x20) = CONST 
    0xf13: vf13 = SUB vea7, vef2
    0xf14: vf14 = ADD vf13, vf05(0x24)
    0xf16: vf16(0x0) = CONST 
    0xf1a: vf1a = EXTCODESIZE vefd
    0xf1b: vf1b = ISZERO vf1a
    0xf1d: vf1d = ISZERO vf1b
    0xf1e: vf1e(0xf26) = CONST 
    0xf21: JUMPI vf1e(0xf26), vf1d

    Begin block 0xf22
    prev=[0xea0], succ=[]
    =================================
    0xf22: vf22(0x0) = CONST 
    0xf25: REVERT vf22(0x0), vf22(0x0)

    Begin block 0xf26
    prev=[0xea0], succ=[0xf31, 0xf3a]
    =================================
    0xf28: vf28 = GAS 
    0xf29: vf29 = CALL vf28, vefd, vf16(0x0), vef2, vf14, vef2, vf0b(0x20)
    0xf2a: vf2a = ISZERO vf29
    0xf2c: vf2c = ISZERO vf2a
    0xf2d: vf2d(0xf3a) = CONST 
    0xf30: JUMPI vf2d(0xf3a), vf2c

    Begin block 0xf31
    prev=[0xf26], succ=[]
    =================================
    0xf31: vf31 = RETURNDATASIZE 
    0xf32: vf32(0x0) = CONST 
    0xf35: RETURNDATACOPY vf32(0x0), vf32(0x0), vf31
    0xf36: vf36 = RETURNDATASIZE 
    0xf37: vf37(0x0) = CONST 
    0xf39: REVERT vf37(0x0), vf36

    Begin block 0xf3a
    prev=[0xf26], succ=[0xf4c, 0xf50]
    =================================
    0xf3f: vf3f(0x40) = CONST 
    0xf41: vf41 = MLOAD vf3f(0x40)
    0xf42: vf42 = RETURNDATASIZE 
    0xf43: vf43(0x20) = CONST 
    0xf46: vf46 = LT vf42, vf43(0x20)
    0xf47: vf47 = ISZERO vf46
    0xf48: vf48(0xf50) = CONST 
    0xf4b: JUMPI vf48(0xf50), vf47

    Begin block 0xf4c
    prev=[0xf3a], succ=[]
    =================================
    0xf4c: vf4c(0x0) = CONST 
    0xf4f: REVERT vf4c(0x0), vf4c(0x0)

    Begin block 0xf50
    prev=[0xf3a], succ=[0x137d5]
    =================================
    0xf52: vf52 = MLOAD vf41
    0xf53: vf53(0xd) = CONST 
    0xf56: vf56 = SLOAD vf53(0xd)
    0xf57: vf57(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf6c: vf6c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vf57(0xffffffffffffffffffffffffffffffffffffffff)
    0xf6d: vf6d = AND vf6c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vf56
    0xf6e: vf6e(0x1) = CONST 
    0xf70: vf70(0xa0) = CONST 
    0xf72: vf72(0x2) = CONST 
    0xf74: vf74(0x10000000000000000000000000000000000000000) = EXP vf72(0x2), vf70(0xa0)
    0xf75: vf75(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf74(0x10000000000000000000000000000000000000000), vf6e(0x1)
    0xf78: vf78 = AND vf52, vf75(0xffffffffffffffffffffffffffffffffffffffff)
    0xf7c: vf7c = OR vf78, vf6d
    0xf7e: SSTORE vf53(0xd), vf7c
    0xf7f: JUMP v490(0x137d5)

    Begin block 0x137d5
    prev=[0xf50], succ=[]
    =================================
    0x137d6: STOP 

}

function prevReleaseBlockNumber()() public {
    Begin block 0x497
    prev=[], succ=[0x49f, 0x4a3]
    =================================
    0x498: v498 = CALLVALUE 
    0x49a: v49a = ISZERO v498
    0x49b: v49b(0x4a3) = CONST 
    0x49e: JUMPI v49b(0x4a3), v49a

    Begin block 0x49f
    prev=[0x497], succ=[]
    =================================
    0x49f: v49f(0x0) = CONST 
    0x4a2: REVERT v49f(0x0), v49f(0x0)

    Begin block 0x4a3
    prev=[0x497], succ=[0xf80]
    =================================
    0x4a5: v4a5(0x137f6) = CONST 
    0x4a8: v4a8(0xf80) = CONST 
    0x4ab: JUMP v4a8(0xf80)

    Begin block 0xf80
    prev=[0x4a3], succ=[0x137f6]
    =================================
    0xf81: vf81(0x9) = CONST 
    0xf83: vf83 = SLOAD vf81(0x9)
    0xf85: JUMP v4a5(0x137f6)

    Begin block 0x137f6
    prev=[0xf80], succ=[]
    =================================
    0x137f7: v137f7(0x40) = CONST 
    0x137fa: v137fa = MLOAD v137f7(0x40)
    0x137fd: MSTORE v137fa, vf83
    0x137fe: v137fe = MLOAD v137f7(0x40)
    0x13802: v13802 = SUB v137fa, v137fe
    0x13803: v13803(0x20) = CONST 
    0x13805: v13805 = ADD v13803(0x20), v13802
    0x13807: RETURN v137fe, v13805

}

function maxReleaseLimit()() public {
    Begin block 0x4ac
    prev=[], succ=[0x4b4, 0x4b8]
    =================================
    0x4ad: v4ad = CALLVALUE 
    0x4af: v4af = ISZERO v4ad
    0x4b0: v4b0(0x4b8) = CONST 
    0x4b3: JUMPI v4b0(0x4b8), v4af

    Begin block 0x4b4
    prev=[0x4ac], succ=[]
    =================================
    0x4b4: v4b4(0x0) = CONST 
    0x4b7: REVERT v4b4(0x0), v4b4(0x0)

    Begin block 0x4b8
    prev=[0x4ac], succ=[0xf86]
    =================================
    0x4ba: v4ba(0x13827) = CONST 
    0x4bd: v4bd(0xf86) = CONST 
    0x4c0: JUMP v4bd(0xf86)

    Begin block 0xf86
    prev=[0x4b8], succ=[0x13827]
    =================================
    0xf87: vf87(0x3) = CONST 
    0xf89: vf89 = SLOAD vf87(0x3)
    0xf8b: JUMP v4ba(0x13827)

    Begin block 0x13827
    prev=[0xf86], succ=[]
    =================================
    0x13828: v13828(0x40) = CONST 
    0x1382b: v1382b = MLOAD v13828(0x40)
    0x1382e: MSTORE v1382b, vf89
    0x1382f: v1382f = MLOAD v13828(0x40)
    0x13833: v13833 = SUB v1382b, v1382f
    0x13834: v13834(0x20) = CONST 
    0x13836: v13836 = ADD v13834(0x20), v13833
    0x13838: RETURN v1382f, v13836

}

function version()() public {
    Begin block 0x4c1
    prev=[], succ=[0x4c9, 0x4cd]
    =================================
    0x4c2: v4c2 = CALLVALUE 
    0x4c4: v4c4 = ISZERO v4c2
    0x4c5: v4c5(0x4cd) = CONST 
    0x4c8: JUMPI v4c5(0x4cd), v4c4

    Begin block 0x4c9
    prev=[0x4c1], succ=[]
    =================================
    0x4c9: v4c9(0x0) = CONST 
    0x4cc: REVERT v4c9(0x0), v4c9(0x0)

    Begin block 0x4cd
    prev=[0x4c1], succ=[0xf8c]
    =================================
    0x4cf: v4cf(0x4d6) = CONST 
    0x4d2: v4d2(0xf8c) = CONST 
    0x4d5: JUMP v4d2(0xf8c)

    Begin block 0xf8c
    prev=[0x4cd], succ=[0x4d6]
    =================================
    0xf8d: vf8d(0x1) = CONST 
    0xf8f: vf8f = SLOAD vf8d(0x1)
    0xf90: vf90(0xa0) = CONST 
    0xf92: vf92(0x2) = CONST 
    0xf94: vf94(0x10000000000000000000000000000000000000000) = EXP vf92(0x2), vf90(0xa0)
    0xf96: vf96 = DIV vf8f, vf94(0x10000000000000000000000000000000000000000)
    0xf97: vf97(0xffff) = CONST 
    0xf9a: vf9a = AND vf97(0xffff), vf96
    0xf9c: JUMP v4cf(0x4d6)

    Begin block 0x4d6
    prev=[0xf8c], succ=[]
    =================================
    0x4d7: v4d7(0x40) = CONST 
    0x4da: v4da = MLOAD v4d7(0x40)
    0x4db: v4db(0xffff) = CONST 
    0x4e0: v4e0 = AND vf9a, v4db(0xffff)
    0x4e2: MSTORE v4da, v4e0
    0x4e3: v4e3 = MLOAD v4d7(0x40)
    0x4e7: v4e7 = SUB v4da, v4e3
    0x4e8: v4e8(0x20) = CONST 
    0x4ea: v4ea = ADD v4e8(0x20), v4e7
    0x4ec: RETURN v4e3, v4ea

}

function BANCOR_CONVERTER_FACTORY()() public {
    Begin block 0x4ed
    prev=[], succ=[0x4f5, 0x4f9]
    =================================
    0x4ee: v4ee = CALLVALUE 
    0x4f0: v4f0 = ISZERO v4ee
    0x4f1: v4f1(0x4f9) = CONST 
    0x4f4: JUMPI v4f1(0x4f9), v4f0

    Begin block 0x4f5
    prev=[0x4ed], succ=[]
    =================================
    0x4f5: v4f5(0x0) = CONST 
    0x4f8: REVERT v4f5(0x0), v4f5(0x0)

    Begin block 0x4f9
    prev=[0x4ed], succ=[0xf9d]
    =================================
    0x4fb: v4fb(0x13858) = CONST 
    0x4fe: v4fe(0xf9d) = CONST 
    0x501: JUMP v4fe(0xf9d)

    Begin block 0xf9d
    prev=[0x4f9], succ=[0x13858]
    =================================
    0xf9e: vf9e(0x42616e636f72436f6e766572746572466163746f727900000000000000000000) = CONST 
    0xfc0: JUMP v4fb(0x13858)

    Begin block 0x13858
    prev=[0xf9d], succ=[]
    =================================
    0x13859: v13859(0x40) = CONST 
    0x1385c: v1385c = MLOAD v13859(0x40)
    0x1385f: MSTORE v1385c, vf9e(0x42616e636f72436f6e766572746572466163746f727900000000000000000000)
    0x13860: v13860 = MLOAD v13859(0x40)
    0x13864: v13864 = SUB v1385c, v13860
    0x13865: v13865(0x20) = CONST 
    0x13867: v13867 = ADD v13865(0x20), v13864
    0x13869: RETURN v13860, v13867

}

function withdrawTokens(address,address,uint256)() public {
    Begin block 0x502
    prev=[], succ=[0x50a, 0x50e]
    =================================
    0x503: v503 = CALLVALUE 
    0x505: v505 = ISZERO v503
    0x506: v506(0x50e) = CONST 
    0x509: JUMPI v506(0x50e), v505

    Begin block 0x50a
    prev=[0x502], succ=[]
    =================================
    0x50a: v50a(0x0) = CONST 
    0x50d: REVERT v50a(0x0), v50a(0x0)

    Begin block 0x50e
    prev=[0x502], succ=[0x13889]
    =================================
    0x510: v510(0x13889) = CONST 
    0x513: v513(0x1) = CONST 
    0x515: v515(0xa0) = CONST 
    0x517: v517(0x2) = CONST 
    0x519: v519(0x10000000000000000000000000000000000000000) = EXP v517(0x2), v515(0xa0)
    0x51a: v51a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v519(0x10000000000000000000000000000000000000000), v513(0x1)
    0x51b: v51b(0x4) = CONST 
    0x51d: v51d = CALLDATALOAD v51b(0x4)
    0x51f: v51f = AND v51a(0xffffffffffffffffffffffffffffffffffffffff), v51d
    0x521: v521(0x24) = CONST 
    0x523: v523 = CALLDATALOAD v521(0x24)
    0x524: v524 = AND v523, v51a(0xffffffffffffffffffffffffffffffffffffffff)
    0x525: v525(0x44) = CONST 
    0x527: v527 = CALLDATALOAD v525(0x44)
    0x528: v528(0xfc1) = CONST 
    0x52b: CALLPRIVATE v528(0xfc1), v527, v524, v51f, v510(0x13889)

    Begin block 0x13889
    prev=[0x50e], succ=[]
    =================================
    0x1388a: STOP 

}

function prevRegistry()() public {
    Begin block 0x52c
    prev=[], succ=[0x534, 0x538]
    =================================
    0x52d: v52d = CALLVALUE 
    0x52f: v52f = ISZERO v52d
    0x530: v530(0x538) = CONST 
    0x533: JUMPI v530(0x538), v52f

    Begin block 0x534
    prev=[0x52c], succ=[]
    =================================
    0x534: v534(0x0) = CONST 
    0x537: REVERT v534(0x0), v534(0x0)

    Begin block 0x538
    prev=[0x52c], succ=[0x10d3]
    =================================
    0x53a: v53a(0x138aa) = CONST 
    0x53d: v53d(0x10d3) = CONST 
    0x540: JUMP v53d(0x10d3)

    Begin block 0x10d3
    prev=[0x538], succ=[0x138aa]
    =================================
    0x10d4: v10d4(0xc) = CONST 
    0x10d6: v10d6 = SLOAD v10d4(0xc)
    0x10d7: v10d7(0x1) = CONST 
    0x10d9: v10d9(0xa0) = CONST 
    0x10db: v10db(0x2) = CONST 
    0x10dd: v10dd(0x10000000000000000000000000000000000000000) = EXP v10db(0x2), v10d9(0xa0)
    0x10de: v10de(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10dd(0x10000000000000000000000000000000000000000), v10d7(0x1)
    0x10df: v10df = AND v10de(0xffffffffffffffffffffffffffffffffffffffff), v10d6
    0x10e1: JUMP v53a(0x138aa)

    Begin block 0x138aa
    prev=[0x10d3], succ=[]
    =================================
    0x138ab: v138ab(0x40) = CONST 
    0x138ae: v138ae = MLOAD v138ab(0x40)
    0x138af: v138af(0x1) = CONST 
    0x138b1: v138b1(0xa0) = CONST 
    0x138b3: v138b3(0x2) = CONST 
    0x138b5: v138b5(0x10000000000000000000000000000000000000000) = EXP v138b3(0x2), v138b1(0xa0)
    0x138b6: v138b6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v138b5(0x10000000000000000000000000000000000000000), v138af(0x1)
    0x138b9: v138b9 = AND v10df, v138b6(0xffffffffffffffffffffffffffffffffffffffff)
    0x138bb: MSTORE v138ae, v138b9
    0x138bc: v138bc = MLOAD v138ab(0x40)
    0x138c0: v138c0 = SUB v138ae, v138bc
    0x138c1: v138c1(0x20) = CONST 
    0x138c3: v138c3 = ADD v138c1(0x20), v138c0
    0x138c5: RETURN v138bc, v138c3

}

function BNT_CONVERTER()() public {
    Begin block 0x541
    prev=[], succ=[0x549, 0x54d]
    =================================
    0x542: v542 = CALLVALUE 
    0x544: v544 = ISZERO v542
    0x545: v545(0x54d) = CONST 
    0x548: JUMPI v545(0x54d), v544

    Begin block 0x549
    prev=[0x541], succ=[]
    =================================
    0x549: v549(0x0) = CONST 
    0x54c: REVERT v549(0x0), v549(0x0)

    Begin block 0x54d
    prev=[0x541], succ=[0x10e2]
    =================================
    0x54f: v54f(0x138e5) = CONST 
    0x552: v552(0x10e2) = CONST 
    0x555: JUMP v552(0x10e2)

    Begin block 0x10e2
    prev=[0x54d], succ=[0x138e5]
    =================================
    0x10e3: v10e3(0x424e54436f6e7665727465720000000000000000000000000000000000000000) = CONST 
    0x1105: JUMP v54f(0x138e5)

    Begin block 0x138e5
    prev=[0x10e2], succ=[]
    =================================
    0x138e6: v138e6(0x40) = CONST 
    0x138e9: v138e9 = MLOAD v138e6(0x40)
    0x138ec: MSTORE v138e9, v10e3(0x424e54436f6e7665727465720000000000000000000000000000000000000000)
    0x138ed: v138ed = MLOAD v138e6(0x40)
    0x138f1: v138f1 = SUB v138e9, v138ed
    0x138f2: v138f2(0x20) = CONST 
    0x138f4: v138f4 = ADD v138f2(0x20), v138f1
    0x138f6: RETURN v138ed, v138f4

}

function BANCOR_FORMULA()() public {
    Begin block 0x556
    prev=[], succ=[0x55e, 0x562]
    =================================
    0x557: v557 = CALLVALUE 
    0x559: v559 = ISZERO v557
    0x55a: v55a(0x562) = CONST 
    0x55d: JUMPI v55a(0x562), v559

    Begin block 0x55e
    prev=[0x556], succ=[]
    =================================
    0x55e: v55e(0x0) = CONST 
    0x561: REVERT v55e(0x0), v55e(0x0)

    Begin block 0x562
    prev=[0x556], succ=[0x1106]
    =================================
    0x564: v564(0x13916) = CONST 
    0x567: v567(0x1106) = CONST 
    0x56a: JUMP v567(0x1106)

    Begin block 0x1106
    prev=[0x562], succ=[0x13916]
    =================================
    0x1107: v1107(0x42616e636f72466f726d756c6100000000000000000000000000000000000000) = CONST 
    0x1129: JUMP v564(0x13916)

    Begin block 0x13916
    prev=[0x1106], succ=[]
    =================================
    0x13917: v13917(0x40) = CONST 
    0x1391a: v1391a = MLOAD v13917(0x40)
    0x1391d: MSTORE v1391a, v1107(0x42616e636f72466f726d756c6100000000000000000000000000000000000000)
    0x1391e: v1391e = MLOAD v13917(0x40)
    0x13922: v13922 = SUB v1391a, v1391e
    0x13923: v13923(0x20) = CONST 
    0x13925: v13925 = ADD v13923(0x20), v13922
    0x13927: RETURN v1391e, v13925

}

function reportTx(bytes32,uint256,address,uint256,uint256)() public {
    Begin block 0x56b
    prev=[], succ=[0x573, 0x577]
    =================================
    0x56c: v56c = CALLVALUE 
    0x56e: v56e = ISZERO v56c
    0x56f: v56f(0x577) = CONST 
    0x572: JUMPI v56f(0x577), v56e

    Begin block 0x573
    prev=[0x56b], succ=[]
    =================================
    0x573: v573(0x0) = CONST 
    0x576: REVERT v573(0x0), v573(0x0)

    Begin block 0x577
    prev=[0x56b], succ=[0x13947]
    =================================
    0x579: v579(0x13947) = CONST 
    0x57c: v57c(0x4) = CONST 
    0x57e: v57e = CALLDATALOAD v57c(0x4)
    0x57f: v57f(0x24) = CONST 
    0x581: v581 = CALLDATALOAD v57f(0x24)
    0x582: v582(0x1) = CONST 
    0x584: v584(0xa0) = CONST 
    0x586: v586(0x2) = CONST 
    0x588: v588(0x10000000000000000000000000000000000000000) = EXP v586(0x2), v584(0xa0)
    0x589: v589(0xffffffffffffffffffffffffffffffffffffffff) = SUB v588(0x10000000000000000000000000000000000000000), v582(0x1)
    0x58a: v58a(0x44) = CONST 
    0x58c: v58c = CALLDATALOAD v58a(0x44)
    0x58d: v58d = AND v58c, v589(0xffffffffffffffffffffffffffffffffffffffff)
    0x58e: v58e(0x64) = CONST 
    0x590: v590 = CALLDATALOAD v58e(0x64)
    0x591: v591(0x84) = CONST 
    0x593: v593 = CALLDATALOAD v591(0x84)
    0x594: v594(0x112a) = CONST 
    0x597: CALLPRIVATE v594(0x112a), v593, v590, v58d, v581, v57e, v579(0x13947)

    Begin block 0x13947
    prev=[0x577], succ=[]
    =================================
    0x13948: STOP 

}

function setMinLimit(uint256)() public {
    Begin block 0x598
    prev=[], succ=[0x5a0, 0x5a4]
    =================================
    0x599: v599 = CALLVALUE 
    0x59b: v59b = ISZERO v599
    0x59c: v59c(0x5a4) = CONST 
    0x59f: JUMPI v59c(0x5a4), v59b

    Begin block 0x5a0
    prev=[0x598], succ=[]
    =================================
    0x5a0: v5a0(0x0) = CONST 
    0x5a3: REVERT v5a0(0x0), v5a0(0x0)

    Begin block 0x5a4
    prev=[0x598], succ=[0x13de]
    =================================
    0x5a6: v5a6(0x13968) = CONST 
    0x5a9: v5a9(0x4) = CONST 
    0x5ab: v5ab = CALLDATALOAD v5a9(0x4)
    0x5ac: v5ac(0x13de) = CONST 
    0x5af: JUMP v5ac(0x13de)

    Begin block 0x13de
    prev=[0x5a4], succ=[0x13f1, 0x13f5]
    =================================
    0x13df: v13df(0x0) = CONST 
    0x13e1: v13e1 = SLOAD v13df(0x0)
    0x13e2: v13e2(0x1) = CONST 
    0x13e4: v13e4(0xa0) = CONST 
    0x13e6: v13e6(0x2) = CONST 
    0x13e8: v13e8(0x10000000000000000000000000000000000000000) = EXP v13e6(0x2), v13e4(0xa0)
    0x13e9: v13e9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13e8(0x10000000000000000000000000000000000000000), v13e2(0x1)
    0x13ea: v13ea = AND v13e9(0xffffffffffffffffffffffffffffffffffffffff), v13e1
    0x13eb: v13eb = CALLER 
    0x13ec: v13ec = EQ v13eb, v13ea
    0x13ed: v13ed(0x13f5) = CONST 
    0x13f0: JUMPI v13ed(0x13f5), v13ec

    Begin block 0x13f1
    prev=[0x13de], succ=[]
    =================================
    0x13f1: v13f1(0x0) = CONST 
    0x13f4: REVERT v13f1(0x0), v13f1(0x0)

    Begin block 0x13f5
    prev=[0x13de], succ=[0x13968]
    =================================
    0x13f6: v13f6(0x4) = CONST 
    0x13f8: SSTORE v13f6(0x4), v5ab
    0x13f9: JUMP v5a6(0x13968)

    Begin block 0x13968
    prev=[0x13f5], succ=[]
    =================================
    0x13969: STOP 

}

function limitIncPerBlock()() public {
    Begin block 0x5b0
    prev=[], succ=[0x5b8, 0x5bc]
    =================================
    0x5b1: v5b1 = CALLVALUE 
    0x5b3: v5b3 = ISZERO v5b1
    0x5b4: v5b4(0x5bc) = CONST 
    0x5b7: JUMPI v5b4(0x5bc), v5b3

    Begin block 0x5b8
    prev=[0x5b0], succ=[]
    =================================
    0x5b8: v5b8(0x0) = CONST 
    0x5bb: REVERT v5b8(0x0), v5b8(0x0)

    Begin block 0x5bc
    prev=[0x5b0], succ=[0x13fa]
    =================================
    0x5be: v5be(0x13989) = CONST 
    0x5c1: v5c1(0x13fa) = CONST 
    0x5c4: JUMP v5c1(0x13fa)

    Begin block 0x13fa
    prev=[0x5bc], succ=[0x13989]
    =================================
    0x13fb: v13fb(0x7) = CONST 
    0x13fd: v13fd = SLOAD v13fb(0x7)
    0x13ff: JUMP v5be(0x13989)

    Begin block 0x13989
    prev=[0x13fa], succ=[]
    =================================
    0x1398a: v1398a(0x40) = CONST 
    0x1398d: v1398d = MLOAD v1398a(0x40)
    0x13990: MSTORE v1398d, v13fd
    0x13991: v13991 = MLOAD v1398a(0x40)
    0x13995: v13995 = SUB v1398d, v13991
    0x13996: v13996(0x20) = CONST 
    0x13998: v13998 = ADD v13996(0x20), v13995
    0x1399a: RETURN v13991, v13998

}

function acceptOwnership()() public {
    Begin block 0x5c5
    prev=[], succ=[0x5cd, 0x5d1]
    =================================
    0x5c6: v5c6 = CALLVALUE 
    0x5c8: v5c8 = ISZERO v5c6
    0x5c9: v5c9(0x5d1) = CONST 
    0x5cc: JUMPI v5c9(0x5d1), v5c8

    Begin block 0x5cd
    prev=[0x5c5], succ=[]
    =================================
    0x5cd: v5cd(0x0) = CONST 
    0x5d0: REVERT v5cd(0x0), v5cd(0x0)

    Begin block 0x5d1
    prev=[0x5c5], succ=[0x139ba]
    =================================
    0x5d3: v5d3(0x139ba) = CONST 
    0x5d6: v5d6(0x1400) = CONST 
    0x5d9: CALLPRIVATE v5d6(0x1400), v5d3(0x139ba)

    Begin block 0x139ba
    prev=[0x5d1], succ=[]
    =================================
    0x139bb: STOP 

}

function registry()() public {
    Begin block 0x5da
    prev=[], succ=[0x5e2, 0x5e6]
    =================================
    0x5db: v5db = CALLVALUE 
    0x5dd: v5dd = ISZERO v5db
    0x5de: v5de(0x5e6) = CONST 
    0x5e1: JUMPI v5de(0x5e6), v5dd

    Begin block 0x5e2
    prev=[0x5da], succ=[]
    =================================
    0x5e2: v5e2(0x0) = CONST 
    0x5e5: REVERT v5e2(0x0), v5e2(0x0)

    Begin block 0x5e6
    prev=[0x5da], succ=[0x1488]
    =================================
    0x5e8: v5e8(0x139db) = CONST 
    0x5eb: v5eb(0x1488) = CONST 
    0x5ee: JUMP v5eb(0x1488)

    Begin block 0x1488
    prev=[0x5e6], succ=[0x139db]
    =================================
    0x1489: v1489(0xb) = CONST 
    0x148b: v148b = SLOAD v1489(0xb)
    0x148c: v148c(0x1) = CONST 
    0x148e: v148e(0xa0) = CONST 
    0x1490: v1490(0x2) = CONST 
    0x1492: v1492(0x10000000000000000000000000000000000000000) = EXP v1490(0x2), v148e(0xa0)
    0x1493: v1493(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1492(0x10000000000000000000000000000000000000000), v148c(0x1)
    0x1494: v1494 = AND v1493(0xffffffffffffffffffffffffffffffffffffffff), v148b
    0x1496: JUMP v5e8(0x139db)

    Begin block 0x139db
    prev=[0x1488], succ=[]
    =================================
    0x139dc: v139dc(0x40) = CONST 
    0x139df: v139df = MLOAD v139dc(0x40)
    0x139e0: v139e0(0x1) = CONST 
    0x139e2: v139e2(0xa0) = CONST 
    0x139e4: v139e4(0x2) = CONST 
    0x139e6: v139e6(0x10000000000000000000000000000000000000000) = EXP v139e4(0x2), v139e2(0xa0)
    0x139e7: v139e7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v139e6(0x10000000000000000000000000000000000000000), v139e0(0x1)
    0x139ea: v139ea = AND v1494, v139e7(0xffffffffffffffffffffffffffffffffffffffff)
    0x139ec: MSTORE v139df, v139ea
    0x139ed: v139ed = MLOAD v139dc(0x40)
    0x139f1: v139f1 = SUB v139df, v139ed
    0x139f2: v139f2(0x20) = CONST 
    0x139f4: v139f4 = ADD v139f2(0x20), v139f1
    0x139f6: RETURN v139ed, v139f4

}

function CONTRACT_FEATURES()() public {
    Begin block 0x5ef
    prev=[], succ=[0x5f7, 0x5fb]
    =================================
    0x5f0: v5f0 = CALLVALUE 
    0x5f2: v5f2 = ISZERO v5f0
    0x5f3: v5f3(0x5fb) = CONST 
    0x5f6: JUMPI v5f3(0x5fb), v5f2

    Begin block 0x5f7
    prev=[0x5ef], succ=[]
    =================================
    0x5f7: v5f7(0x0) = CONST 
    0x5fa: REVERT v5f7(0x0), v5f7(0x0)

    Begin block 0x5fb
    prev=[0x5ef], succ=[0x1497]
    =================================
    0x5fd: v5fd(0x13a16) = CONST 
    0x600: v600(0x1497) = CONST 
    0x603: JUMP v600(0x1497)

    Begin block 0x1497
    prev=[0x5fb], succ=[0x13a16]
    =================================
    0x1498: v1498(0x436f6e7472616374466561747572657300000000000000000000000000000000) = CONST 
    0x14ba: JUMP v5fd(0x13a16)

    Begin block 0x13a16
    prev=[0x1497], succ=[]
    =================================
    0x13a17: v13a17(0x40) = CONST 
    0x13a1a: v13a1a = MLOAD v13a17(0x40)
    0x13a1d: MSTORE v13a1a, v1498(0x436f6e7472616374466561747572657300000000000000000000000000000000)
    0x13a1e: v13a1e = MLOAD v13a17(0x40)
    0x13a22: v13a22 = SUB v13a1a, v13a1e
    0x13a23: v13a23(0x20) = CONST 
    0x13a25: v13a25 = ADD v13a23(0x20), v13a22
    0x13a27: RETURN v13a1e, v13a25

}

function reportedTxs(uint256,address)() public {
    Begin block 0x604
    prev=[], succ=[0x60c, 0x610]
    =================================
    0x605: v605 = CALLVALUE 
    0x607: v607 = ISZERO v605
    0x608: v608(0x610) = CONST 
    0x60b: JUMPI v608(0x610), v607

    Begin block 0x60c
    prev=[0x604], succ=[]
    =================================
    0x60c: v60c(0x0) = CONST 
    0x60f: REVERT v60c(0x0), v60c(0x0)

    Begin block 0x610
    prev=[0x604], succ=[0x14bb]
    =================================
    0x612: v612(0x13a47) = CONST 
    0x615: v615(0x4) = CONST 
    0x617: v617 = CALLDATALOAD v615(0x4)
    0x618: v618(0x1) = CONST 
    0x61a: v61a(0xa0) = CONST 
    0x61c: v61c(0x2) = CONST 
    0x61e: v61e(0x10000000000000000000000000000000000000000) = EXP v61c(0x2), v61a(0xa0)
    0x61f: v61f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v61e(0x10000000000000000000000000000000000000000), v618(0x1)
    0x620: v620(0x24) = CONST 
    0x622: v622 = CALLDATALOAD v620(0x24)
    0x623: v623 = AND v622, v61f(0xffffffffffffffffffffffffffffffffffffffff)
    0x624: v624(0x14bb) = CONST 
    0x627: JUMP v624(0x14bb)

    Begin block 0x14bb
    prev=[0x610], succ=[0x13a47]
    =================================
    0x14bc: v14bc(0x11) = CONST 
    0x14be: v14be(0x20) = CONST 
    0x14c2: MSTORE v14be(0x20), v14bc(0x11)
    0x14c3: v14c3(0x0) = CONST 
    0x14c7: MSTORE v14c3(0x0), v617
    0x14c8: v14c8(0x40) = CONST 
    0x14cc: v14cc = SHA3 v14c3(0x0), v14c8(0x40)
    0x14cf: MSTORE v14be(0x20), v14cc
    0x14d2: MSTORE v14c3(0x0), v623
    0x14d4: v14d4 = SHA3 v14c3(0x0), v14c8(0x40)
    0x14d5: v14d5 = SLOAD v14d4
    0x14d6: v14d6(0xff) = CONST 
    0x14d8: v14d8 = AND v14d6(0xff), v14d5
    0x14da: JUMP v612(0x13a47)

    Begin block 0x13a47
    prev=[0x14bb], succ=[]
    =================================
    0x13a48: v13a48(0x40) = CONST 
    0x13a4b: v13a4b = MLOAD v13a48(0x40)
    0x13a4d: v13a4d = ISZERO v14d8
    0x13a4e: v13a4e = ISZERO v13a4d
    0x13a50: MSTORE v13a4b, v13a4e
    0x13a51: v13a51 = MLOAD v13a48(0x40)
    0x13a55: v13a55 = SUB v13a4b, v13a51
    0x13a56: v13a56(0x20) = CONST 
    0x13a58: v13a58 = ADD v13a56(0x20), v13a55
    0x13a5a: RETURN v13a51, v13a58

}

function owner()() public {
    Begin block 0x628
    prev=[], succ=[0x630, 0x634]
    =================================
    0x629: v629 = CALLVALUE 
    0x62b: v62b = ISZERO v629
    0x62c: v62c(0x634) = CONST 
    0x62f: JUMPI v62c(0x634), v62b

    Begin block 0x630
    prev=[0x628], succ=[]
    =================================
    0x630: v630(0x0) = CONST 
    0x633: REVERT v630(0x0), v630(0x0)

    Begin block 0x634
    prev=[0x628], succ=[0x14db]
    =================================
    0x636: v636(0x13a7a) = CONST 
    0x639: v639(0x14db) = CONST 
    0x63c: JUMP v639(0x14db)

    Begin block 0x14db
    prev=[0x634], succ=[0x13a7a]
    =================================
    0x14dc: v14dc(0x0) = CONST 
    0x14de: v14de = SLOAD v14dc(0x0)
    0x14df: v14df(0x1) = CONST 
    0x14e1: v14e1(0xa0) = CONST 
    0x14e3: v14e3(0x2) = CONST 
    0x14e5: v14e5(0x10000000000000000000000000000000000000000) = EXP v14e3(0x2), v14e1(0xa0)
    0x14e6: v14e6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14e5(0x10000000000000000000000000000000000000000), v14df(0x1)
    0x14e7: v14e7 = AND v14e6(0xffffffffffffffffffffffffffffffffffffffff), v14de
    0x14e9: JUMP v636(0x13a7a)

    Begin block 0x13a7a
    prev=[0x14db], succ=[]
    =================================
    0x13a7b: v13a7b(0x40) = CONST 
    0x13a7e: v13a7e = MLOAD v13a7b(0x40)
    0x13a7f: v13a7f(0x1) = CONST 
    0x13a81: v13a81(0xa0) = CONST 
    0x13a83: v13a83(0x2) = CONST 
    0x13a85: v13a85(0x10000000000000000000000000000000000000000) = EXP v13a83(0x2), v13a81(0xa0)
    0x13a86: v13a86(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13a85(0x10000000000000000000000000000000000000000), v13a7f(0x1)
    0x13a89: v13a89 = AND v14e7, v13a86(0xffffffffffffffffffffffffffffffffffffffff)
    0x13a8b: MSTORE v13a7e, v13a89
    0x13a8c: v13a8c = MLOAD v13a7b(0x40)
    0x13a90: v13a90 = SUB v13a7e, v13a8c
    0x13a91: v13a91(0x20) = CONST 
    0x13a93: v13a93 = ADD v13a91(0x20), v13a90
    0x13a95: RETURN v13a8c, v13a93

}

function BANCOR_NETWORK()() public {
    Begin block 0x63d
    prev=[], succ=[0x645, 0x649]
    =================================
    0x63e: v63e = CALLVALUE 
    0x640: v640 = ISZERO v63e
    0x641: v641(0x649) = CONST 
    0x644: JUMPI v641(0x649), v640

    Begin block 0x645
    prev=[0x63d], succ=[]
    =================================
    0x645: v645(0x0) = CONST 
    0x648: REVERT v645(0x0), v645(0x0)

    Begin block 0x649
    prev=[0x63d], succ=[0x14ea]
    =================================
    0x64b: v64b(0x13ab5) = CONST 
    0x64e: v64e(0x14ea) = CONST 
    0x651: JUMP v64e(0x14ea)

    Begin block 0x14ea
    prev=[0x649], succ=[0x13ab5]
    =================================
    0x14eb: v14eb(0x42616e636f724e6574776f726b00000000000000000000000000000000000000) = CONST 
    0x150d: JUMP v64b(0x13ab5)

    Begin block 0x13ab5
    prev=[0x14ea], succ=[]
    =================================
    0x13ab6: v13ab6(0x40) = CONST 
    0x13ab9: v13ab9 = MLOAD v13ab6(0x40)
    0x13abc: MSTORE v13ab9, v14eb(0x42616e636f724e6574776f726b00000000000000000000000000000000000000)
    0x13abd: v13abd = MLOAD v13ab6(0x40)
    0x13ac1: v13ac1 = SUB v13ab9, v13abd
    0x13ac2: v13ac2(0x20) = CONST 
    0x13ac4: v13ac4 = ADD v13ac2(0x20), v13ac1
    0x13ac6: RETURN v13abd, v13ac4

}

function BANCOR_GAS_PRICE_LIMIT()() public {
    Begin block 0x652
    prev=[], succ=[0x65a, 0x65e]
    =================================
    0x653: v653 = CALLVALUE 
    0x655: v655 = ISZERO v653
    0x656: v656(0x65e) = CONST 
    0x659: JUMPI v656(0x65e), v655

    Begin block 0x65a
    prev=[0x652], succ=[]
    =================================
    0x65a: v65a(0x0) = CONST 
    0x65d: REVERT v65a(0x0), v65a(0x0)

    Begin block 0x65e
    prev=[0x652], succ=[0x150e]
    =================================
    0x660: v660(0x13ae6) = CONST 
    0x663: v663(0x150e) = CONST 
    0x666: JUMP v663(0x150e)

    Begin block 0x150e
    prev=[0x65e], succ=[0x13ae6]
    =================================
    0x150f: v150f(0x42616e636f7247617350726963654c696d697400000000000000000000000000) = CONST 
    0x1531: JUMP v660(0x13ae6)

    Begin block 0x13ae6
    prev=[0x150e], succ=[]
    =================================
    0x13ae7: v13ae7(0x40) = CONST 
    0x13aea: v13aea = MLOAD v13ae7(0x40)
    0x13aed: MSTORE v13aea, v150f(0x42616e636f7247617350726963654c696d697400000000000000000000000000)
    0x13aee: v13aee = MLOAD v13ae7(0x40)
    0x13af2: v13af2 = SUB v13aea, v13aee
    0x13af3: v13af3(0x20) = CONST 
    0x13af5: v13af5 = ADD v13af3(0x20), v13af2
    0x13af7: RETURN v13aee, v13af5

}

function reportingEnabled()() public {
    Begin block 0x667
    prev=[], succ=[0x66f, 0x673]
    =================================
    0x668: v668 = CALLVALUE 
    0x66a: v66a = ISZERO v668
    0x66b: v66b(0x673) = CONST 
    0x66e: JUMPI v66b(0x673), v66a

    Begin block 0x66f
    prev=[0x667], succ=[]
    =================================
    0x66f: v66f(0x0) = CONST 
    0x672: REVERT v66f(0x0), v66f(0x0)

    Begin block 0x673
    prev=[0x667], succ=[0x1532]
    =================================
    0x675: v675(0x13b17) = CONST 
    0x678: v678(0x1532) = CONST 
    0x67b: JUMP v678(0x1532)

    Begin block 0x1532
    prev=[0x673], succ=[0x13b17]
    =================================
    0x1533: v1533(0xe) = CONST 
    0x1535: v1535 = SLOAD v1533(0xe)
    0x1536: v1536(0xa8) = CONST 
    0x1538: v1538(0x2) = CONST 
    0x153a: v153a(0x1000000000000000000000000000000000000000000) = EXP v1538(0x2), v1536(0xa8)
    0x153c: v153c = DIV v1535, v153a(0x1000000000000000000000000000000000000000000)
    0x153d: v153d(0xff) = CONST 
    0x153f: v153f = AND v153d(0xff), v153c
    0x1541: JUMP v675(0x13b17)

    Begin block 0x13b17
    prev=[0x1532], succ=[]
    =================================
    0x13b18: v13b18(0x40) = CONST 
    0x13b1b: v13b1b = MLOAD v13b18(0x40)
    0x13b1d: v13b1d = ISZERO v153f
    0x13b1e: v13b1e = ISZERO v13b1d
    0x13b20: MSTORE v13b1b, v13b1e
    0x13b21: v13b21 = MLOAD v13b18(0x40)
    0x13b25: v13b25 = SUB v13b1b, v13b21
    0x13b26: v13b26(0x20) = CONST 
    0x13b28: v13b28 = ADD v13b26(0x20), v13b25
    0x13b2a: RETURN v13b21, v13b28

}

function transactions(uint256)() public {
    Begin block 0x67c
    prev=[], succ=[0x684, 0x688]
    =================================
    0x67d: v67d = CALLVALUE 
    0x67f: v67f = ISZERO v67d
    0x680: v680(0x688) = CONST 
    0x683: JUMPI v680(0x688), v67f

    Begin block 0x684
    prev=[0x67c], succ=[]
    =================================
    0x684: v684(0x0) = CONST 
    0x687: REVERT v684(0x0), v684(0x0)

    Begin block 0x688
    prev=[0x67c], succ=[0x1542]
    =================================
    0x68a: v68a(0x694) = CONST 
    0x68d: v68d(0x4) = CONST 
    0x68f: v68f = CALLDATALOAD v68d(0x4)
    0x690: v690(0x1542) = CONST 
    0x693: JUMP v690(0x1542)

    Begin block 0x1542
    prev=[0x688], succ=[0x694]
    =================================
    0x1543: v1543(0xf) = CONST 
    0x1545: v1545(0x20) = CONST 
    0x1547: MSTORE v1545(0x20), v1543(0xf)
    0x1548: v1548(0x0) = CONST 
    0x154c: MSTORE v1548(0x0), v68f
    0x154d: v154d(0x40) = CONST 
    0x1550: v1550 = SHA3 v1548(0x0), v154d(0x40)
    0x1552: v1552 = SLOAD v1550
    0x1553: v1553(0x1) = CONST 
    0x1556: v1556 = ADD v1550, v1553(0x1)
    0x1557: v1557 = SLOAD v1556
    0x1558: v1558(0x2) = CONST 
    0x155c: v155c = ADD v1550, v1558(0x2)
    0x155d: v155d = SLOAD v155c
    0x1561: v1561(0x1) = CONST 
    0x1563: v1563(0xa0) = CONST 
    0x1565: v1565(0x2) = CONST 
    0x1567: v1567(0x10000000000000000000000000000000000000000) = EXP v1565(0x2), v1563(0xa0)
    0x1568: v1568(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1567(0x10000000000000000000000000000000000000000), v1561(0x1)
    0x156a: v156a = AND v155d, v1568(0xffffffffffffffffffffffffffffffffffffffff)
    0x156c: v156c(0xff) = CONST 
    0x156e: v156e(0xa0) = CONST 
    0x1570: v1570(0x2) = CONST 
    0x1572: v1572(0x10000000000000000000000000000000000000000) = EXP v1570(0x2), v156e(0xa0)
    0x1574: v1574 = DIV v155d, v1572(0x10000000000000000000000000000000000000000)
    0x1576: v1576 = AND v156c(0xff), v1574
    0x1578: v1578(0xa8) = CONST 
    0x157a: v157a(0x2) = CONST 
    0x157c: v157c(0x1000000000000000000000000000000000000000000) = EXP v157a(0x2), v1578(0xa8)
    0x157e: v157e = DIV v155d, v157c(0x1000000000000000000000000000000000000000000)
    0x157f: v157f = AND v157e, v156c(0xff)
    0x1581: JUMP v68a(0x694)

    Begin block 0x694
    prev=[0x1542], succ=[]
    =================================
    0x695: v695(0x40) = CONST 
    0x698: v698 = MLOAD v695(0x40)
    0x69b: MSTORE v698, v1552
    0x69c: v69c(0x20) = CONST 
    0x69f: v69f = ADD v698, v69c(0x20)
    0x6a3: MSTORE v69f, v1557
    0x6a4: v6a4(0x1) = CONST 
    0x6a6: v6a6(0xa0) = CONST 
    0x6a8: v6a8(0x2) = CONST 
    0x6aa: v6aa(0x10000000000000000000000000000000000000000) = EXP v6a8(0x2), v6a6(0xa0)
    0x6ab: v6ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6aa(0x10000000000000000000000000000000000000000), v6a4(0x1)
    0x6ae: v6ae = AND v156a, v6ab(0xffffffffffffffffffffffffffffffffffffffff)
    0x6b1: v6b1 = ADD v695(0x40), v698
    0x6b2: MSTORE v6b1, v6ae
    0x6b3: v6b3(0xff) = CONST 
    0x6b5: v6b5 = AND v6b3(0xff), v1576
    0x6b6: v6b6(0x60) = CONST 
    0x6b9: v6b9 = ADD v698, v6b6(0x60)
    0x6ba: MSTORE v6b9, v6b5
    0x6bb: v6bb = ISZERO v157f
    0x6bc: v6bc = ISZERO v6bb
    0x6bd: v6bd(0x80) = CONST 
    0x6c0: v6c0 = ADD v698, v6bd(0x80)
    0x6c1: MSTORE v6c0, v6bc
    0x6c2: v6c2 = MLOAD v695(0x40)
    0x6c6: v6c6 = SUB v698, v6c2
    0x6c7: v6c7(0xa0) = CONST 
    0x6c9: v6c9 = ADD v6c7(0xa0), v6c6
    0x6cb: RETURN v6c2, v6c9

}

function setLimitIncPerBlock(uint256)() public {
    Begin block 0x6cc
    prev=[], succ=[0x6d4, 0x6d8]
    =================================
    0x6cd: v6cd = CALLVALUE 
    0x6cf: v6cf = ISZERO v6cd
    0x6d0: v6d0(0x6d8) = CONST 
    0x6d3: JUMPI v6d0(0x6d8), v6cf

    Begin block 0x6d4
    prev=[0x6cc], succ=[]
    =================================
    0x6d4: v6d4(0x0) = CONST 
    0x6d7: REVERT v6d4(0x0), v6d4(0x0)

    Begin block 0x6d8
    prev=[0x6cc], succ=[0x1582]
    =================================
    0x6da: v6da(0x13b4a) = CONST 
    0x6dd: v6dd(0x4) = CONST 
    0x6df: v6df = CALLDATALOAD v6dd(0x4)
    0x6e0: v6e0(0x1582) = CONST 
    0x6e3: JUMP v6e0(0x1582)

    Begin block 0x1582
    prev=[0x6d8], succ=[0x1595, 0x1599]
    =================================
    0x1583: v1583(0x0) = CONST 
    0x1585: v1585 = SLOAD v1583(0x0)
    0x1586: v1586(0x1) = CONST 
    0x1588: v1588(0xa0) = CONST 
    0x158a: v158a(0x2) = CONST 
    0x158c: v158c(0x10000000000000000000000000000000000000000) = EXP v158a(0x2), v1588(0xa0)
    0x158d: v158d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v158c(0x10000000000000000000000000000000000000000), v1586(0x1)
    0x158e: v158e = AND v158d(0xffffffffffffffffffffffffffffffffffffffff), v1585
    0x158f: v158f = CALLER 
    0x1590: v1590 = EQ v158f, v158e
    0x1591: v1591(0x1599) = CONST 
    0x1594: JUMPI v1591(0x1599), v1590

    Begin block 0x1595
    prev=[0x1582], succ=[]
    =================================
    0x1595: v1595(0x0) = CONST 
    0x1598: REVERT v1595(0x0), v1595(0x0)

    Begin block 0x1599
    prev=[0x1582], succ=[0x13b4a]
    =================================
    0x159a: v159a(0x7) = CONST 
    0x159c: SSTORE v159a(0x7), v6df
    0x159d: JUMP v6da(0x13b4a)

    Begin block 0x13b4a
    prev=[0x1599], succ=[]
    =================================
    0x13b4b: STOP 

}

function enableXTransfers(bool)() public {
    Begin block 0x6e4
    prev=[], succ=[0x6ec, 0x6f0]
    =================================
    0x6e5: v6e5 = CALLVALUE 
    0x6e7: v6e7 = ISZERO v6e5
    0x6e8: v6e8(0x6f0) = CONST 
    0x6eb: JUMPI v6e8(0x6f0), v6e7

    Begin block 0x6ec
    prev=[0x6e4], succ=[]
    =================================
    0x6ec: v6ec(0x0) = CONST 
    0x6ef: REVERT v6ec(0x0), v6ec(0x0)

    Begin block 0x6f0
    prev=[0x6e4], succ=[0x159e]
    =================================
    0x6f2: v6f2(0x13b6b) = CONST 
    0x6f5: v6f5(0x4) = CONST 
    0x6f7: v6f7 = CALLDATALOAD v6f5(0x4)
    0x6f8: v6f8 = ISZERO v6f7
    0x6f9: v6f9 = ISZERO v6f8
    0x6fa: v6fa(0x159e) = CONST 
    0x6fd: JUMP v6fa(0x159e)

    Begin block 0x159e
    prev=[0x6f0], succ=[0x15b1, 0x15b5]
    =================================
    0x159f: v159f(0x0) = CONST 
    0x15a1: v15a1 = SLOAD v159f(0x0)
    0x15a2: v15a2(0x1) = CONST 
    0x15a4: v15a4(0xa0) = CONST 
    0x15a6: v15a6(0x2) = CONST 
    0x15a8: v15a8(0x10000000000000000000000000000000000000000) = EXP v15a6(0x2), v15a4(0xa0)
    0x15a9: v15a9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15a8(0x10000000000000000000000000000000000000000), v15a2(0x1)
    0x15aa: v15aa = AND v15a9(0xffffffffffffffffffffffffffffffffffffffff), v15a1
    0x15ab: v15ab = CALLER 
    0x15ac: v15ac = EQ v15ab, v15aa
    0x15ad: v15ad(0x15b5) = CONST 
    0x15b0: JUMPI v15ad(0x15b5), v15ac

    Begin block 0x15b1
    prev=[0x159e], succ=[]
    =================================
    0x15b1: v15b1(0x0) = CONST 
    0x15b4: REVERT v15b1(0x0), v15b1(0x0)

    Begin block 0x15b5
    prev=[0x159e], succ=[0x13b6b]
    =================================
    0x15b6: v15b6(0xe) = CONST 
    0x15b9: v15b9 = SLOAD v15b6(0xe)
    0x15bb: v15bb = ISZERO v6f9
    0x15bc: v15bc = ISZERO v15bb
    0x15bd: v15bd(0xa0) = CONST 
    0x15bf: v15bf(0x2) = CONST 
    0x15c1: v15c1(0x10000000000000000000000000000000000000000) = EXP v15bf(0x2), v15bd(0xa0)
    0x15c2: v15c2 = MUL v15c1(0x10000000000000000000000000000000000000000), v15bc
    0x15c3: v15c3(0xff0000000000000000000000000000000000000000) = CONST 
    0x15d9: v15d9(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v15c3(0xff0000000000000000000000000000000000000000)
    0x15dc: v15dc = AND v15b9, v15d9(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff)
    0x15e0: v15e0 = OR v15dc, v15c2
    0x15e2: SSTORE v15b6(0xe), v15e0
    0x15e3: JUMP v6f2(0x13b6b)

    Begin block 0x13b6b
    prev=[0x15b5], succ=[]
    =================================
    0x13b6c: STOP 

}

function maxLockLimit()() public {
    Begin block 0x6fe
    prev=[], succ=[0x706, 0x70a]
    =================================
    0x6ff: v6ff = CALLVALUE 
    0x701: v701 = ISZERO v6ff
    0x702: v702(0x70a) = CONST 
    0x705: JUMPI v702(0x70a), v701

    Begin block 0x706
    prev=[0x6fe], succ=[]
    =================================
    0x706: v706(0x0) = CONST 
    0x709: REVERT v706(0x0), v706(0x0)

    Begin block 0x70a
    prev=[0x6fe], succ=[0x15e4]
    =================================
    0x70c: v70c(0x13b8c) = CONST 
    0x70f: v70f(0x15e4) = CONST 
    0x712: JUMP v70f(0x15e4)

    Begin block 0x15e4
    prev=[0x70a], succ=[0x13b8c]
    =================================
    0x15e5: v15e5(0x2) = CONST 
    0x15e7: v15e7 = SLOAD v15e5(0x2)
    0x15e9: JUMP v70c(0x13b8c)

    Begin block 0x13b8c
    prev=[0x15e4], succ=[]
    =================================
    0x13b8d: v13b8d(0x40) = CONST 
    0x13b90: v13b90 = MLOAD v13b8d(0x40)
    0x13b93: MSTORE v13b90, v15e7
    0x13b94: v13b94 = MLOAD v13b8d(0x40)
    0x13b98: v13b98 = SUB v13b90, v13b94
    0x13b99: v13b99(0x20) = CONST 
    0x13b9b: v13b9b = ADD v13b99(0x20), v13b98
    0x13b9d: RETURN v13b94, v13b9b

}

function getXTransferAmount(uint256,address)() public {
    Begin block 0x713
    prev=[], succ=[0x71b, 0x71f]
    =================================
    0x714: v714 = CALLVALUE 
    0x716: v716 = ISZERO v714
    0x717: v717(0x71f) = CONST 
    0x71a: JUMPI v717(0x71f), v716

    Begin block 0x71b
    prev=[0x713], succ=[]
    =================================
    0x71b: v71b(0x0) = CONST 
    0x71e: REVERT v71b(0x0), v71b(0x0)

    Begin block 0x71f
    prev=[0x713], succ=[0x13bbd]
    =================================
    0x721: v721(0x13bbd) = CONST 
    0x724: v724(0x4) = CONST 
    0x726: v726 = CALLDATALOAD v724(0x4)
    0x727: v727(0x1) = CONST 
    0x729: v729(0xa0) = CONST 
    0x72b: v72b(0x2) = CONST 
    0x72d: v72d(0x10000000000000000000000000000000000000000) = EXP v72b(0x2), v729(0xa0)
    0x72e: v72e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v72d(0x10000000000000000000000000000000000000000), v727(0x1)
    0x72f: v72f(0x24) = CONST 
    0x731: v731 = CALLDATALOAD v72f(0x24)
    0x732: v732 = AND v731, v72e(0xffffffffffffffffffffffffffffffffffffffff)
    0x733: v733(0x15ea) = CONST 
    0x736: v736_0 = CALLPRIVATE v733(0x15ea), v732, v726, v721(0x13bbd)

    Begin block 0x13bbd
    prev=[0x71f], succ=[]
    =================================
    0x13bbe: v13bbe(0x40) = CONST 
    0x13bc1: v13bc1 = MLOAD v13bbe(0x40)
    0x13bc4: MSTORE v13bc1, v736_0
    0x13bc5: v13bc5 = MLOAD v13bbe(0x40)
    0x13bc9: v13bc9 = SUB v13bc1, v13bc5
    0x13bca: v13bca(0x20) = CONST 
    0x13bcc: v13bcc = ADD v13bca(0x20), v13bc9
    0x13bce: RETURN v13bc5, v13bcc

}

function setMaxLockLimit(uint256)() public {
    Begin block 0x737
    prev=[], succ=[0x73f, 0x743]
    =================================
    0x738: v738 = CALLVALUE 
    0x73a: v73a = ISZERO v738
    0x73b: v73b(0x743) = CONST 
    0x73e: JUMPI v73b(0x743), v73a

    Begin block 0x73f
    prev=[0x737], succ=[]
    =================================
    0x73f: v73f(0x0) = CONST 
    0x742: REVERT v73f(0x0), v73f(0x0)

    Begin block 0x743
    prev=[0x737], succ=[0x162d]
    =================================
    0x745: v745(0x13bee) = CONST 
    0x748: v748(0x4) = CONST 
    0x74a: v74a = CALLDATALOAD v748(0x4)
    0x74b: v74b(0x162d) = CONST 
    0x74e: JUMP v74b(0x162d)

    Begin block 0x162d
    prev=[0x743], succ=[0x1640, 0x1644]
    =================================
    0x162e: v162e(0x0) = CONST 
    0x1630: v1630 = SLOAD v162e(0x0)
    0x1631: v1631(0x1) = CONST 
    0x1633: v1633(0xa0) = CONST 
    0x1635: v1635(0x2) = CONST 
    0x1637: v1637(0x10000000000000000000000000000000000000000) = EXP v1635(0x2), v1633(0xa0)
    0x1638: v1638(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1637(0x10000000000000000000000000000000000000000), v1631(0x1)
    0x1639: v1639 = AND v1638(0xffffffffffffffffffffffffffffffffffffffff), v1630
    0x163a: v163a = CALLER 
    0x163b: v163b = EQ v163a, v1639
    0x163c: v163c(0x1644) = CONST 
    0x163f: JUMPI v163c(0x1644), v163b

    Begin block 0x1640
    prev=[0x162d], succ=[]
    =================================
    0x1640: v1640(0x0) = CONST 
    0x1643: REVERT v1640(0x0), v1640(0x0)

    Begin block 0x1644
    prev=[0x162d], succ=[0x13bee]
    =================================
    0x1645: v1645(0x2) = CONST 
    0x1647: SSTORE v1645(0x2), v74a
    0x1648: JUMP v745(0x13bee)

    Begin block 0x13bee
    prev=[0x1644], succ=[]
    =================================
    0x13bef: STOP 

}

function bntToken()() public {
    Begin block 0x74f
    prev=[], succ=[0x757, 0x75b]
    =================================
    0x750: v750 = CALLVALUE 
    0x752: v752 = ISZERO v750
    0x753: v753(0x75b) = CONST 
    0x756: JUMPI v753(0x75b), v752

    Begin block 0x757
    prev=[0x74f], succ=[]
    =================================
    0x757: v757(0x0) = CONST 
    0x75a: REVERT v757(0x0), v757(0x0)

    Begin block 0x75b
    prev=[0x74f], succ=[0x1649]
    =================================
    0x75d: v75d(0x13c0f) = CONST 
    0x760: v760(0x1649) = CONST 
    0x763: JUMP v760(0x1649)

    Begin block 0x1649
    prev=[0x75b], succ=[0x13c0f]
    =================================
    0x164a: v164a(0xe) = CONST 
    0x164c: v164c = SLOAD v164a(0xe)
    0x164d: v164d(0x1) = CONST 
    0x164f: v164f(0xa0) = CONST 
    0x1651: v1651(0x2) = CONST 
    0x1653: v1653(0x10000000000000000000000000000000000000000) = EXP v1651(0x2), v164f(0xa0)
    0x1654: v1654(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1653(0x10000000000000000000000000000000000000000), v164d(0x1)
    0x1655: v1655 = AND v1654(0xffffffffffffffffffffffffffffffffffffffff), v164c
    0x1657: JUMP v75d(0x13c0f)

    Begin block 0x13c0f
    prev=[0x1649], succ=[]
    =================================
    0x13c10: v13c10(0x40) = CONST 
    0x13c13: v13c13 = MLOAD v13c10(0x40)
    0x13c14: v13c14(0x1) = CONST 
    0x13c16: v13c16(0xa0) = CONST 
    0x13c18: v13c18(0x2) = CONST 
    0x13c1a: v13c1a(0x10000000000000000000000000000000000000000) = EXP v13c18(0x2), v13c16(0xa0)
    0x13c1b: v13c1b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13c1a(0x10000000000000000000000000000000000000000), v13c14(0x1)
    0x13c1e: v13c1e = AND v1655, v13c1b(0xffffffffffffffffffffffffffffffffffffffff)
    0x13c20: MSTORE v13c13, v13c1e
    0x13c21: v13c21 = MLOAD v13c10(0x40)
    0x13c25: v13c25 = SUB v13c13, v13c21
    0x13c26: v13c26(0x20) = CONST 
    0x13c28: v13c28 = ADD v13c26(0x20), v13c25
    0x13c2a: RETURN v13c21, v13c28

}

function restoreRegistry()() public {
    Begin block 0x764
    prev=[], succ=[0x76c, 0x770]
    =================================
    0x765: v765 = CALLVALUE 
    0x767: v767 = ISZERO v765
    0x768: v768(0x770) = CONST 
    0x76b: JUMPI v768(0x770), v767

    Begin block 0x76c
    prev=[0x764], succ=[]
    =================================
    0x76c: v76c(0x0) = CONST 
    0x76f: REVERT v76c(0x0), v76c(0x0)

    Begin block 0x770
    prev=[0x764], succ=[0x1658]
    =================================
    0x772: v772(0x13c4a) = CONST 
    0x775: v775(0x1658) = CONST 
    0x778: JUMP v775(0x1658)

    Begin block 0x1658
    prev=[0x770], succ=[0x166b, 0x166f]
    =================================
    0x1659: v1659(0x0) = CONST 
    0x165b: v165b = SLOAD v1659(0x0)
    0x165c: v165c(0x1) = CONST 
    0x165e: v165e(0xa0) = CONST 
    0x1660: v1660(0x2) = CONST 
    0x1662: v1662(0x10000000000000000000000000000000000000000) = EXP v1660(0x2), v165e(0xa0)
    0x1663: v1663(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1662(0x10000000000000000000000000000000000000000), v165c(0x1)
    0x1664: v1664 = AND v1663(0xffffffffffffffffffffffffffffffffffffffff), v165b
    0x1665: v1665 = CALLER 
    0x1666: v1666 = EQ v1665, v1664
    0x1667: v1667(0x166f) = CONST 
    0x166a: JUMPI v1667(0x166f), v1666

    Begin block 0x166b
    prev=[0x1658], succ=[]
    =================================
    0x166b: v166b(0x0) = CONST 
    0x166e: REVERT v166b(0x0), v166b(0x0)

    Begin block 0x166f
    prev=[0x1658], succ=[0x13c4a]
    =================================
    0x1670: v1670(0xc) = CONST 
    0x1672: v1672 = SLOAD v1670(0xc)
    0x1673: v1673(0xb) = CONST 
    0x1676: v1676 = SLOAD v1673(0xb)
    0x1677: v1677(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x168c: v168c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1677(0xffffffffffffffffffffffffffffffffffffffff)
    0x168d: v168d = AND v168c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1676
    0x168e: v168e(0x1) = CONST 
    0x1690: v1690(0xa0) = CONST 
    0x1692: v1692(0x2) = CONST 
    0x1694: v1694(0x10000000000000000000000000000000000000000) = EXP v1692(0x2), v1690(0xa0)
    0x1695: v1695(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1694(0x10000000000000000000000000000000000000000), v168e(0x1)
    0x1698: v1698 = AND v1672, v1695(0xffffffffffffffffffffffffffffffffffffffff)
    0x169c: v169c = OR v1698, v168d
    0x169e: SSTORE v1673(0xb), v169c
    0x169f: v169f(0xe) = CONST 
    0x16a2: v16a2 = SLOAD v169f(0xe)
    0x16a3: v16a3(0xff00000000000000000000000000000000000000000000) = CONST 
    0x16bb: v16bb(0xffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffffff) = NOT v16a3(0xff00000000000000000000000000000000000000000000)
    0x16bc: v16bc = AND v16bb(0xffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffffff), v16a2
    0x16be: SSTORE v169f(0xe), v16bc
    0x16bf: JUMP v772(0x13c4a)

    Begin block 0x13c4a
    prev=[0x166f], succ=[]
    =================================
    0x13c4b: STOP 

}

function setMaxReleaseLimit(uint256)() public {
    Begin block 0x779
    prev=[], succ=[0x781, 0x785]
    =================================
    0x77a: v77a = CALLVALUE 
    0x77c: v77c = ISZERO v77a
    0x77d: v77d(0x785) = CONST 
    0x780: JUMPI v77d(0x785), v77c

    Begin block 0x781
    prev=[0x779], succ=[]
    =================================
    0x781: v781(0x0) = CONST 
    0x784: REVERT v781(0x0), v781(0x0)

    Begin block 0x785
    prev=[0x779], succ=[0x16c0]
    =================================
    0x787: v787(0x13c6b) = CONST 
    0x78a: v78a(0x4) = CONST 
    0x78c: v78c = CALLDATALOAD v78a(0x4)
    0x78d: v78d(0x16c0) = CONST 
    0x790: JUMP v78d(0x16c0)

    Begin block 0x16c0
    prev=[0x785], succ=[0x16d3, 0x16d7]
    =================================
    0x16c1: v16c1(0x0) = CONST 
    0x16c3: v16c3 = SLOAD v16c1(0x0)
    0x16c4: v16c4(0x1) = CONST 
    0x16c6: v16c6(0xa0) = CONST 
    0x16c8: v16c8(0x2) = CONST 
    0x16ca: v16ca(0x10000000000000000000000000000000000000000) = EXP v16c8(0x2), v16c6(0xa0)
    0x16cb: v16cb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16ca(0x10000000000000000000000000000000000000000), v16c4(0x1)
    0x16cc: v16cc = AND v16cb(0xffffffffffffffffffffffffffffffffffffffff), v16c3
    0x16cd: v16cd = CALLER 
    0x16ce: v16ce = EQ v16cd, v16cc
    0x16cf: v16cf(0x16d7) = CONST 
    0x16d2: JUMPI v16cf(0x16d7), v16ce

    Begin block 0x16d3
    prev=[0x16c0], succ=[]
    =================================
    0x16d3: v16d3(0x0) = CONST 
    0x16d6: REVERT v16d3(0x0), v16d3(0x0)

    Begin block 0x16d7
    prev=[0x16c0], succ=[0x13c6b]
    =================================
    0x16d8: v16d8(0x3) = CONST 
    0x16da: SSTORE v16d8(0x3), v78c
    0x16db: JUMP v787(0x13c6b)

    Begin block 0x13c6b
    prev=[0x16d7], succ=[]
    =================================
    0x13c6c: STOP 

}

function BANCOR_X()() public {
    Begin block 0x791
    prev=[], succ=[0x799, 0x79d]
    =================================
    0x792: v792 = CALLVALUE 
    0x794: v794 = ISZERO v792
    0x795: v795(0x79d) = CONST 
    0x798: JUMPI v795(0x79d), v794

    Begin block 0x799
    prev=[0x791], succ=[]
    =================================
    0x799: v799(0x0) = CONST 
    0x79c: REVERT v799(0x0), v799(0x0)

    Begin block 0x79d
    prev=[0x791], succ=[0x16dc]
    =================================
    0x79f: v79f(0x13c8c) = CONST 
    0x7a2: v7a2(0x16dc) = CONST 
    0x7a5: JUMP v7a2(0x16dc)

    Begin block 0x16dc
    prev=[0x79d], succ=[0x13c8c]
    =================================
    0x16dd: v16dd(0x42616e636f725800000000000000000000000000000000000000000000000000) = CONST 
    0x16ff: JUMP v79f(0x13c8c)

    Begin block 0x13c8c
    prev=[0x16dc], succ=[]
    =================================
    0x13c8d: v13c8d(0x40) = CONST 
    0x13c90: v13c90 = MLOAD v13c8d(0x40)
    0x13c93: MSTORE v13c90, v16dd(0x42616e636f725800000000000000000000000000000000000000000000000000)
    0x13c94: v13c94 = MLOAD v13c8d(0x40)
    0x13c98: v13c98 = SUB v13c90, v13c94
    0x13c99: v13c99(0x20) = CONST 
    0x13c9b: v13c9b = ADD v13c99(0x20), v13c98
    0x13c9d: RETURN v13c94, v13c9b

}

function minRequiredReports()() public {
    Begin block 0x7a6
    prev=[], succ=[0x7ae, 0x7b2]
    =================================
    0x7a7: v7a7 = CALLVALUE 
    0x7a9: v7a9 = ISZERO v7a7
    0x7aa: v7aa(0x7b2) = CONST 
    0x7ad: JUMPI v7aa(0x7b2), v7a9

    Begin block 0x7ae
    prev=[0x7a6], succ=[]
    =================================
    0x7ae: v7ae(0x0) = CONST 
    0x7b1: REVERT v7ae(0x0), v7ae(0x0)

    Begin block 0x7b2
    prev=[0x7a6], succ=[0x1700]
    =================================
    0x7b4: v7b4(0x13cbd) = CONST 
    0x7b7: v7b7(0x1700) = CONST 
    0x7ba: JUMP v7b7(0x1700)

    Begin block 0x1700
    prev=[0x7b2], succ=[0x13cbd]
    =================================
    0x1701: v1701(0xa) = CONST 
    0x1703: v1703 = SLOAD v1701(0xa)
    0x1705: JUMP v7b4(0x13cbd)

    Begin block 0x13cbd
    prev=[0x1700], succ=[]
    =================================
    0x13cbe: v13cbe(0x40) = CONST 
    0x13cc1: v13cc1 = MLOAD v13cbe(0x40)
    0x13cc4: MSTORE v13cc1, v1703
    0x13cc5: v13cc5 = MLOAD v13cbe(0x40)
    0x13cc9: v13cc9 = SUB v13cc1, v13cc5
    0x13cca: v13cca(0x20) = CONST 
    0x13ccc: v13ccc = ADD v13cca(0x20), v13cc9
    0x13cce: RETURN v13cc5, v13ccc

}

function BANCOR_X_UPGRADER()() public {
    Begin block 0x7bb
    prev=[], succ=[0x7c3, 0x7c7]
    =================================
    0x7bc: v7bc = CALLVALUE 
    0x7be: v7be = ISZERO v7bc
    0x7bf: v7bf(0x7c7) = CONST 
    0x7c2: JUMPI v7bf(0x7c7), v7be

    Begin block 0x7c3
    prev=[0x7bb], succ=[]
    =================================
    0x7c3: v7c3(0x0) = CONST 
    0x7c6: REVERT v7c3(0x0), v7c3(0x0)

    Begin block 0x7c7
    prev=[0x7bb], succ=[0x1706]
    =================================
    0x7c9: v7c9(0x13cee) = CONST 
    0x7cc: v7cc(0x1706) = CONST 
    0x7cf: JUMP v7cc(0x1706)

    Begin block 0x1706
    prev=[0x7c7], succ=[0x13cee]
    =================================
    0x1707: v1707(0x42616e636f725855706772616465720000000000000000000000000000000000) = CONST 
    0x1729: JUMP v7c9(0x13cee)

    Begin block 0x13cee
    prev=[0x1706], succ=[]
    =================================
    0x13cef: v13cef(0x40) = CONST 
    0x13cf2: v13cf2 = MLOAD v13cef(0x40)
    0x13cf5: MSTORE v13cf2, v1707(0x42616e636f725855706772616465720000000000000000000000000000000000)
    0x13cf6: v13cf6 = MLOAD v13cef(0x40)
    0x13cfa: v13cfa = SUB v13cf2, v13cf6
    0x13cfb: v13cfb(0x20) = CONST 
    0x13cfd: v13cfd = ADD v13cfb(0x20), v13cfa
    0x13cff: RETURN v13cf6, v13cfd

}

function newOwner()() public {
    Begin block 0x7d0
    prev=[], succ=[0x7d8, 0x7dc]
    =================================
    0x7d1: v7d1 = CALLVALUE 
    0x7d3: v7d3 = ISZERO v7d1
    0x7d4: v7d4(0x7dc) = CONST 
    0x7d7: JUMPI v7d4(0x7dc), v7d3

    Begin block 0x7d8
    prev=[0x7d0], succ=[]
    =================================
    0x7d8: v7d8(0x0) = CONST 
    0x7db: REVERT v7d8(0x0), v7d8(0x0)

    Begin block 0x7dc
    prev=[0x7d0], succ=[0x172a]
    =================================
    0x7de: v7de(0x13d1f) = CONST 
    0x7e1: v7e1(0x172a) = CONST 
    0x7e4: JUMP v7e1(0x172a)

    Begin block 0x172a
    prev=[0x7dc], succ=[0x13d1f]
    =================================
    0x172b: v172b(0x1) = CONST 
    0x172d: v172d = SLOAD v172b(0x1)
    0x172e: v172e(0x1) = CONST 
    0x1730: v1730(0xa0) = CONST 
    0x1732: v1732(0x2) = CONST 
    0x1734: v1734(0x10000000000000000000000000000000000000000) = EXP v1732(0x2), v1730(0xa0)
    0x1735: v1735(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1734(0x10000000000000000000000000000000000000000), v172e(0x1)
    0x1736: v1736 = AND v1735(0xffffffffffffffffffffffffffffffffffffffff), v172d
    0x1738: JUMP v7de(0x13d1f)

    Begin block 0x13d1f
    prev=[0x172a], succ=[]
    =================================
    0x13d20: v13d20(0x40) = CONST 
    0x13d23: v13d23 = MLOAD v13d20(0x40)
    0x13d24: v13d24(0x1) = CONST 
    0x13d26: v13d26(0xa0) = CONST 
    0x13d28: v13d28(0x2) = CONST 
    0x13d2a: v13d2a(0x10000000000000000000000000000000000000000) = EXP v13d28(0x2), v13d26(0xa0)
    0x13d2b: v13d2b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13d2a(0x10000000000000000000000000000000000000000), v13d24(0x1)
    0x13d2e: v13d2e = AND v1736, v13d2b(0xffffffffffffffffffffffffffffffffffffffff)
    0x13d30: MSTORE v13d23, v13d2e
    0x13d31: v13d31 = MLOAD v13d20(0x40)
    0x13d35: v13d35 = SUB v13d23, v13d31
    0x13d36: v13d36(0x20) = CONST 
    0x13d38: v13d38 = ADD v13d36(0x20), v13d35
    0x13d3a: RETURN v13d31, v13d38

}

function setMinRequiredReports(uint256)() public {
    Begin block 0x7e5
    prev=[], succ=[0x7ed, 0x7f1]
    =================================
    0x7e6: v7e6 = CALLVALUE 
    0x7e8: v7e8 = ISZERO v7e6
    0x7e9: v7e9(0x7f1) = CONST 
    0x7ec: JUMPI v7e9(0x7f1), v7e8

    Begin block 0x7ed
    prev=[0x7e5], succ=[]
    =================================
    0x7ed: v7ed(0x0) = CONST 
    0x7f0: REVERT v7ed(0x0), v7ed(0x0)

    Begin block 0x7f1
    prev=[0x7e5], succ=[0x1739]
    =================================
    0x7f3: v7f3(0x13d5a) = CONST 
    0x7f6: v7f6(0x4) = CONST 
    0x7f8: v7f8 = CALLDATALOAD v7f6(0x4)
    0x7f9: v7f9(0x1739) = CONST 
    0x7fc: JUMP v7f9(0x1739)

    Begin block 0x1739
    prev=[0x7f1], succ=[0x174c, 0x1750]
    =================================
    0x173a: v173a(0x0) = CONST 
    0x173c: v173c = SLOAD v173a(0x0)
    0x173d: v173d(0x1) = CONST 
    0x173f: v173f(0xa0) = CONST 
    0x1741: v1741(0x2) = CONST 
    0x1743: v1743(0x10000000000000000000000000000000000000000) = EXP v1741(0x2), v173f(0xa0)
    0x1744: v1744(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1743(0x10000000000000000000000000000000000000000), v173d(0x1)
    0x1745: v1745 = AND v1744(0xffffffffffffffffffffffffffffffffffffffff), v173c
    0x1746: v1746 = CALLER 
    0x1747: v1747 = EQ v1746, v1745
    0x1748: v1748(0x1750) = CONST 
    0x174b: JUMPI v1748(0x1750), v1747

    Begin block 0x174c
    prev=[0x1739], succ=[]
    =================================
    0x174c: v174c(0x0) = CONST 
    0x174f: REVERT v174c(0x0), v174c(0x0)

    Begin block 0x1750
    prev=[0x1739], succ=[0x13d5a]
    =================================
    0x1751: v1751(0xa) = CONST 
    0x1753: SSTORE v1751(0xa), v7f8
    0x1754: JUMP v7f3(0x13d5a)

    Begin block 0x13d5a
    prev=[0x1750], succ=[]
    =================================
    0x13d5b: STOP 

}

function setReporter(address,bool)() public {
    Begin block 0x7fd
    prev=[], succ=[0x805, 0x809]
    =================================
    0x7fe: v7fe = CALLVALUE 
    0x800: v800 = ISZERO v7fe
    0x801: v801(0x809) = CONST 
    0x804: JUMPI v801(0x809), v800

    Begin block 0x805
    prev=[0x7fd], succ=[]
    =================================
    0x805: v805(0x0) = CONST 
    0x808: REVERT v805(0x0), v805(0x0)

    Begin block 0x809
    prev=[0x7fd], succ=[0x1755]
    =================================
    0x80b: v80b(0x13d7b) = CONST 
    0x80e: v80e(0x1) = CONST 
    0x810: v810(0xa0) = CONST 
    0x812: v812(0x2) = CONST 
    0x814: v814(0x10000000000000000000000000000000000000000) = EXP v812(0x2), v810(0xa0)
    0x815: v815(0xffffffffffffffffffffffffffffffffffffffff) = SUB v814(0x10000000000000000000000000000000000000000), v80e(0x1)
    0x816: v816(0x4) = CONST 
    0x818: v818 = CALLDATALOAD v816(0x4)
    0x819: v819 = AND v818, v815(0xffffffffffffffffffffffffffffffffffffffff)
    0x81a: v81a(0x24) = CONST 
    0x81c: v81c = CALLDATALOAD v81a(0x24)
    0x81d: v81d = ISZERO v81c
    0x81e: v81e = ISZERO v81d
    0x81f: v81f(0x1755) = CONST 
    0x822: JUMP v81f(0x1755)

    Begin block 0x1755
    prev=[0x809], succ=[0x1768, 0x176c]
    =================================
    0x1756: v1756(0x0) = CONST 
    0x1758: v1758 = SLOAD v1756(0x0)
    0x1759: v1759(0x1) = CONST 
    0x175b: v175b(0xa0) = CONST 
    0x175d: v175d(0x2) = CONST 
    0x175f: v175f(0x10000000000000000000000000000000000000000) = EXP v175d(0x2), v175b(0xa0)
    0x1760: v1760(0xffffffffffffffffffffffffffffffffffffffff) = SUB v175f(0x10000000000000000000000000000000000000000), v1759(0x1)
    0x1761: v1761 = AND v1760(0xffffffffffffffffffffffffffffffffffffffff), v1758
    0x1762: v1762 = CALLER 
    0x1763: v1763 = EQ v1762, v1761
    0x1764: v1764(0x176c) = CONST 
    0x1767: JUMPI v1764(0x176c), v1763

    Begin block 0x1768
    prev=[0x1755], succ=[]
    =================================
    0x1768: v1768(0x0) = CONST 
    0x176b: REVERT v1768(0x0), v1768(0x0)

    Begin block 0x176c
    prev=[0x1755], succ=[0x13d7b]
    =================================
    0x176d: v176d(0x1) = CONST 
    0x176f: v176f(0xa0) = CONST 
    0x1771: v1771(0x2) = CONST 
    0x1773: v1773(0x10000000000000000000000000000000000000000) = EXP v1771(0x2), v176f(0xa0)
    0x1774: v1774(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1773(0x10000000000000000000000000000000000000000), v176d(0x1)
    0x1778: v1778 = AND v1774(0xffffffffffffffffffffffffffffffffffffffff), v819
    0x1779: v1779(0x0) = CONST 
    0x177d: MSTORE v1779(0x0), v1778
    0x177e: v177e(0x12) = CONST 
    0x1780: v1780(0x20) = CONST 
    0x1782: MSTORE v1780(0x20), v177e(0x12)
    0x1783: v1783(0x40) = CONST 
    0x1786: v1786 = SHA3 v1779(0x0), v1783(0x40)
    0x1788: v1788 = SLOAD v1786
    0x1789: v1789(0xff) = CONST 
    0x178b: v178b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1789(0xff)
    0x178c: v178c = AND v178b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1788
    0x178e: v178e = ISZERO v81e
    0x178f: v178f = ISZERO v178e
    0x1793: v1793 = OR v178f, v178c
    0x1795: SSTORE v1786, v1793
    0x1796: JUMP v80b(0x13d7b)

    Begin block 0x13d7b
    prev=[0x176c], succ=[]
    =================================
    0x13d7c: STOP 

}

function transactionIds(uint256)() public {
    Begin block 0x823
    prev=[], succ=[0x82b, 0x82f]
    =================================
    0x824: v824 = CALLVALUE 
    0x826: v826 = ISZERO v824
    0x827: v827(0x82f) = CONST 
    0x82a: JUMPI v827(0x82f), v826

    Begin block 0x82b
    prev=[0x823], succ=[]
    =================================
    0x82b: v82b(0x0) = CONST 
    0x82e: REVERT v82b(0x0), v82b(0x0)

    Begin block 0x82f
    prev=[0x823], succ=[0x1797]
    =================================
    0x831: v831(0x13d9c) = CONST 
    0x834: v834(0x4) = CONST 
    0x836: v836 = CALLDATALOAD v834(0x4)
    0x837: v837(0x1797) = CONST 
    0x83a: JUMP v837(0x1797)

    Begin block 0x1797
    prev=[0x82f], succ=[0x13d9c]
    =================================
    0x1798: v1798(0x10) = CONST 
    0x179a: v179a(0x20) = CONST 
    0x179c: MSTORE v179a(0x20), v1798(0x10)
    0x179d: v179d(0x0) = CONST 
    0x17a1: MSTORE v179d(0x0), v836
    0x17a2: v17a2(0x40) = CONST 
    0x17a5: v17a5 = SHA3 v179d(0x0), v17a2(0x40)
    0x17a6: v17a6 = SLOAD v17a5
    0x17a8: JUMP v831(0x13d9c)

    Begin block 0x13d9c
    prev=[0x1797], succ=[]
    =================================
    0x13d9d: v13d9d(0x40) = CONST 
    0x13da0: v13da0 = MLOAD v13d9d(0x40)
    0x13da3: MSTORE v13da0, v17a6
    0x13da4: v13da4 = MLOAD v13d9d(0x40)
    0x13da8: v13da8 = SUB v13da0, v13da4
    0x13da9: v13da9(0x20) = CONST 
    0x13dab: v13dab = ADD v13da9(0x20), v13da8
    0x13dad: RETURN v13da4, v13dab

}

function enableReporting(bool)() public {
    Begin block 0x83b
    prev=[], succ=[0x843, 0x847]
    =================================
    0x83c: v83c = CALLVALUE 
    0x83e: v83e = ISZERO v83c
    0x83f: v83f(0x847) = CONST 
    0x842: JUMPI v83f(0x847), v83e

    Begin block 0x843
    prev=[0x83b], succ=[]
    =================================
    0x843: v843(0x0) = CONST 
    0x846: REVERT v843(0x0), v843(0x0)

    Begin block 0x847
    prev=[0x83b], succ=[0x17a9]
    =================================
    0x849: v849(0x13dcd) = CONST 
    0x84c: v84c(0x4) = CONST 
    0x84e: v84e = CALLDATALOAD v84c(0x4)
    0x84f: v84f = ISZERO v84e
    0x850: v850 = ISZERO v84f
    0x851: v851(0x17a9) = CONST 
    0x854: JUMP v851(0x17a9)

    Begin block 0x17a9
    prev=[0x847], succ=[0x17bc, 0x17c0]
    =================================
    0x17aa: v17aa(0x0) = CONST 
    0x17ac: v17ac = SLOAD v17aa(0x0)
    0x17ad: v17ad(0x1) = CONST 
    0x17af: v17af(0xa0) = CONST 
    0x17b1: v17b1(0x2) = CONST 
    0x17b3: v17b3(0x10000000000000000000000000000000000000000) = EXP v17b1(0x2), v17af(0xa0)
    0x17b4: v17b4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17b3(0x10000000000000000000000000000000000000000), v17ad(0x1)
    0x17b5: v17b5 = AND v17b4(0xffffffffffffffffffffffffffffffffffffffff), v17ac
    0x17b6: v17b6 = CALLER 
    0x17b7: v17b7 = EQ v17b6, v17b5
    0x17b8: v17b8(0x17c0) = CONST 
    0x17bb: JUMPI v17b8(0x17c0), v17b7

    Begin block 0x17bc
    prev=[0x17a9], succ=[]
    =================================
    0x17bc: v17bc(0x0) = CONST 
    0x17bf: REVERT v17bc(0x0), v17bc(0x0)

    Begin block 0x17c0
    prev=[0x17a9], succ=[0x13dcd]
    =================================
    0x17c1: v17c1(0xe) = CONST 
    0x17c4: v17c4 = SLOAD v17c1(0xe)
    0x17c6: v17c6 = ISZERO v850
    0x17c7: v17c7 = ISZERO v17c6
    0x17c8: v17c8(0xa8) = CONST 
    0x17ca: v17ca(0x2) = CONST 
    0x17cc: v17cc(0x1000000000000000000000000000000000000000000) = EXP v17ca(0x2), v17c8(0xa8)
    0x17cd: v17cd = MUL v17cc(0x1000000000000000000000000000000000000000000), v17c7
    0x17ce: v17ce(0xff000000000000000000000000000000000000000000) = CONST 
    0x17e5: v17e5(0xffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffff) = NOT v17ce(0xff000000000000000000000000000000000000000000)
    0x17e8: v17e8 = AND v17c4, v17e5(0xffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffff)
    0x17ec: v17ec = OR v17e8, v17cd
    0x17ee: SSTORE v17c1(0xe), v17ec
    0x17ef: JUMP v849(0x13dcd)

    Begin block 0x13dcd
    prev=[0x17c0], succ=[]
    =================================
    0x13dce: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x855
    prev=[], succ=[0x85d, 0x861]
    =================================
    0x856: v856 = CALLVALUE 
    0x858: v858 = ISZERO v856
    0x859: v859(0x861) = CONST 
    0x85c: JUMPI v859(0x861), v858

    Begin block 0x85d
    prev=[0x855], succ=[]
    =================================
    0x85d: v85d(0x0) = CONST 
    0x860: REVERT v85d(0x0), v85d(0x0)

    Begin block 0x861
    prev=[0x855], succ=[0x13dee]
    =================================
    0x863: v863(0x13dee) = CONST 
    0x866: v866(0x1) = CONST 
    0x868: v868(0xa0) = CONST 
    0x86a: v86a(0x2) = CONST 
    0x86c: v86c(0x10000000000000000000000000000000000000000) = EXP v86a(0x2), v868(0xa0)
    0x86d: v86d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v86c(0x10000000000000000000000000000000000000000), v866(0x1)
    0x86e: v86e(0x4) = CONST 
    0x870: v870 = CALLDATALOAD v86e(0x4)
    0x871: v871 = AND v870, v86d(0xffffffffffffffffffffffffffffffffffffffff)
    0x872: v872(0x17f0) = CONST 
    0x875: CALLPRIVATE v872(0x17f0), v871, v863(0x13dee)

    Begin block 0x13dee
    prev=[0x861], succ=[]
    =================================
    0x13def: STOP 

}

function prevReleaseLimit()() public {
    Begin block 0x876
    prev=[], succ=[0x87e, 0x882]
    =================================
    0x877: v877 = CALLVALUE 
    0x879: v879 = ISZERO v877
    0x87a: v87a(0x882) = CONST 
    0x87d: JUMPI v87a(0x882), v879

    Begin block 0x87e
    prev=[0x876], succ=[]
    =================================
    0x87e: v87e(0x0) = CONST 
    0x881: REVERT v87e(0x0), v87e(0x0)

    Begin block 0x882
    prev=[0x876], succ=[0x1851]
    =================================
    0x884: v884(0x13e0f) = CONST 
    0x887: v887(0x1851) = CONST 
    0x88a: JUMP v887(0x1851)

    Begin block 0x1851
    prev=[0x882], succ=[0x13e0f]
    =================================
    0x1852: v1852(0x6) = CONST 
    0x1854: v1854 = SLOAD v1852(0x6)
    0x1856: JUMP v884(0x13e0f)

    Begin block 0x13e0f
    prev=[0x1851], succ=[]
    =================================
    0x13e10: v13e10(0x40) = CONST 
    0x13e13: v13e13 = MLOAD v13e10(0x40)
    0x13e16: MSTORE v13e13, v1854
    0x13e17: v13e17 = MLOAD v13e10(0x40)
    0x13e1b: v13e1b = SUB v13e13, v13e17
    0x13e1c: v13e1c(0x20) = CONST 
    0x13e1e: v13e1e = ADD v13e1c(0x20), v13e1b
    0x13e20: RETURN v13e17, v13e1e

}

function disableRegistryUpdate(bool)() public {
    Begin block 0x88b
    prev=[], succ=[0x893, 0x897]
    =================================
    0x88c: v88c = CALLVALUE 
    0x88e: v88e = ISZERO v88c
    0x88f: v88f(0x897) = CONST 
    0x892: JUMPI v88f(0x897), v88e

    Begin block 0x893
    prev=[0x88b], succ=[]
    =================================
    0x893: v893(0x0) = CONST 
    0x896: REVERT v893(0x0), v893(0x0)

    Begin block 0x897
    prev=[0x88b], succ=[0x1857]
    =================================
    0x899: v899(0x13e40) = CONST 
    0x89c: v89c(0x4) = CONST 
    0x89e: v89e = CALLDATALOAD v89c(0x4)
    0x89f: v89f = ISZERO v89e
    0x8a0: v8a0 = ISZERO v89f
    0x8a1: v8a1(0x1857) = CONST 
    0x8a4: JUMP v8a1(0x1857)

    Begin block 0x1857
    prev=[0x897], succ=[0x186a, 0x186e]
    =================================
    0x1858: v1858(0x0) = CONST 
    0x185a: v185a = SLOAD v1858(0x0)
    0x185b: v185b(0x1) = CONST 
    0x185d: v185d(0xa0) = CONST 
    0x185f: v185f(0x2) = CONST 
    0x1861: v1861(0x10000000000000000000000000000000000000000) = EXP v185f(0x2), v185d(0xa0)
    0x1862: v1862(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1861(0x10000000000000000000000000000000000000000), v185b(0x1)
    0x1863: v1863 = AND v1862(0xffffffffffffffffffffffffffffffffffffffff), v185a
    0x1864: v1864 = CALLER 
    0x1865: v1865 = EQ v1864, v1863
    0x1866: v1866(0x186e) = CONST 
    0x1869: JUMPI v1866(0x186e), v1865

    Begin block 0x186a
    prev=[0x1857], succ=[]
    =================================
    0x186a: v186a(0x0) = CONST 
    0x186d: REVERT v186a(0x0), v186a(0x0)

    Begin block 0x186e
    prev=[0x1857], succ=[0x13e40]
    =================================
    0x186f: v186f(0xe) = CONST 
    0x1872: v1872 = SLOAD v186f(0xe)
    0x1873: v1873(0xff00000000000000000000000000000000000000000000) = CONST 
    0x188b: v188b(0xffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffffff) = NOT v1873(0xff00000000000000000000000000000000000000000000)
    0x188c: v188c = AND v188b(0xffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffffff), v1872
    0x188e: v188e = ISZERO v8a0
    0x188f: v188f(0x100000000000000000000000000000000000000000000) = CONST 
    0x18a7: v18a7 = MUL v188f(0x100000000000000000000000000000000000000000000), v188e
    0x18ab: v18ab = OR v18a7, v188c
    0x18ad: SSTORE v186f(0xe), v18ab
    0x18ae: JUMP v899(0x13e40)

    Begin block 0x13e40
    prev=[0x186e], succ=[]
    =================================
    0x13e41: STOP 

}

function xTransfersEnabled()() public {
    Begin block 0x8a5
    prev=[], succ=[0x8ad, 0x8b1]
    =================================
    0x8a6: v8a6 = CALLVALUE 
    0x8a8: v8a8 = ISZERO v8a6
    0x8a9: v8a9(0x8b1) = CONST 
    0x8ac: JUMPI v8a9(0x8b1), v8a8

    Begin block 0x8ad
    prev=[0x8a5], succ=[]
    =================================
    0x8ad: v8ad(0x0) = CONST 
    0x8b0: REVERT v8ad(0x0), v8ad(0x0)

    Begin block 0x8b1
    prev=[0x8a5], succ=[0x18af]
    =================================
    0x8b3: v8b3(0x13e61) = CONST 
    0x8b6: v8b6(0x18af) = CONST 
    0x8b9: JUMP v8b6(0x18af)

    Begin block 0x18af
    prev=[0x8b1], succ=[0x13e61]
    =================================
    0x18b0: v18b0(0xe) = CONST 
    0x18b2: v18b2 = SLOAD v18b0(0xe)
    0x18b3: v18b3(0xa0) = CONST 
    0x18b5: v18b5(0x2) = CONST 
    0x18b7: v18b7(0x10000000000000000000000000000000000000000) = EXP v18b5(0x2), v18b3(0xa0)
    0x18b9: v18b9 = DIV v18b2, v18b7(0x10000000000000000000000000000000000000000)
    0x18ba: v18ba(0xff) = CONST 
    0x18bc: v18bc = AND v18ba(0xff), v18b9
    0x18be: JUMP v8b3(0x13e61)

    Begin block 0x13e61
    prev=[0x18af], succ=[]
    =================================
    0x13e62: v13e62(0x40) = CONST 
    0x13e65: v13e65 = MLOAD v13e62(0x40)
    0x13e67: v13e67 = ISZERO v18bc
    0x13e68: v13e68 = ISZERO v13e67
    0x13e6a: MSTORE v13e65, v13e68
    0x13e6b: v13e6b = MLOAD v13e62(0x40)
    0x13e6f: v13e6f = SUB v13e65, v13e6b
    0x13e70: v13e70(0x20) = CONST 
    0x13e72: v13e72 = ADD v13e70(0x20), v13e6f
    0x13e74: RETURN v13e6b, v13e72

}

function 0x8c9(v8c9arg0, v8c9arg1) private {
    Begin block 0x8c9
    prev=[], succ=[0x8dd, 0x8e1]
    =================================
    0x8ca: v8ca(0x0) = CONST 
    0x8cd: v8cd = SLOAD v8ca(0x0)
    0x8ce: v8ce(0x1) = CONST 
    0x8d0: v8d0(0xa0) = CONST 
    0x8d2: v8d2(0x2) = CONST 
    0x8d4: v8d4(0x10000000000000000000000000000000000000000) = EXP v8d2(0x2), v8d0(0xa0)
    0x8d5: v8d5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8d4(0x10000000000000000000000000000000000000000), v8ce(0x1)
    0x8d6: v8d6 = AND v8d5(0xffffffffffffffffffffffffffffffffffffffff), v8cd
    0x8d7: v8d7 = CALLER 
    0x8d8: v8d8 = EQ v8d7, v8d6
    0x8d9: v8d9(0x8e1) = CONST 
    0x8dc: JUMPI v8d9(0x8e1), v8d8

    Begin block 0x8dd
    prev=[0x8c9], succ=[]
    =================================
    0x8dd: v8dd(0x0) = CONST 
    0x8e0: REVERT v8dd(0x0), v8dd(0x0)

    Begin block 0x8e1
    prev=[0x8c9], succ=[0x963, 0x967]
    =================================
    0x8e2: v8e2(0xb) = CONST 
    0x8e4: v8e4 = SLOAD v8e2(0xb)
    0x8e5: v8e5(0x40) = CONST 
    0x8e8: v8e8 = MLOAD v8e5(0x40)
    0x8e9: v8e9(0xbb34534c00000000000000000000000000000000000000000000000000000000) = CONST 
    0x90b: MSTORE v8e8, v8e9(0xbb34534c00000000000000000000000000000000000000000000000000000000)
    0x90c: v90c(0x42616e636f725855706772616465720000000000000000000000000000000000) = CONST 
    0x92d: v92d(0x4) = CONST 
    0x930: v930 = ADD v8e8, v92d(0x4)
    0x931: MSTORE v930, v90c(0x42616e636f725855706772616465720000000000000000000000000000000000)
    0x933: v933 = MLOAD v8e5(0x40)
    0x934: v934(0x1) = CONST 
    0x936: v936(0xa0) = CONST 
    0x938: v938(0x2) = CONST 
    0x93a: v93a(0x10000000000000000000000000000000000000000) = EXP v938(0x2), v936(0xa0)
    0x93b: v93b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v93a(0x10000000000000000000000000000000000000000), v934(0x1)
    0x93e: v93e = AND v8e4, v93b(0xffffffffffffffffffffffffffffffffffffffff)
    0x940: v940(0xbb34534c) = CONST 
    0x946: v946(0x24) = CONST 
    0x94a: v94a = ADD v8e8, v946(0x24)
    0x94c: v94c(0x20) = CONST 
    0x954: v954 = SUB v8e8, v933
    0x955: v955 = ADD v954, v946(0x24)
    0x957: v957(0x0) = CONST 
    0x95b: v95b = EXTCODESIZE v93e
    0x95c: v95c = ISZERO v95b
    0x95e: v95e = ISZERO v95c
    0x95f: v95f(0x967) = CONST 
    0x962: JUMPI v95f(0x967), v95e

    Begin block 0x963
    prev=[0x8e1], succ=[]
    =================================
    0x963: v963(0x0) = CONST 
    0x966: REVERT v963(0x0), v963(0x0)

    Begin block 0x967
    prev=[0x8e1], succ=[0x972, 0x97b]
    =================================
    0x969: v969 = GAS 
    0x96a: v96a = CALL v969, v93e, v957(0x0), v933, v955, v933, v94c(0x20)
    0x96b: v96b = ISZERO v96a
    0x96d: v96d = ISZERO v96b
    0x96e: v96e(0x97b) = CONST 
    0x971: JUMPI v96e(0x97b), v96d

    Begin block 0x972
    prev=[0x967], succ=[]
    =================================
    0x972: v972 = RETURNDATASIZE 
    0x973: v973(0x0) = CONST 
    0x976: RETURNDATACOPY v973(0x0), v973(0x0), v972
    0x977: v977 = RETURNDATASIZE 
    0x978: v978(0x0) = CONST 
    0x97a: REVERT v978(0x0), v977

    Begin block 0x97b
    prev=[0x967], succ=[0x98d, 0x991]
    =================================
    0x980: v980(0x40) = CONST 
    0x982: v982 = MLOAD v980(0x40)
    0x983: v983 = RETURNDATASIZE 
    0x984: v984(0x20) = CONST 
    0x987: v987 = LT v983, v984(0x20)
    0x988: v988 = ISZERO v987
    0x989: v989(0x991) = CONST 
    0x98c: JUMPI v989(0x991), v988

    Begin block 0x98d
    prev=[0x97b], succ=[]
    =================================
    0x98d: v98d(0x0) = CONST 
    0x990: REVERT v98d(0x0), v98d(0x0)

    Begin block 0x991
    prev=[0x97b], succ=[0x99e]
    =================================
    0x993: v993 = MLOAD v982
    0x996: v996(0x99e) = CONST 
    0x99a: v99a(0x17f0) = CONST 
    0x99d: CALLPRIVATE v99a(0x17f0), v993, v996(0x99e)

    Begin block 0x99e
    prev=[0x991], succ=[0xa12]
    =================================
    0x99f: v99f(0x1) = CONST 
    0x9a1: v9a1 = SLOAD v99f(0x1)
    0x9a2: v9a2(0x40) = CONST 
    0x9a5: v9a5 = MLOAD v9a2(0x40)
    0x9a6: v9a6(0x546872cc00000000000000000000000000000000000000000000000000000000) = CONST 
    0x9c8: MSTORE v9a5, v9a6(0x546872cc00000000000000000000000000000000000000000000000000000000)
    0x9c9: v9c9(0xa0) = CONST 
    0x9cb: v9cb(0x2) = CONST 
    0x9cd: v9cd(0x10000000000000000000000000000000000000000) = EXP v9cb(0x2), v9c9(0xa0)
    0x9d0: v9d0 = DIV v9a1, v9cd(0x10000000000000000000000000000000000000000)
    0x9d1: v9d1(0xffff) = CONST 
    0x9d4: v9d4 = AND v9d1(0xffff), v9d0
    0x9d5: v9d5(0x4) = CONST 
    0x9d8: v9d8 = ADD v9a5, v9d5(0x4)
    0x9db: MSTORE v9d8, v9d4
    0x9dc: v9dc(0x24) = CONST 
    0x9df: v9df = ADD v9a5, v9dc(0x24)
    0x9e2: MSTORE v9df, v9a2(0x40)
    0x9e4: v9e4 = MLOAD v8c9arg0
    0x9e5: v9e5(0x44) = CONST 
    0x9e8: v9e8 = ADD v9a5, v9e5(0x44)
    0x9e9: MSTORE v9e8, v9e4
    0x9eb: v9eb = MLOAD v8c9arg0
    0x9ec: v9ec(0x1) = CONST 
    0x9ee: v9ee(0xa0) = CONST 
    0x9f0: v9f0(0x2) = CONST 
    0x9f2: v9f2(0x10000000000000000000000000000000000000000) = EXP v9f0(0x2), v9ee(0xa0)
    0x9f3: v9f3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9f2(0x10000000000000000000000000000000000000000), v9ec(0x1)
    0x9f5: v9f5 = AND v993, v9f3(0xffffffffffffffffffffffffffffffffffffffff)
    0x9f7: v9f7(0x546872cc) = CONST 
    0xa02: va02(0x64) = CONST 
    0xa04: va04 = ADD va02(0x64), v9a5
    0xa06: va06(0x20) = CONST 
    0xa0a: va0a = ADD v8c9arg0, va06(0x20)
    0xa0c: va0c = MUL v9eb, va06(0x20)
    0xa10: va10(0x0) = CONST 
    0x3664: v3664(0xa12) = CONST 
    0x3684: JUMP v3664(0xa12)

    Begin block 0xa12
    prev=[0x99e, 0xa1b], succ=[0xa1b, 0xa2a]
    =================================
    0xa12_0x0: va12_0 = PHI va10(0x0), va25
    0xa15: va15 = LT va12_0, va0c
    0xa16: va16 = ISZERO va15
    0xa17: va17(0xa2a) = CONST 
    0xa1a: JUMPI va17(0xa2a), va16

    Begin block 0xa1b
    prev=[0xa12], succ=[0xa12]
    =================================
    0xa1b_0x0: va1b_0 = PHI va10(0x0), va25
    0xa1d: va1d = ADD va1b_0, va0a
    0xa1e: va1e = MLOAD va1d
    0xa21: va21 = ADD va1b_0, va04
    0xa22: MSTORE va21, va1e
    0xa23: va23(0x20) = CONST 
    0xa25: va25 = ADD va23(0x20), va1b_0
    0xa26: va26(0xa12) = CONST 
    0xa29: JUMP va26(0xa12)

    Begin block 0xa2a
    prev=[0xa12], succ=[0xa4c, 0xa50]
    =================================
    0xa31: va31 = ADD va0c, va04
    0xa37: va37(0x0) = CONST 
    0xa39: va39(0x40) = CONST 
    0xa3b: va3b = MLOAD va39(0x40)
    0xa3e: va3e = SUB va31, va3b
    0xa40: va40(0x0) = CONST 
    0xa44: va44 = EXTCODESIZE v9f5
    0xa45: va45 = ISZERO va44
    0xa47: va47 = ISZERO va45
    0xa48: va48(0xa50) = CONST 
    0xa4b: JUMPI va48(0xa50), va47

    Begin block 0xa4c
    prev=[0xa2a], succ=[]
    =================================
    0xa4c: va4c(0x0) = CONST 
    0xa4f: REVERT va4c(0x0), va4c(0x0)

    Begin block 0xa50
    prev=[0xa2a], succ=[0xa5b, 0xa64]
    =================================
    0xa52: va52 = GAS 
    0xa53: va53 = CALL va52, v9f5, va40(0x0), va3b, va3e, va3b, va37(0x0)
    0xa54: va54 = ISZERO va53
    0xa56: va56 = ISZERO va54
    0xa57: va57(0xa64) = CONST 
    0xa5a: JUMPI va57(0xa64), va56

    Begin block 0xa5b
    prev=[0xa50], succ=[]
    =================================
    0xa5b: va5b = RETURNDATASIZE 
    0xa5c: va5c(0x0) = CONST 
    0xa5f: RETURNDATACOPY va5c(0x0), va5c(0x0), va5b
    0xa60: va60 = RETURNDATASIZE 
    0xa61: va61(0x0) = CONST 
    0xa63: REVERT va61(0x0), va60

    Begin block 0xa64
    prev=[0xa50], succ=[0xa70]
    =================================
    0xa69: va69(0xa70) = CONST 
    0xa6c: va6c(0x1400) = CONST 
    0xa6f: CALLPRIVATE va6c(0x1400), va69(0xa70)

    Begin block 0xa70
    prev=[0xa64], succ=[]
    =================================
    0xa73: RETURNPRIVATE v8c9arg1

}

function 0xa9e(va9earg0) private {
    Begin block 0xa9e
    prev=[], succ=[0x13e94]
    =================================
    0xa9f: va9f(0x0) = CONST 
    0xaa2: vaa2(0xada) = CONST 
    0xaa5: vaa5(0xacb) = CONST 
    0xaa8: vaa8(0x7) = CONST 
    0xaaa: vaaa = SLOAD vaa8(0x7)
    0xaab: vaab(0x13e94) = CONST 
    0xaae: vaae(0x8) = CONST 
    0xab0: vab0 = SLOAD vaae(0x8)
    0xab1: vab1 = NUMBER 
    0xab2: vab2(0x18bf) = CONST 
    0xab8: vab8(0xffffffff) = CONST 
    0xabd: vabd(0x18bf) = AND vab8(0xffffffff), vab2(0x18bf)
    0xabe: vabe_0 = CALLPRIVATE vabd(0x18bf), vab0, vab1, vaab(0x13e94)

    Begin block 0x13e94
    prev=[0xa9e], succ=[0xacb]
    =================================
    0x13e96: v13e96(0xffffffff) = CONST 
    0x13e9b: v13e9b(0x18d4) = CONST 
    0x13e9e: v13e9e(0x18d4) = AND v13e9b(0x18d4), v13e96(0xffffffff)
    0x13e9f: v13e9f_0 = CALLPRIVATE v13e9e(0x18d4), vaaa, vabe_0, vaa5(0xacb)

    Begin block 0xacb
    prev=[0x13e94], succ=[0xada]
    =================================
    0xacc: vacc(0x5) = CONST 
    0xace: vace = SLOAD vacc(0x5)
    0xad0: vad0(0xffffffff) = CONST 
    0xad5: vad5(0x1909) = CONST 
    0xad8: vad8(0x1909) = AND vad5(0x1909), vad0(0xffffffff)
    0xad9: vad9_0 = CALLPRIVATE vad8(0x1909), v13e9f_0, vace, vaa2(0xada)

    Begin block 0xada
    prev=[0xacb], succ=[0xae7, 0x13ebf]
    =================================
    0xadd: vadd(0x2) = CONST 
    0xadf: vadf = SLOAD vadd(0x2)
    0xae1: vae1 = GT vad9_0, vadf
    0xae2: vae2 = ISZERO vae1
    0xae3: vae3(0x13ebf) = CONST 
    0xae6: JUMPI vae3(0x13ebf), vae2

    Begin block 0xae7
    prev=[0xada], succ=[0x17473]
    =================================
    0xae7: vae7(0x2) = CONST 
    0xae9: vae9 = SLOAD vae7(0x2)
    0xaec: vaec(0x17473) = CONST 
    0xaef: JUMP vaec(0x17473)

    Begin block 0x17473
    prev=[0xae7], succ=[]
    =================================
    0x17476: RETURNPRIVATE va9earg0, vae9

    Begin block 0x13ebf
    prev=[0xada], succ=[0x1abc8]
    =================================
    0x17433: v17433(0x1abc8) = CONST 
    0x17453: JUMP v17433(0x1abc8)

    Begin block 0x1abc8
    prev=[0x13ebf], succ=[]
    =================================
    0x1abcb: RETURNPRIVATE va9earg0, vad9_0

}

function 0xb22(vb22arg0) private {
    Begin block 0xb22
    prev=[], succ=[0x17496]
    =================================
    0xb23: vb23(0x0) = CONST 
    0xb26: vb26(0xb52) = CONST 
    0xb29: vb29(0xb43) = CONST 
    0xb2c: vb2c(0x7) = CONST 
    0xb2e: vb2e = SLOAD vb2c(0x7)
    0xb2f: vb2f(0x17496) = CONST 
    0xb32: vb32(0x9) = CONST 
    0xb34: vb34 = SLOAD vb32(0x9)
    0xb35: vb35 = NUMBER 
    0xb36: vb36(0x18bf) = CONST 
    0xb3c: vb3c(0xffffffff) = CONST 
    0xb41: vb41(0x18bf) = AND vb3c(0xffffffff), vb36(0x18bf)
    0xb42: vb42_0 = CALLPRIVATE vb41(0x18bf), vb34, vb35, vb2f(0x17496)

    Begin block 0x17496
    prev=[0xb22], succ=[0xb43]
    =================================
    0x17498: v17498(0xffffffff) = CONST 
    0x1749d: v1749d(0x18d4) = CONST 
    0x174a0: v174a0(0x18d4) = AND v1749d(0x18d4), v17498(0xffffffff)
    0x174a1: v174a1_0 = CALLPRIVATE v174a0(0x18d4), vb2e, vb42_0, vb29(0xb43)

    Begin block 0xb43
    prev=[0x17496], succ=[0xb52]
    =================================
    0xb44: vb44(0x6) = CONST 
    0xb46: vb46 = SLOAD vb44(0x6)
    0xb48: vb48(0xffffffff) = CONST 
    0xb4d: vb4d(0x1909) = CONST 
    0xb50: vb50(0x1909) = AND vb4d(0x1909), vb48(0xffffffff)
    0xb51: vb51_0 = CALLPRIVATE vb50(0x1909), v174a1_0, vb46, vb26(0xb52)

    Begin block 0xb52
    prev=[0xb43], succ=[0xb5f, 0x174c1]
    =================================
    0xb55: vb55(0x3) = CONST 
    0xb57: vb57 = SLOAD vb55(0x3)
    0xb59: vb59 = GT vb51_0, vb57
    0xb5a: vb5a = ISZERO vb59
    0xb5b: vb5b(0x174c1) = CONST 
    0xb5e: JUMPI vb5b(0x174c1), vb5a

    Begin block 0xb5f
    prev=[0xb52], succ=[0x1aa75]
    =================================
    0xb5f: vb5f(0x3) = CONST 
    0xb61: vb61 = SLOAD vb5f(0x3)
    0xb64: vb64(0x1aa75) = CONST 
    0xb67: JUMP vb64(0x1aa75)

    Begin block 0x1aa75
    prev=[0xb5f], succ=[]
    =================================
    0x1aa78: RETURNPRIVATE vb22arg0, vb61

    Begin block 0x174c1
    prev=[0xb52], succ=[0x1abeb]
    =================================
    0x1aa35: v1aa35(0x1abeb) = CONST 
    0x1aa55: JUMP v1aa35(0x1abeb)

    Begin block 0x1abeb
    prev=[0x174c1], succ=[]
    =================================
    0x1abee: RETURNPRIVATE vb22arg0, vb51_0

}

function 0xfc1(vfc1arg0, vfc1arg1, vfc1arg2, vfc1arg3) private {
    Begin block 0xfc1
    prev=[], succ=[0xfd4, 0xfd8]
    =================================
    0xfc2: vfc2(0x0) = CONST 
    0xfc4: vfc4 = SLOAD vfc2(0x0)
    0xfc5: vfc5(0x1) = CONST 
    0xfc7: vfc7(0xa0) = CONST 
    0xfc9: vfc9(0x2) = CONST 
    0xfcb: vfcb(0x10000000000000000000000000000000000000000) = EXP vfc9(0x2), vfc7(0xa0)
    0xfcc: vfcc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfcb(0x10000000000000000000000000000000000000000), vfc5(0x1)
    0xfcd: vfcd = AND vfcc(0xffffffffffffffffffffffffffffffffffffffff), vfc4
    0xfce: vfce = CALLER 
    0xfcf: vfcf = EQ vfce, vfcd
    0xfd0: vfd0(0xfd8) = CONST 
    0xfd3: JUMPI vfd0(0xfd8), vfcf

    Begin block 0xfd4
    prev=[0xfc1], succ=[]
    =================================
    0xfd4: vfd4(0x0) = CONST 
    0xfd7: REVERT vfd4(0x0), vfd4(0x0)

    Begin block 0xfd8
    prev=[0xfc1], succ=[0xfea, 0xfee]
    =================================
    0xfda: vfda(0x1) = CONST 
    0xfdc: vfdc(0xa0) = CONST 
    0xfde: vfde(0x2) = CONST 
    0xfe0: vfe0(0x10000000000000000000000000000000000000000) = EXP vfde(0x2), vfdc(0xa0)
    0xfe1: vfe1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfe0(0x10000000000000000000000000000000000000000), vfda(0x1)
    0xfe3: vfe3 = AND vfc1arg2, vfe1(0xffffffffffffffffffffffffffffffffffffffff)
    0xfe4: vfe4 = ISZERO vfe3
    0xfe5: vfe5 = ISZERO vfe4
    0xfe6: vfe6(0xfee) = CONST 
    0xfe9: JUMPI vfe6(0xfee), vfe5

    Begin block 0xfea
    prev=[0xfd8], succ=[]
    =================================
    0xfea: vfea(0x0) = CONST 
    0xfed: REVERT vfea(0x0), vfea(0x0)

    Begin block 0xfee
    prev=[0xfd8], succ=[0x1000, 0x1004]
    =================================
    0xff0: vff0(0x1) = CONST 
    0xff2: vff2(0xa0) = CONST 
    0xff4: vff4(0x2) = CONST 
    0xff6: vff6(0x10000000000000000000000000000000000000000) = EXP vff4(0x2), vff2(0xa0)
    0xff7: vff7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vff6(0x10000000000000000000000000000000000000000), vff0(0x1)
    0xff9: vff9 = AND vfc1arg1, vff7(0xffffffffffffffffffffffffffffffffffffffff)
    0xffa: vffa = ISZERO vff9
    0xffb: vffb = ISZERO vffa
    0xffc: vffc(0x1004) = CONST 
    0xfff: JUMPI vffc(0x1004), vffb

    Begin block 0x1000
    prev=[0xfee], succ=[]
    =================================
    0x1000: v1000(0x0) = CONST 
    0x1003: REVERT v1000(0x0), v1000(0x0)

    Begin block 0x1004
    prev=[0xfee], succ=[0x1017, 0x101b]
    =================================
    0x1006: v1006(0x1) = CONST 
    0x1008: v1008(0xa0) = CONST 
    0x100a: v100a(0x2) = CONST 
    0x100c: v100c(0x10000000000000000000000000000000000000000) = EXP v100a(0x2), v1008(0xa0)
    0x100d: v100d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v100c(0x10000000000000000000000000000000000000000), v1006(0x1)
    0x100f: v100f = AND vfc1arg1, v100d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1010: v1010 = ADDRESS 
    0x1011: v1011 = EQ v1010, v100f
    0x1012: v1012 = ISZERO v1011
    0x1013: v1013(0x101b) = CONST 
    0x1016: JUMPI v1013(0x101b), v1012

    Begin block 0x1017
    prev=[0x1004], succ=[]
    =================================
    0x1017: v1017(0x0) = CONST 
    0x101a: REVERT v1017(0x0), v1017(0x0)

    Begin block 0x101b
    prev=[0x1004], succ=[0x1093, 0x1097]
    =================================
    0x101d: v101d(0x1) = CONST 
    0x101f: v101f(0xa0) = CONST 
    0x1021: v1021(0x2) = CONST 
    0x1023: v1023(0x10000000000000000000000000000000000000000) = EXP v1021(0x2), v101f(0xa0)
    0x1024: v1024(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1023(0x10000000000000000000000000000000000000000), v101d(0x1)
    0x1025: v1025 = AND v1024(0xffffffffffffffffffffffffffffffffffffffff), vfc1arg2
    0x1026: v1026(0xa9059cbb) = CONST 
    0x102d: v102d(0x40) = CONST 
    0x102f: v102f = MLOAD v102d(0x40)
    0x1031: v1031(0xffffffff) = CONST 
    0x1036: v1036(0xa9059cbb) = AND v1031(0xffffffff), v1026(0xa9059cbb)
    0x1037: v1037(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1055: v1055(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v1037(0x100000000000000000000000000000000000000000000000000000000), v1036(0xa9059cbb)
    0x1057: MSTORE v102f, v1055(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x1058: v1058(0x4) = CONST 
    0x105a: v105a = ADD v1058(0x4), v102f
    0x105d: v105d(0x1) = CONST 
    0x105f: v105f(0xa0) = CONST 
    0x1061: v1061(0x2) = CONST 
    0x1063: v1063(0x10000000000000000000000000000000000000000) = EXP v1061(0x2), v105f(0xa0)
    0x1064: v1064(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1063(0x10000000000000000000000000000000000000000), v105d(0x1)
    0x1065: v1065 = AND v1064(0xffffffffffffffffffffffffffffffffffffffff), vfc1arg1
    0x1066: v1066(0x1) = CONST 
    0x1068: v1068(0xa0) = CONST 
    0x106a: v106a(0x2) = CONST 
    0x106c: v106c(0x10000000000000000000000000000000000000000) = EXP v106a(0x2), v1068(0xa0)
    0x106d: v106d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v106c(0x10000000000000000000000000000000000000000), v1066(0x1)
    0x106e: v106e = AND v106d(0xffffffffffffffffffffffffffffffffffffffff), v1065
    0x1070: MSTORE v105a, v106e
    0x1071: v1071(0x20) = CONST 
    0x1073: v1073 = ADD v1071(0x20), v105a
    0x1076: MSTORE v1073, vfc1arg0
    0x1077: v1077(0x20) = CONST 
    0x1079: v1079 = ADD v1077(0x20), v1073
    0x107e: v107e(0x20) = CONST 
    0x1080: v1080(0x40) = CONST 
    0x1082: v1082 = MLOAD v1080(0x40)
    0x1085: v1085 = SUB v1079, v1082
    0x1087: v1087(0x0) = CONST 
    0x108b: v108b = EXTCODESIZE v1025
    0x108c: v108c = ISZERO v108b
    0x108e: v108e = ISZERO v108c
    0x108f: v108f(0x1097) = CONST 
    0x1092: JUMPI v108f(0x1097), v108e

    Begin block 0x1093
    prev=[0x101b], succ=[]
    =================================
    0x1093: v1093(0x0) = CONST 
    0x1096: REVERT v1093(0x0), v1093(0x0)

    Begin block 0x1097
    prev=[0x101b], succ=[0x10a2, 0x10ab]
    =================================
    0x1099: v1099 = GAS 
    0x109a: v109a = CALL v1099, v1025, v1087(0x0), v1082, v1085, v1082, v107e(0x20)
    0x109b: v109b = ISZERO v109a
    0x109d: v109d = ISZERO v109b
    0x109e: v109e(0x10ab) = CONST 
    0x10a1: JUMPI v109e(0x10ab), v109d

    Begin block 0x10a2
    prev=[0x1097], succ=[]
    =================================
    0x10a2: v10a2 = RETURNDATASIZE 
    0x10a3: v10a3(0x0) = CONST 
    0x10a6: RETURNDATACOPY v10a3(0x0), v10a3(0x0), v10a2
    0x10a7: v10a7 = RETURNDATASIZE 
    0x10a8: v10a8(0x0) = CONST 
    0x10aa: REVERT v10a8(0x0), v10a7

    Begin block 0x10ab
    prev=[0x1097], succ=[0x10bd, 0x10c1]
    =================================
    0x10b0: v10b0(0x40) = CONST 
    0x10b2: v10b2 = MLOAD v10b0(0x40)
    0x10b3: v10b3 = RETURNDATASIZE 
    0x10b4: v10b4(0x20) = CONST 
    0x10b7: v10b7 = LT v10b3, v10b4(0x20)
    0x10b8: v10b8 = ISZERO v10b7
    0x10b9: v10b9(0x10c1) = CONST 
    0x10bc: JUMPI v10b9(0x10c1), v10b8

    Begin block 0x10bd
    prev=[0x10ab], succ=[]
    =================================
    0x10bd: v10bd(0x0) = CONST 
    0x10c0: REVERT v10bd(0x0), v10bd(0x0)

    Begin block 0x10c1
    prev=[0x10ab], succ=[0x10ca, 0x1aa98]
    =================================
    0x10c3: v10c3 = MLOAD v10b2
    0x10c4: v10c4 = ISZERO v10c3
    0x10c5: v10c5 = ISZERO v10c4
    0x10c6: v10c6(0x1aa98) = CONST 
    0x10c9: JUMPI v10c6(0x1aa98), v10c5

    Begin block 0x10ca
    prev=[0x10c1], succ=[]
    =================================
    0x10ca: THROW 

    Begin block 0x1aa98
    prev=[0x10c1], succ=[]
    =================================
    0x1aa9f: RETURNPRIVATE vfc1arg3

}

