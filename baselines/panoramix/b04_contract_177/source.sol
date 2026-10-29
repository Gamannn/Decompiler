# Palkeoramix decompiler. 

const name = 'FIREDATE'
const decimals = 0
const checkContractBalance = eth.balance(this.address)
const tokenCreationCap = 88000000 * 10^18
const symbol = 'LIPS'

def storage:
  totalSupply is uint256 at storage 0
  balanceOf is mapping of uint256 at storage 1
  allowance is mapping of uint256 at storage 2
  version is array of uint256 at storage 3
  ethFundDepositAddress is address at storage 4
  isFinalized is uint8 at storage 5 offset 160
  tokenFundDepositAddress is address at storage 5
  fundingStartBlock is uint256 at storage 6
  fundingEndBlock is uint256 at storage 7
  crowdsaleSupply is uint256 at storage 8
  tokenExchangeRate is uint256 at storage 9
  tokenCrowdsaleCap is uint256 at storage 10

def totalSupply(): # not payable
  return totalSupply

def tokenExchangeRate(): # not payable
  return tokenExchangeRate

def version(): # not payable
  return version[0 len version.length]

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def isFinalized(): # not payable
  return bool(isFinalized)

def fundingEndBlock(): # not payable
  return fundingEndBlock

def tokenFundDeposit(): # not payable
  return tokenFundDepositAddress

def ethFundDeposit(): # not payable
  return ethFundDepositAddress

def crowdsaleSupply(): # not payable
  return crowdsaleSupply

def fundingStartBlock(): # not payable
  return fundingStartBlock

def tokenCrowdsaleCap(): # not payable
  return tokenCrowdsaleCap

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def finalize(uint256 auctionId): # not payable
  require not isFinalized
  isFinalized = 1
  require auctionId < eth.balance(this.address)
  call ethFundDepositAddress with:
     value auctionId wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def updateParams(uint256 _tokenExchangeRate, uint256 _tokenCrowdsaleCap, uint256 _fundingStartBlock, uint256 _fundingEndBlock): # not payable
  require block.number < fundingStartBlock
  require not isFinalized
  tokenExchangeRate = _tokenExchangeRate
  tokenCrowdsaleCap = _tokenCrowdsaleCap
  fundingStartBlock = _fundingStartBlock
  fundingEndBlock = _fundingEndBlock

def transfer(address recipient, uint256 amount): # not payable
  if amount > balanceOf[caller]:
      return 0
  if amount <= 0:
      return 0
  balanceOf[caller] -= amount
  balanceOf[recipient] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  if amount > balanceOf[address(sender)]:
      return 0
  if amount > allowance[address(sender)][caller]:
      return 0
  if amount <= 0:
      return 0
  balanceOf[address(recipient)] += amount
  balanceOf[sender] -= amount
  allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def createTokens() payable: 
  require not isFinalized
  require block.number >= fundingStartBlock
  require block.number < fundingEndBlock
  require call.value > 0
  if call.value:
      require call.value
      require tokenExchangeRate * call.value / call.value == tokenExchangeRate
  require (tokenExchangeRate * call.value) + crowdsaleSupply >= crowdsaleSupply
  require (tokenExchangeRate * call.value) + crowdsaleSupply >= tokenExchangeRate * call.value
  crowdsaleSupply += tokenExchangeRate * call.value
  require tokenCrowdsaleCap >= (tokenExchangeRate * call.value) + crowdsaleSupply
  require (tokenExchangeRate * call.value) + balanceOf[caller] >= balanceOf[caller]
  require (tokenExchangeRate * call.value) + balanceOf[caller] >= tokenExchangeRate * call.value
  balanceOf[caller] += tokenExchangeRate * call.value
  require tokenExchangeRate * call.value <= balanceOf[stor5]
  balanceOf[stor5] += -1 * tokenExchangeRate * call.value
  log CreateFIREDATE(
        address _to=(tokenExchangeRate * call.value),
        uint256 _value=caller)

def _fallback(?) payable: # default function
  require not isFinalized
  require block.number >= fundingStartBlock
  require block.number < fundingEndBlock
  require call.value > 0
  if call.value:
      require call.value
      require tokenExchangeRate * call.value / call.value == tokenExchangeRate
  require (tokenExchangeRate * call.value) + crowdsaleSupply >= crowdsaleSupply
  require (tokenExchangeRate * call.value) + crowdsaleSupply >= tokenExchangeRate * call.value
  crowdsaleSupply += tokenExchangeRate * call.value
  require tokenCrowdsaleCap >= (tokenExchangeRate * call.value) + crowdsaleSupply
  require (tokenExchangeRate * call.value) + balanceOf[caller] >= balanceOf[caller]
  require (tokenExchangeRate * call.value) + balanceOf[caller] >= tokenExchangeRate * call.value
  balanceOf[caller] += tokenExchangeRate * call.value
  require tokenExchangeRate * call.value <= balanceOf[stor5]
  balanceOf[stor5] += -1 * tokenExchangeRate * call.value
  log CreateFIREDATE(
        address _to=(tokenExchangeRate * call.value),
        uint256 _value=caller)


