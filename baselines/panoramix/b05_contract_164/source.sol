# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  newOwner is address at storage 1
  symbol is array of uint256 at storage 2
  name is array of uint256 at storage 3
  decimals is uint8 at storage 4
  stor5 is uint256 at storage 5
  balanceOf is mapping of uint256 at storage 6
  allowance is mapping of uint256 at storage 7
  aSBlock is uint256 at storage 8
  aEBlock is uint256 at storage 9
  aCap is uint256 at storage 10
  aTot is uint256 at storage 11
  stor12 is uint256 at storage 12 offset 2
  aAmt is uint256 at storage 12
  sSBlock is uint256 at storage 13
  sEBlock is uint256 at storage 14
  sCap is uint256 at storage 15
  sTot is uint256 at storage 16
  sChunk is uint256 at storage 17
  sPrice is uint256 at storage 18

def name(): # not payable
  return name[0 len name.length]

def aSBlock(): # not payable
  return aSBlock

def decimals(): # not payable
  return decimals

def sPrice(): # not payable
  return sPrice

def aTot(): # not payable
  return aTot

def balanceOf(address account): # not payable
  require calldata.size - 4 >= 32
  return balanceOf[address(account)]

def sTot(): # not payable
  return sTot

def owner(): # not payable
  return owner

def sSBlock(): # not payable
  return sSBlock

def symbol(): # not payable
  return symbol[0 len symbol.length]

def sChunk(): # not payable
  return sChunk

def aEBlock(): # not payable
  return aEBlock

def sCap(): # not payable
  return sCap

def aCap(): # not payable
  return aCap

def sEBlock(): # not payable
  return sEBlock

def newOwner(): # not payable
  return newOwner

def allowance(address owner, address spender): # not payable
  require calldata.size - 4 >= 64
  return allowance[address(owner)][address(spender)]

def aAmt(): # not payable
  return aAmt

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def viewAirdrop(): # not payable
  return aSBlock, aEBlock, aCap, aTot, aAmt

def viewSale(): # not payable
  return sSBlock, sEBlock, sCap, sTot, sChunk, sPrice

def totalSupply(): # not payable
  require balanceOf[0] <= stor5
  return (stor5 - balanceOf[0])

def transferOwnership(address newOwner): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  newOwner = newOwner

def acceptOwnership(): # not payable
  require caller == newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner
  newOwner = 0

def clearETH(): # not payable
  require caller == owner
  call caller with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def startAirdrop(uint256 _aSBlock, uint256 _aEBlock, uint256 _aAmt, uint256 _aCap): # not payable
  require calldata.size - 4 >= 128
  require caller == owner
  aSBlock = _aSBlock
  aEBlock = _aEBlock
  aAmt = _aAmt
  aCap = _aCap
  aTot = 0

def approve(address spender, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def startSale(uint256 _sSBlock, uint256 _sEBlock, uint256 _sChunk, uint256 _sPrice, uint256 _sCap): # not payable
  require calldata.size - 4 >= 160
  require caller == owner
  sSBlock = _sSBlock
  sEBlock = _sEBlock
  sChunk = _sChunk
  sPrice = _sPrice
  sCap = _sCap
  sTot = 0

def transfer(address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  require amount + balanceOf[recipient] >= balanceOf[recipient]
  balanceOf[address(recipient)] = amount + balanceOf[recipient]
  log 0xfeddf252: amount, caller, recipient
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 96
  require amount <= balanceOf[address(sender)]
  balanceOf[address(sender)] -= amount
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require amount + balanceOf[address(recipient)] >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  log 0xfeddf252: amount, sender, recipient
  return 1

def approveAndCall(address _spender, uint256 _value, bytes _extraData): # not payable
  require calldata.size - 4 >= 96
  require _extraData <= unknown10000000()
  require _extraData + 36 <= calldata.size
  require _extraData.length <= unknown10000000() and _extraData + _extraData.length + 36 <= calldata.size
  allowance[caller][address(_spender)] = _value
  mem[ceil32(_extraData.length) + 128] = _value
  log Approval(address owner, address spender, uint256 value):
               Mask(8 * -ceil32(_extraData.length) + _extraData.length + 32, 0, 0),
               mem[_extraData.length + 160 len -_extraData.length + ceil32(_extraData.length)],
               caller,
               _spender,
  require ext_code.size(_spender)
  call _spender with:
       gas gas_remaining wei
      args caller, _value, this.address, Array(len=_extraData.length, data=_extraData[all])
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return 0, 1

def getAirdrop(address _refer): # not payable
  require calldata.size - 4 >= 32
  require aSBlock <= block.number
  require block.number <= aEBlock
  if aTot >= aCap:
      require not aCap
  aTot++
  if _refer != caller:
      if balanceOf[address(_refer)]:
          if _refer:
              require stor12 <= balanceOf[this.address]
              balanceOf[this.address] -= stor12
              require stor12 + balanceOf[_refer] >= balanceOf[_refer]
              balanceOf[address(_refer)] = stor12 + balanceOf[_refer]
              log 0xfeddf252: stor12, this.address, _refer
  require aAmt <= balanceOf[this.address]
  balanceOf[this.address] -= aAmt
  require aAmt + balanceOf[caller] >= balanceOf[caller]
  balanceOf[caller] += aAmt
  log 0xfeddf252: aAmt, this.address, caller
  return 1

def tokenSale(address _refer) payable: 
  require calldata.size - 4 >= 32
  require sSBlock <= block.number
  require block.number <= sEBlock
  if sTot >= sCap:
      require not sCap
  require sPrice
  sTot++
  if not sChunk:
      if _refer != caller:
          if balanceOf[address(_refer)]:
              if _refer:
                  require call.value / sPrice / 2 <= balanceOf[this.address]
                  balanceOf[this.address] -= call.value / sPrice / 2
                  require (call.value / sPrice / 2) + balanceOf[_refer] >= balanceOf[_refer]
                  balanceOf[address(_refer)] = (call.value / sPrice / 2) + balanceOf[_refer]
                  log 0xfeddf252: (call.value / sPrice / 2), this.address, _refer
      require call.value / sPrice <= balanceOf[this.address]
      balanceOf[this.address] -= call.value / sPrice
      require (call.value / sPrice) + balanceOf[caller] >= balanceOf[caller]
      balanceOf[caller] += call.value / sPrice
      log 0xfeddf252: (call.value / sPrice), this.address, caller
  else:
      if _refer != caller:
          if balanceOf[address(_refer)]:
              if _refer:
                  require sChunk * call.value / sPrice / 2 <= balanceOf[this.address]
                  balanceOf[this.address] -= sChunk * call.value / sPrice / 2
                  require (sChunk * call.value / sPrice / 2) + balanceOf[_refer] >= balanceOf[_refer]
                  balanceOf[address(_refer)] = (sChunk * call.value / sPrice / 2) + balanceOf[_refer]
                  log 0xfeddf252: (sChunk * call.value / sPrice / 2), this.address, _refer
      require sChunk * call.value / sPrice <= balanceOf[this.address]
      balanceOf[this.address] += -1 * sChunk * call.value / sPrice
      require (sChunk * call.value / sPrice) + balanceOf[caller] >= balanceOf[caller]
      balanceOf[caller] += sChunk * call.value / sPrice
      log 0xfeddf252: (sChunk * call.value / sPrice), this.address, caller
  return 1


