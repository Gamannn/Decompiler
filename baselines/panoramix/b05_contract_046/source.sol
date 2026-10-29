# Palkeoramix decompiler. 

def storage:
  creatorAddress is address at storage 0
  tokenContractAddress is address at storage 1
  tokenPrice is uint256 at storage 2
  deadline is uint256 at storage 3

def creator(): # not payable
  return creatorAddress

def deadline(): # not payable
  return deadline

def tokenContract(): # not payable
  return tokenContractAddress

def tokenPrice(): # not payable
  return tokenPrice

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def setPrice(uint256 _price): # not payable
  if caller == creatorAddress:
      tokenPrice = _price

def setDeadline(uint256 _deadline): # not payable
  if caller == creatorAddress:
      deadline = _deadline

def payout(): # not payable
  call creatorAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def buyTokens(address beneficiary) payable: 
  require block.timestamp < deadline
  require tokenPrice > 0
  require tokenPrice
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args address(beneficiary), 10^18 * call.value / tokenPrice
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]


