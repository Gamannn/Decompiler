# Palkeoramix decompiler. 

const GetBalance = eth.balance(this.address)

def storage:
  newownerinsteadofoldowner is address at storage 0
  oldownertoreplace is address at storage 1
  sendtoAddress is address at storage 2
  stor3 is uint32 at storage 3
  dAddress is address at storage 3
  stor3 is uint256 at storage 3
  contractaddress is address at storage 4
  tokensaddress is address at storage 5
  votestoreplace is uint256 at storage 6
  votestosend is uint256 at storage 7
  initiatereplacevote is uint256 at storage 8
  initiatesendtoevote is uint256 at storage 9
  amounttosend is uint256 at storage 10
  areownerscreated is uint256 at storage 11
  totalowners is uint256 at storage 12
  isethsent is uint256 at storage 13
  istokensent is uint256 at storage 14
  sendwithhex is uint256 at storage 15
  theFunction is uint256 at storage 16
  depositype is uint256 at storage 17
  stor18 is uint32 at storage 18
  stor18 is uint256 at storage 18 offset 32
  a is uint256 at storage 18
  b is uint256 at storage 19
  c is uint256 at storage 20
  e is uint256 at storage 21
  f is uint256 at storage 22
  g is uint256 at storage 23
  ownerbyvotetoreplace is mapping of uint256 at storage 24
  ownerbyvotetosend is mapping of uint256 at storage 25
  ownerbyaddress is mapping of address at storage 26
  ownerbyid is mapping of address at storage 27

def ownerbyvotetoreplace(address _param1): # not payable
  return ownerbyvotetoreplace[_param1]

def totalowners(): # not payable
  return totalowners

def ownerbyvotetosend(address _param1): # not payable
  return ownerbyvotetosend[_param1]

def a(): # not payable
  return a

def ownerbyaddress(address _param1): # not payable
  return ownerbyaddress[_param1]

def f(): # not payable
  return f

def votestoreplace(): # not payable
  return votestoreplace

def depositype(): # not payable
  return depositype

def b(): # not payable
  return b

def areownerscreated(): # not payable
  return areownerscreated

def initiatereplacevote(): # not payable
  return initiatereplacevote

def oldownertoreplace(): # not payable
  return oldownertoreplace

def amounttosend(): # not payable
  return amounttosend

def votestosend(): # not payable
  return votestosend

def newownerinsteadofoldowner(): # not payable
  return newownerinsteadofoldowner

def d(): # not payable
  return address(dAddress)

def istokensent(): # not payable
  return istokensent

def theFunction(): # not payable
  return theFunction

def isethsent(): # not payable
  return isethsent

def sendwithhex(): # not payable
  return sendwithhex

def tokensaddress(): # not payable
  return tokensaddress

def c(): # not payable
  return c

def contractaddress(): # not payable
  return contractaddress

def g(): # not payable
  return g

def sendto(): # not payable
  return sendtoAddress

def initiatesendtoevote(): # not payable
  return initiatesendtoevote

def ownerbyid(uint256 _param1): # not payable
  return ownerbyid[_param1]

def e(): # not payable
  return e

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def GetWalletDataTwo(): # not payable
  return tokensaddress, depositype, istokensent

def GetFunctionData(): # not payable
  return a, b, c, address(dAddress), e, f, g

def getTokenBalance(address tokenAddress): # not payable
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return ext_call.return_data[0]

def setCallContractValues(uint256 thea, uint256 theb, uint256 thec, address thed, uint256 thee, uint256 thef, uint256 theg) payable: 
  require ownerbyaddress[caller] == caller
  a = thea
  b = theb
  c = thec
  address(dAddress) = thed
  e = thee
  f = thef
  g = theg

def GetWalletData(): # not payable
  return contractaddress, 
         ownerbyid[1],
         ownerbyid[2],
         ownerbyid[3],
         ownerbyid[4],
         ownerbyid[5],
         amounttosend,
         votestosend,
         votestoreplace,
         sendtoAddress,
         newownerinsteadofoldowner,
         oldownertoreplace,
         sendwithhex,
         theFunction

