# Palkeoramix decompiler. 
#
#  I failed with these: 
#  - oferta()
#  All the rest is below.
#

def storage:
  beneficiaryAddress is address at storage 0
  tokenAddress is address at storage 1
  tokenPrice is uint256 at storage 2
  deadline is uint256 at storage 3
  goalInEthers is uint256 at storage 4
  amountRaised is uint256 at storage 5
  balanceOf is mapping of uint256 at storage 6
  tokenBalanceOf is mapping of uint256 at storage 7
  crowdsaleClosed is uint8 at storage 8
  goalReached is uint8 at storage 8 offset 8
  stor8 is uint256 at storage 8 offset 8

def deadline(): # not payable
  return deadline

def beneficiary(): # not payable
  return beneficiaryAddress

def balanceOf(address account): # not payable
  return balanceOf[account]

def amountRaised(): # not payable
  return amountRaised

def goalReached(): # not payable
  return bool(goalReached)

def tokenPrice(): # not payable
  return tokenPrice

def goalInEthers(): # not payable
  return goalInEthers

def crowdsaleClosed(): # not payable
  return bool(crowdsaleClosed)

def tokenBalanceOf(address _param1): # not payable
  return tokenBalanceOf[_param1]

def token(): # not payable
  return tokenAddress

#
#  Regular functions
#

def recalcTokenPrice(): # not payable
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  if ext_call.return_data[0] <= 4 * 10^11:
      tokenPrice = 5 * 10^15
  else:
      if ext_call.return_data[0] <= 12 * 10^11:
          tokenPrice = 438 * 10^13

def transferGainedEther(): # not payable
  require goalReached
  require caller == beneficiaryAddress
  call beneficiaryAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if ext_call.success:
      log FundTransfer(
            address backer=beneficiaryAddress,
            uint256 amount=eth.balance(this.address),
            bool isContribution=0)

def recalcFlags(): # not payable
  if block.timestamp >= deadline:
      crowdsaleClosed = 1
  else:
      require ext_code.size(tokenAddress)
      call tokenAddress.balanceOf(address account) with:
           gas gas_remaining - 710 wei
          args this.address
      require ext_call.success
      if ext_call.return_data[0] <= 0:
          crowdsaleClosed = 1
  if amountRaised >= goalInEthers:
      stor8 = 1

def transferRemainingTokens(): # not payable
  require crowdsaleClosed
  require caller == beneficiaryAddress
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args beneficiaryAddress, ext_call.return_data[0]
  require ext_call.success

def receiveApproval(address _from, uint256 _value, address _token, bytes _extraData): # not payable
  require crowdsaleClosed
  require not goalReached
  require tokenAddress == _token
  require tokenBalanceOf[address(_from)] == _value
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args _from
  require ext_call.success
  require tokenBalanceOf[address(_from)] == ext_call.return_data[0]
  require balanceOf[address(_from)] > 0
  require ext_code.size(tokenAddress)
  call tokenAddress.transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args address(_from), address(this.address), tokenBalanceOf[address(_from)]
  require ext_call.success
  call _from with:
     value balanceOf[address(_from)] wei
       gas 2300 * is_zero(value) wei
  balanceOf[address(_from)] = 0
  tokenBalanceOf[address(_from)] = 0
  log FundTransfer(
        address backer=address(_from),
        uint256 amount=balanceOf[address(_from)],
        bool isContribution=0)

def _fallback(?) payable: # default function
  require not crowdsaleClosed
  if call.value:
      require call.value
      require 10^6 * call.value / call.value == 10^6
  require tokenPrice
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_call.return_data[0] >= 10^6 * call.value / tokenPrice
  require amountRaised + call.value >= amountRaised
  amountRaised += call.value
  require balanceOf[caller] + call.value >= balanceOf[caller]
  balanceOf[caller] += call.value
  require tokenBalanceOf[caller] + (10^6 * call.value / tokenPrice) >= tokenBalanceOf[caller]
  tokenBalanceOf[caller] += 10^6 * call.value / tokenPrice
  log FundTransfer(
        address backer=caller,
        uint256 amount=call.value,
        bool isContribution=1)
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args caller, 10^6 * call.value / tokenPrice
  require ext_call.success
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  if ext_call.return_data[0] <= 4 * 10^11:
      tokenPrice = 5 * 10^15
  else:
      if ext_call.return_data[0] <= 12 * 10^11:
          tokenPrice = 438 * 10^13


