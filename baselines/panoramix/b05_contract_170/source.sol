# Palkeoramix decompiler. 

const name = 'GLXCoin'
const tokenPreSaleRate = 875
const decimals = 18
const tokenCreationPreSaleCap = 10000000 * 10^18
const preSaleBlockNumber = 169457
const tokenCreationCap = 50000000 * 10^18
const symbol = 'GLXC'
const minTokenPurchaseAmount = 8 * 10^15
const ethFundDeposit = 0xee9b66740ecf1a3e583e61b66c5b8563882b5d12
const tokenCrowdsaleRate = 700

def storage:
  totalSupply is uint256 at storage 0
  balanceOf is mapping of uint256 at storage 1
  allowance is mapping of uint256 at storage 2
  owner is address at storage 3
  version is array of uint256 at storage 4
  emergencyFlag is uint8 at storage 5
  stor5 is uint256 at storage 5
  fundingStartBlock is uint256 at storage 6
  fundingEndBlock is uint256 at storage 7
  finalBlockNumber is uint256 at storage 8

def totalSupply(): # not payable
  return totalSupply

def version(): # not payable
  return version[0 len version.length]

def finalBlockNumber(): # not payable
  return finalBlockNumber

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def fundingEndBlock(): # not payable
  return fundingEndBlock

def emergencyFlag(): # not payable
  return bool(uint8(emergencyFlag))

def fundingStartBlock(): # not payable
  return fundingStartBlock

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def transferOwnership(address newOwner): # not payable
  require caller == owner
  if newOwner:
      owner = newOwner

def drain(): # not payable
  require caller == owner
  call 0xee9b66740ecf1a3e583e61b66c5b8563882b5d12 with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def changeEndBlock(uint256 _bonusEndBlock): # not payable
  require caller == owner
  require _bonusEndBlock > fundingStartBlock
  fundingEndBlock = _bonusEndBlock
  return fundingEndBlock

def emergencyToggle(): # not payable
  require caller == owner
  uint256(stor5) = not bool(uint8(emergencyFlag)) or Mask(248, 8, uint256(stor5))

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  if balanceOf[caller] < amount:
      return 0
  if amount <= 0:
      return 0
  balanceOf[caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def mint(address _to, uint256 _amount): # not payable
  require caller == owner
  require not uint8(emergencyFlag)
  require totalSupply + _amount >= totalSupply
  require totalSupply + _amount >= _amount
  totalSupply += _amount
  require totalSupply <= 50000000 * 10^18
  balanceOf[address(_to)] += _amount
  log Mint(
        address to=_amount,
        uint256 amount=_to)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  if balanceOf[address(sender)] < amount:
      return 0
  if allowance[address(sender)][caller] < amount:
      return 0
  if amount <= 0:
      return 0
  balanceOf[address(recipient)] += amount
  balanceOf[address(sender)] -= amount
  allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def buyToken() payable: 
  require not uint8(emergencyFlag)
  require block.number <= fundingEndBlock
  require call.value >= 8 * 10^15
  require fundingStartBlock + 169457 >= fundingStartBlock
  require fundingStartBlock + 169457 >= 169457
  if block.number >= fundingStartBlock + 169457:
      if call.value:
          require call.value
          require 700 * call.value / call.value == 700
      require totalSupply + (700 * call.value) >= totalSupply
      require totalSupply + (700 * call.value) >= 700 * call.value
      totalSupply += 700 * call.value
      require totalSupply <= 50000000 * 10^18
      balanceOf[caller] += 700 * call.value
      log CreateGLX(
            address _to=(700 * call.value),
            uint256 _value=caller)
  else:
      if totalSupply >= 10000000 * 10^18:
          if call.value:
              require call.value
              require 700 * call.value / call.value == 700
          require totalSupply + (700 * call.value) >= totalSupply
          require totalSupply + (700 * call.value) >= 700 * call.value
          totalSupply += 700 * call.value
          require totalSupply <= 50000000 * 10^18
          balanceOf[caller] += 700 * call.value
          log CreateGLX(
                address _to=(700 * call.value),
                uint256 _value=caller)
      else:
          if call.value:
              require call.value
              require 875 * call.value / call.value == 875
          require totalSupply + (875 * call.value) >= totalSupply
          require totalSupply + (875 * call.value) >= 875 * call.value
          totalSupply += 875 * call.value
          require totalSupply <= 50000000 * 10^18
          balanceOf[caller] += 875 * call.value
          log CreateGLX(
                address _to=(875 * call.value),
                uint256 _value=caller)

def _fallback(?) payable: # default function
  require not uint8(emergencyFlag)
  require block.number <= fundingEndBlock
  require call.value >= 8 * 10^15
  require fundingStartBlock + 169457 >= fundingStartBlock
  require fundingStartBlock + 169457 >= 169457
  if block.number >= fundingStartBlock + 169457:
      if call.value:
          require call.value
          require 700 * call.value / call.value == 700
      require totalSupply + (700 * call.value) >= totalSupply
      require totalSupply + (700 * call.value) >= 700 * call.value
      totalSupply += 700 * call.value
      require totalSupply <= 50000000 * 10^18
      balanceOf[caller] += 700 * call.value
      log CreateGLX(
            address _to=(700 * call.value),
            uint256 _value=caller)
  else:
      if totalSupply >= 10000000 * 10^18:
          if call.value:
              require call.value
              require 700 * call.value / call.value == 700
          require totalSupply + (700 * call.value) >= totalSupply
          require totalSupply + (700 * call.value) >= 700 * call.value
          totalSupply += 700 * call.value
          require totalSupply <= 50000000 * 10^18
          balanceOf[caller] += 700 * call.value
          log CreateGLX(
                address _to=(700 * call.value),
                uint256 _value=caller)
      else:
          if call.value:
              require call.value
              require 875 * call.value / call.value == 875
          require totalSupply + (875 * call.value) >= totalSupply
          require totalSupply + (875 * call.value) >= 875 * call.value
          totalSupply += 875 * call.value
          require totalSupply <= 50000000 * 10^18
          balanceOf[caller] += 875 * call.value
          log CreateGLX(
                address _to=(875 * call.value),
                uint256 _value=caller)