def Deposit(address user, uint256 pid, uint256 amount) payable: 
  if amount != 1:
      require pid == call.value
  else:
      require ext_code.size(user)
      call user.transferFrom(address sender, address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, contractaddress, pid
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32

def initiateReplaceOwner(address theNewOwner, address theOldOwner) payable: 
  require ownerbyaddress[caller] == caller
  require theOldOwner != caller
  require theNewOwner != caller
  require totalowners == 5
  require not initiatereplacevote
  require not initiatesendtoevote
  newownerinsteadofoldowner = theNewOwner
  oldownertoreplace = theOldOwner
  initiatereplacevote = 1
  ownerbyvotetoreplace[caller] = 1
  votestoreplace++

def initiateSendTransaction(address SendTo, uint256 ztheFunction, uint256 amount, uint256 zsendwithhex, address tokensaddr, uint256 dtype) payable: 
  require ownerbyaddress[caller] == caller
  require totalowners == 5
  require not initiatereplacevote
  require not initiatesendtoevote
  require eth.balance(this.address) >= amount
  if zsendwithhex == 1:
      theFunction = ztheFunction
      sendwithhex = zsendwithhex
  sendtoAddress = SendTo
  amounttosend = amount
  tokensaddress = tokensaddr
  depositype = dtype
  votestosend = 1
  initiatesendtoevote = 1
  ownerbyvotetosend[caller] = 1

def CreateOwners(address zinititalowner, address zownertwo, address zownerthree, address zownerfour, address zownerfive) payable: 
  require not areownerscreated
  areownerscreated = 1
  totalowners = 5
  ownerbyaddress[address(zinititalowner)] = zinititalowner
  ownerbyaddress[address(zownertwo)] = zownertwo
  ownerbyaddress[address(zownerthree)] = zownerthree
  ownerbyaddress[address(zownerfour)] = zownerfour
  ownerbyaddress[address(zownerfive)] = zownerfive
  ownerbyid[1] = zinititalowner
  ownerbyid[2] = zownertwo
  ownerbyid[3] = zownerthree
  ownerbyid[4] = zownerfour
  ownerbyid[5] = zownerfive
  contractaddress = this.address

def VoteToReplaceOwner() payable: 
  require ownerbyaddress[caller] == caller
  require initiatereplacevote == 1
  require totalowners == 5
  require oldownertoreplace != caller
  require not ownerbyvotetoreplace[caller]
  require not initiatesendtoevote
  ownerbyvotetoreplace[caller] = 1
  votestoreplace++
  if votestoreplace == 3:
      ownerbyvotetoreplace[stor1] = 0
      ownerbyvotetosend[stor1] = 0
      ownerbyaddress[stor1] = 0
      ownerbyvotetosend[stor0] = 0
      ownerbyvotetoreplace[stor0] = 0
      if ownerbyid[1] == oldownertoreplace:
          ownerbyid[1] = newownerinsteadofoldowner
      else:
          if ownerbyid[2] == oldownertoreplace:
              ownerbyid[2] = newownerinsteadofoldowner
          else:
              if ownerbyid[3] == oldownertoreplace:
                  ownerbyid[3] = newownerinsteadofoldowner
              else:
                  if ownerbyid[4] == oldownertoreplace:
                      ownerbyid[4] = newownerinsteadofoldowner
                  else:
                      if ownerbyid[5] == oldownertoreplace:
                          ownerbyid[5] = newownerinsteadofoldowner
      ownerbyvotetoreplace[stor27[1]] = 0
      ownerbyvotetoreplace[stor27[2]] = 0
      ownerbyvotetoreplace[stor27[3]] = 0
      ownerbyvotetoreplace[stor27[4]] = 0
      ownerbyvotetoreplace[stor27[5]] = 0
      votestoreplace = 0
      initiatereplacevote = 0

def VoteToSend() payable: 
  require ownerbyaddress[caller] == caller
  require not initiatereplacevote
  require totalowners == 5
  require initiatesendtoevote == 1
  require not ownerbyvotetosend[caller]
  votestosend++
  ownerbyvotetosend[caller] = 1
  if votestosend == 3:
      if sendwithhex != 1:
          if depositype == 1:
              call sendtoAddress with:
                 value amounttosend wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              isethsent = 1
          else:
              require ext_code.size(tokensaddress)
              call tokensaddress.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args sendtoAddress, amounttosend
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              istokensent = 1
      else:
          call sendtoAddress with:
             value amounttosend wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          if theFunction == 1:
              mem[132] = 0, mem[132 len 28]
              mem[132] = mem[160 len 4]
              call sendtoAddress.mem[132 len 4] with:
                   gas gas_remaining wei
                  args mem[136 len 28]
              require ext_call.success
          else:
              if theFunction == 2:
                  mem[356 len 256] = unknowndcabe039(uint256 _param1, uint256 _param2, uint256 _param3, address _param4, uint256 _param5, uint256 _param6, uint256 _param7), Mask(224, 0, stor18.field_32), uint32(stor18.field_0), b, c, address(dAddress), e, f, g, mem[356 len 28]
                  mem[580] = mem[608 len 4]
                  call sendtoAddress.mem[356 len 4] with:
                       gas gas_remaining wei
                      args mem[360 len 252]
                  require ext_call.success
              else:
                  if theFunction == 3:
                      mem[324 len 224] = unknown9e0d8fca(uint256 _param1, uint256 _param2, uint256 _param3, address _param4, uint256 _param5, uint256 _param6), Mask(224, 0, stor18.field_32), uint32(stor18.field_0), b, c, address(dAddress), e, f, mem[324 len 28]
                      mem[516] = mem[544 len 4]
                      call sendtoAddress.mem[324 len 4] with:
                           gas gas_remaining wei
                          args mem[328 len 220]
                      require ext_call.success
                  else:
                      if theFunction == 4:
                          mem[132] = 0, mem[132 len 28]
                          mem[132] = mem[160 len 4]
                          call sendtoAddress.mem[132 len 4] with:
                               gas gas_remaining wei
                              args mem[136 len 28]
                          require ext_call.success
                      else:
                          if theFunction == 5:
                              mem[164 len 64] = unknowneb27d299(uint256 _param1), Mask(224, 0, stor18.field_32), uint32(stor18.field_0), mem[164 len 28]
                              mem[196] = mem[224 len 4]
                              call sendtoAddress.mem[164 len 4] with:
                                   gas gas_remaining wei
                                  args mem[168 len 60]
                              require ext_call.success
                          else:
                              if theFunction == 6:
                                  mem[164 len 64] = unknownfa90f51a(uint256 _param1), Mask(224, 0, stor18.field_32), uint32(stor18.field_0), mem[164 len 28]
                                  mem[196] = mem[224 len 4]
                                  call sendtoAddress.mem[164 len 4] with:
                                       gas gas_remaining wei
                                      args mem[168 len 60]
                                  require ext_call.success
                              else:
                                  if theFunction == 7:
                                      mem[164 len 64] = unknown2e8abe2e(uint256 _param1), Mask(224, 0, stor18.field_32), uint32(stor18.field_0), mem[164 len 28]
                                      mem[196] = mem[224 len 4]
                                      call sendtoAddress.mem[164 len 4] with:
                                           gas gas_remaining wei
                                          args mem[168 len 60]
                                      require ext_call.success
                                  else:
                                      if theFunction == 8:
                                          mem[164 len 64] = unknown6488cfe8(uint256 _param1), Mask(224, 0, stor18.field_32), uint32(stor18.field_0), mem[164 len 28]
                                          mem[196] = mem[224 len 4]
                                          call sendtoAddress.mem[164 len 4] with:
                                               gas gas_remaining wei
                                              args mem[168 len 60]
                                          require ext_call.success
                                      else:
                                          if theFunction == 9:
                                              mem[292 len 192] = unknown27736cbe(uint256 _param1, address _param2, uint256 _param3, uint256 _param4, uint256 _param5), Mask(224, 0, stor18.field_32), uint32(stor18.field_0), address(dAddress), c, b, e, mem[292 len 28]
                                              mem[452] = mem[480 len 4]
                                              call sendtoAddress.mem[292 len 4] with:
                                                   gas gas_remaining wei
                                                  args mem[296 len 188]
                                              require ext_call.success
                                          else:
                                              if theFunction == 10:
                                                  mem[260 len 160] = unknownc98357e1(uint256 _param1, address _param2, uint256 _param3, uint256 _param4), Mask(224, 0, stor18.field_32), uint32(stor18.field_0), address(dAddress), c, b, mem[260 len 28]
                                                  mem[388] = mem[416 len 4]
                                                  call sendtoAddress.mem[260 len 4] with:
                                                       gas gas_remaining wei
                                                      args mem[264 len 156]
                                                  require ext_call.success
                                              else:
                                                  if theFunction == 11:
                                                      mem[196 len 96] = 'H/8Z', Mask(224, 0, stor18.field_32), uint32(stor18.field_0), address(dAddress), mem[196 len 28]
                                                      mem[260] = mem[288 len 4]
                                                      call sendtoAddress.mem[196 len 4] with:
                                                           gas gas_remaining wei
                                                          args mem[200 len 92]
                                                      require ext_call.success
                                                  else:
                                                      if theFunction == 12:
                                                          mem[196 len 96] = unknowned4fbf02(uint256 _param1, address _param2), Mask(224, 0, stor18.field_32), uint32(stor18.field_0), address(dAddress), mem[196 len 28]
                                                          mem[260] = mem[288 len 4]
                                                          call sendtoAddress.mem[196 len 4] with:
                                                               gas gas_remaining wei
                                                              args mem[200 len 92]
                                                          require ext_call.success
                                                      else:
                                                          if theFunction == 13:
                                                              mem[196 len 96] = unknown08100b15(address _param1, uint256 _param2), Mask(224, 0, stor3), uint32(stor3), a, mem[196 len 28]
                                                              mem[260] = mem[288 len 4]
                                                              call sendtoAddress.mem[196 len 4] with:
                                                                   gas gas_remaining wei
                                                                  args mem[200 len 92]
                                                              require ext_call.success
                                                          else:
                                                              if theFunction == 14:
                                                                  mem[196 len 96] = unknown4a992a42(address _param1, uint256 _param2), Mask(224, 0, stor3), uint32(stor3), a, mem[196 len 28]
                                                                  mem[260] = mem[288 len 4]
                                                                  call sendtoAddress.mem[196 len 4] with:
                                                                       gas gas_remaining wei
                                                                      args mem[200 len 92]
                                                                  require ext_call.success
                                                              else:
                                                                  if theFunction == 15:
                                                                      mem[164 len 64] = Delegate(address _param1), Mask(224, 0, stor3), uint32(stor3), mem[164 len 28]
                                                                      mem[196] = mem[224 len 4]
                                                                      call sendtoAddress.mem[164 len 4] with:
                                                                           gas gas_remaining wei
                                                                          args mem[168 len 60]
                                                                      require ext_call.success
                                                                  else:
                                                                      if theFunction == 16:
                                                                          mem[260 len 160] = 2271459895, Mask(224, 0, stor18.field_32), uint32(stor18.field_0), b, c, address(dAddress), mem[260 len 28]
                                                                          mem[388] = mem[416 len 4]
                                                                          call sendtoAddress.mem[260 len 4] with:
                                                                               gas gas_remaining wei
                                                                              args mem[264 len 156]
                                                                          require ext_call.success
      ownerbyvotetosend[stor27[1]] = 0
      ownerbyvotetosend[stor27[2]] = 0
      ownerbyvotetosend[stor27[3]] = 0
      ownerbyvotetosend[stor27[4]] = 0
      ownerbyvotetosend[stor27[5]] = 0
      votestosend = 0
      initiatesendtoevote = 0


