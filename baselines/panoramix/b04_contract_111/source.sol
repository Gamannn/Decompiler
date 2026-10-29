# Palkeoramix decompiler. 

def storage:
  owner1 is address at storage 0
  pendingOwner1 is address at storage 1
  owner2 is address at storage 2
  pendingOwner2 is address at storage 3
  stor4 is mapping of uint8 at storage 4
  ownerHistory is array of address at storage 5
  paused is uint8 at storage 6
  balance1 is uint256 at storage 7
  balance2 is uint256 at storage 8
  tokenAddress is address at storage 9
  minPaymentWei is uint256 at storage 10
  tokensPerWei is uint256 at storage 11
  maxCapTokens is uint256 at storage 12
  totalTokensSold is uint256 at storage 13
  totalWeiReceived is uint256 at storage 14
  stor15 is mapping of uint8 at storage 15

def tokensPerWei(): # not payable
  return tokensPerWei

def isBuyer(address _param1): # not payable
  return bool(stor15[_param1])

def ownerHistoryCount(): # not payable
  return ownerHistory.length

def balance2(): # not payable
  return balance2

def ownerHistory(uint256 _param1): # not payable
  require _param1 < ownerHistory.length
  return address(ownerHistory[_param1])

def owner2(): # not payable
  return owner2

def paused(): # not payable
  return bool(paused)

def totalTokensSold(): # not payable
  return totalTokensSold

def owner1(): # not payable
  return owner1

def minPaymentWei(): # not payable
  return minPaymentWei

def ownerMap(address _param1): # not payable
  return bool(stor4[_param1])

def totalWeiReceived(): # not payable
  return totalWeiReceived

def pendingOwner2(): # not payable
  return pendingOwner2

def pendingOwner1(): # not payable
  return pendingOwner1

def maxCapTokens(): # not payable
  return maxCapTokens

def balance1(): # not payable
  return balance1

def token(): # not payable
  return tokenAddress

#
#  Regular functions
#

def pause(): # not payable
  if owner1 != caller:
      require owner2 == caller
  paused = 1

def resume(): # not payable
  if owner1 != caller:
      require owner2 == caller
  require paused
  paused = 0

def transferOwnership2(address _newOwner2): # not payable
  require owner2 == caller
  pendingOwner2 = _newOwner2

def transferOwnership1(address _newOwner1): # not payable
  require owner1 == caller
  pendingOwner1 = _newOwner1

def claimOwnership1(): # not payable
  require pendingOwner1 == caller
  owner1 = pendingOwner1
  pendingOwner1 = 0

def claimOwnership2(): # not payable
  require pendingOwner2 == caller
  owner2 = pendingOwner2
  pendingOwner2 = 0

def isSuperOwner(address _addr): # not payable
  if owner1 == _addr:
      return True
  return (owner2 == _addr)

def isOwner(address account): # not payable
  if owner1 == account:
      return True
  if owner2 == account:
      return True
  return bool(stor4[address(account)])

def withdraw2(address _to): # not payable
  require owner2 == caller
  if balance2 > 0:
      call _to with:
         value balance2 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success

def withdraw1(address _to): # not payable
  require owner1 == caller
  if balance1 > 0:
      call _to with:
         value balance1 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success

def setTokenPrice(uint256 newPrice): # not payable
  if owner1 != caller:
      require owner2 == caller
  require newPrice > 0
  log ChangeTokenPriceEvent(
        uint256 _oldPrice=tokensPerWei,
        uint256 _newPrice=newPrice)
  tokensPerWei = newPrice

def setMaxCapTokens(uint256 _maxCap): # not payable
  if owner1 != caller:
      require owner2 == caller
  require _maxCap > 0
  log ChangeMaxCapTokensEvent(
        uint256 _oldMaxCap=maxCapTokens,
        uint256 _newMaxCap=_maxCap)
  maxCapTokens = _maxCap

def weiToTokens(uint256 _amountWei): # not payable
  if not _amountWei:
      return (tokensPerWei * _amountWei)
  require _amountWei
  require tokensPerWei * _amountWei / _amountWei == tokensPerWei
  return (tokensPerWei * _amountWei)

def removeOwner(address owner): # not payable
  if owner1 != caller:
      require owner2 == caller
  require stor4[address(owner)]
  stor4[address(owner)] = 0
  log OwnerRemovedEvent(address _oldOwner=owner)

def setToken(address _token): # not payable
  if owner1 != caller:
      require owner2 == caller
  require _token
  require tokenAddress != _token
  log ChangeTokenEvent(
        address _oldAddress=tokenAddress,
        address _newAddress=_token)
  tokenAddress = _token

def addOwner(address owner): # not payable
  if owner1 != caller:
      require owner2 == caller
  require owner
  require not stor4[address(owner)]
  stor4[address(owner)] = 1
  ownerHistory.length++
  if not ownerHistory.length <= ownerHistory.length + 1:
      idx = ownerHistory.length + 1
      while ownerHistory.length > idx:
          uint256(ownerHistory[idx]) = 0
          idx = idx + 1
          continue 
  address(ownerHistory[ownerHistory.length]) = owner
  log OwnerAddedEvent(address _newOwner=owner)

def _fallback(?) payable: # default function
  require not paused
  require call.value >= minPaymentWei
  if call.value:
      require call.value
      require tokensPerWei * call.value / call.value == tokensPerWei
  require (tokensPerWei * call.value) + totalTokensSold >= totalTokensSold
  require (tokensPerWei * call.value) + totalTokensSold <= maxCapTokens
  require ext_code.size(tokenAddress)
  call tokenAddress.sell(address _recipient, uint256 _value) with:
       gas gas_remaining - 710 wei
      args caller, tokensPerWei * call.value
  require ext_call.success
  require ext_call.return_data[0]
  require (tokensPerWei * call.value) + totalTokensSold >= totalTokensSold
  totalTokensSold += tokensPerWei * call.value
  require call.value + totalWeiReceived >= totalWeiReceived
  totalWeiReceived += call.value
  stor15[caller] = 1
  log ReceiveEthEvent(
        address _buyer=call.value,
        uint256 _amountWei=caller)
  require (call.value / 2) + balance1 >= balance1
  balance1 += call.value / 2
  require call.value - (call.value / 2) + balance2 >= balance2
  balance2 = call.value - (call.value / 2) + balance2

def sellTokensForEth(address _buyer, uint256 _amountWei) payable: 
  require not paused
  require _amountWei >= minPaymentWei
  if _amountWei:
      require _amountWei
      require tokensPerWei * _amountWei / _amountWei == tokensPerWei
  require (tokensPerWei * _amountWei) + totalTokensSold >= totalTokensSold
  require (tokensPerWei * _amountWei) + totalTokensSold <= maxCapTokens
  require ext_code.size(tokenAddress)
  call tokenAddress.sell(address _recipient, uint256 _value) with:
       gas gas_remaining - 710 wei
      args address(_buyer), tokensPerWei * _amountWei
  require ext_call.success
  require ext_call.return_data[0]
  require (tokensPerWei * _amountWei) + totalTokensSold >= totalTokensSold
  totalTokensSold += tokensPerWei * _amountWei
  require _amountWei + totalWeiReceived >= totalWeiReceived
  totalWeiReceived += _amountWei
  stor15[address(_buyer)] = 1
  log ReceiveEthEvent(
        address _buyer=_amountWei,
        uint256 _amountWei=_buyer)
  require (_amountWei / 2) + balance1 >= balance1
  balance1 += _amountWei / 2
  require _amountWei - (_amountWei / 2) + balance2 >= balance2
  balance2 = _amountWei - (_amountWei / 2) + balance2


