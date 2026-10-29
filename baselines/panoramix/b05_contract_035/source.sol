# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  tokenRewardContractAddress is address at storage 1
  totalAirDropToken is uint256 at storage 2
  collectorAddress is address at storage 3
  balanceOf is mapping of uint256 at storage 4

def tokenRewardContract(): # not payable
  return tokenRewardContractAddress

def balanceOf(address account): # not payable
  return balanceOf[account]

def owner(): # not payable
  return owner

def collectorAddress(): # not payable
  return collectorAddress

def totalAirDropToken(): # not payable
  return totalAirDropToken

#
#  Regular functions
#

def transferOwnership(address newOwner): # not payable
  require caller == owner
  owner = newOwner

def modifyCollectorAddress(address newCollectorAddress): # not payable
  require caller == owner
  collectorAddress = newCollectorAddress
  return 0

def burn(uint256 _value): # not payable
  require caller == owner
  require _value > 0
  require _value <= totalAirDropToken
  totalAirDropToken -= _value
  log Burn(uint256 tokens=_value)

def additional(uint256 amount): # not payable
  require caller == owner
  require amount > 0
  require amount + totalAirDropToken >= totalAirDropToken
  totalAirDropToken += amount
  log Additional(uint256 amount=amount)

def collectEtherBack(): # not payable
  require caller == owner
  require eth.balance(this.address) > 0
  require collectorAddress
  call collectorAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def getTokenBalance(address tokenAddress, address who): # not payable
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args who
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return ext_call.return_data[0]

def collectOtherTokens(address tokenContract): # not payable
  require caller == owner
  require ext_code.size(tokenContract)
  call tokenContract.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(tokenContract)
  call tokenContract.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args collectorAddress, ext_call.return_data[0]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return bool(ext_call.return_data[0])

def collectAirDropTokenBack(uint256 airDropTokenNum): # not payable
  require caller == owner
  require 0 < totalAirDropToken
  require collectorAddress
  require ext_code.size(tokenRewardContractAddress)
  if airDropTokenNum > 0:
      call tokenRewardContractAddress.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args collectorAddress, 10^18 * airDropTokenNum
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
  else:
      call tokenRewardContractAddress.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args collectorAddress, 10^18 * totalAirDropToken
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      totalAirDropToken = 0
  log CollectAirDropTokenBack(
        address collectorAddress=collectorAddress,
        uint256 airDropTokenNum=airDropTokenNum)

def _fallback(?) payable: # default function
  require totalAirDropToken > 0
  require not balanceOf[caller]
  if totalAirDropToken >= 10 * 10^6:
      require 200 <= totalAirDropToken
      totalAirDropToken -= 200
      balanceOf[caller] = 200
      require ext_code.size(tokenRewardContractAddress)
      call tokenRewardContractAddress.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, 200 * 10^18
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      log FundTransfer(
            address backer=caller,
            uint256 amount=200,
            bool isContribution=1)
  else:
      if 2500000 <= totalAirDropToken:
          require 150 <= totalAirDropToken
          totalAirDropToken -= 150
          balanceOf[caller] = 150
          require ext_code.size(tokenRewardContractAddress)
          call tokenRewardContractAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args caller, 150 * 10^18
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          log FundTransfer(
                address backer=caller,
                uint256 amount=150,
                bool isContribution=1)
      else:
          if 500000 <= totalAirDropToken:
              require 100 <= totalAirDropToken
              totalAirDropToken -= 100
              balanceOf[caller] = 100
              require ext_code.size(tokenRewardContractAddress)
              call tokenRewardContractAddress.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args caller, 100 * 10^18
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              log FundTransfer(
                    address backer=caller,
                    uint256 amount=100,
                    bool isContribution=1)
          else:
              require 50 <= totalAirDropToken
              require 50 <= totalAirDropToken
              totalAirDropToken -= 50
              balanceOf[caller] = 50
              require ext_code.size(tokenRewardContractAddress)
              call tokenRewardContractAddress.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args caller, 50 * 10^18
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              log FundTransfer(
                    address backer=caller,
                    uint256 amount=50,
                    bool isContribution=1)


