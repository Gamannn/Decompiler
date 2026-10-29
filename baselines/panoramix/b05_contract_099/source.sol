# Palkeoramix decompiler. 

const decimals = 18
const START_DATE = 1520776337
const MAX_ETH_FUND = 5263157894736842105263
const MIN_ETH_FUND = 2631578947368421
const MAX_USD_FUND = 2 * 10^6
const KYC_ETH_LMT = 131578947368421052631
const MIN_USD_FUND = 1
const USD_PER_ETH = 380
const TOKENS_PER_ETH = 760
const KYC_USD_LMT = 50000
const TOKENS_PER_USD = 2
const MAX_TOKENS = 4 * 10^6
const FUNDING_PERIOD = (4320 * 24 * 3600)

def storage:
  stor0 is uint8 at storage 0
  totalSupply is uint256 at storage 1
  balanceOf is mapping of uint256 at storage 3
  allowance is mapping of uint256 at storage 4
  __abortFuse is uint8 at storage 5
  icoSuccessful is uint8 at storage 5 offset 8
  newOwner is address at storage 5 offset 16
  depositoAddress is address at storage 6
  etherRaised is uint256 at storage 7
  stor8 is mapping of uint8 at storage 8
  etherContributed is mapping of uint256 at storage 9
  name is array of uint256 at storage 10
  symbol is array of uint256 at storage 11
  owner is address at storage 12
  fundWalletAddress is address at storage 13
  END_DATE is uint256 at storage 14

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def END_DATE(): # not payable
  return END_DATE

def fundWallet(): # not payable
  return fundWalletAddress

def __abortFuse(): # not payable
  return bool(__abortFuse)

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def deposito(): # not payable
  return depositoAddress

def icoSuccessful(): # not payable
  return bool(icoSuccessful)

def kycAddresses(address _param1): # not payable
  return bool(stor8[_param1])

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def etherContributed(address _param1): # not payable
  return etherContributed[_param1]

def etherRaised(): # not payable
  return etherRaised

def newOwner(): # not payable
  return newOwner

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def destroy(): # not payable
  require not stor0
  require owner == caller
  require not __abortFuse
  require not eth.balance(this.address)
  selfdestruct(owner)

def abort(): # not payable
  require not stor0
  require owner == caller
  require not icoSuccessful
  __abortFuse = 0
  return 1

def usdRaised(): # not payable
  require 380 * etherRaised / 380 == etherRaised
  return (380 * etherRaised / 10^18)

def changedeposito(address _addr): # not payable
  require not stor0
  require owner == caller
  depositoAddress = _addr
  return 1

def ethToUsd(uint256 ethAmount): # not payable
  require 380 * ethAmount / 380 == ethAmount
  return (380 * ethAmount / 10^18)

def fundSucceeded(): # not payable
  if not __abortFuse:
      return bool(__abortFuse)
  if block.timestamp > END_DATE:
  return etherRaised >= 2631578947368421

def changeOwner(address _newOwner): # not payable
  require not stor0
  require owner == caller
  log ChangeOwnerTo(address _to=_newOwner)
  newOwner = _newOwner
  return 1

def usdToEth(uint256 _usd): # not payable
  if _usd:
      require _usd
      require 10^18 * _usd / _usd == 10^18
  return (10^18 * _usd / 380)

def fundFailed(): # not payable
  if not __abortFuse:
      return not bool(__abortFuse)
  if block.timestamp <= END_DATE:
      return (block.timestamp > END_DATE)
  return (etherRaised < 2631578947368421)

def acceptOwnership(): # not payable
  require not stor0
  require newOwner == caller
  log ChangedOwner(
        address _from=owner,
        address _to=newOwner)
  owner = newOwner
  return 1

def approve(address spender, uint256 amount): # not payable
  require not stor0
  require icoSuccessful
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def ethToTokens(uint256 _eth): # not payable
  require 380 * _eth / 380 == _eth
  if _eth:
      require _eth
      require 760 * _eth / _eth == 760
  if 760 * _eth:
      require 760 * _eth
      require 76000 * _eth / 760 * _eth == 100
  return (76000 * _eth / 100)

def transferAnyERC20Token(address tokenAddress, uint256 tokens): # not payable
  require owner == caller
  require not stor0
  stor0 = 1
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args owner, tokens
  require ext_call.success
  require ext_call.return_data[0]
  stor0 = 0
  return 1

def addKycAddress(address _addr, bool _kyc): # not payable
  require not stor0
  require owner == caller
  require __abortFuse
  if block.timestamp > END_DATE:
      require etherRaised >= 2631578947368421
  stor8[address(_addr)] = uint8(_kyc)
  log KYCAddress(
        address _addr=_addr,
        bool _kyc=_kyc)
  return 1

def finaliseICO(): # not payable
  require owner == caller
  require not stor0
  stor0 = 1
  require __abortFuse
  require etherRaised >= 2631578947368421
  icoSuccessful = 1
  log FundsTransferred(
        address dividendManager=fundWalletAddress,
        uint256 value=eth.balance(this.address))
  call fundWalletAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  stor0 = 0
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require not stor0
  stor0 = 1
  require icoSuccessful
  require amount <= balanceOf[caller]
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  if amount:
      require amount <= balanceOf[caller]
      balanceOf[caller] -= amount
      require amount + balanceOf[recipient] >= balanceOf[recipient]
      balanceOf[address(recipient)] = amount + balanceOf[recipient]
  if depositoAddress == recipient:
      require ext_code.size(depositoAddress)
      call depositoAddress.notify(address _from, uint256 _value) with:
           gas gas_remaining - 710 wei
          args caller, amount
      require ext_call.success
      require ext_call.return_data[0]
  stor0 = 0
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require not stor0
  stor0 = 1
  require icoSuccessful
  require amount <= allowance[address(sender)][caller]
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require amount <= balanceOf[address(sender)]
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  if amount:
      require amount <= balanceOf[address(sender)]
      balanceOf[address(sender)] -= amount
      require amount + balanceOf[recipient] >= balanceOf[recipient]
      balanceOf[address(recipient)] = amount + balanceOf[recipient]
  if depositoAddress == recipient:
      require ext_code.size(depositoAddress)
      call depositoAddress.notify(address _from, uint256 _value) with:
           gas gas_remaining - 710 wei
          args caller, amount
      require ext_call.success
      require ext_call.return_data[0]
  stor0 = 0
  return 1

def refund(address investor): # not payable
  require not stor0
  stor0 = 1
  if __abortFuse:
      require block.timestamp > END_DATE
      require etherRaised < 2631578947368421
  require balanceOf[address(investor)] <= balanceOf[address(investor)]
  log Transfer(
        address from=balanceOf[address(investor)],
        address to=investor,
        uint256 value=fundWalletAddress)
  if balanceOf[address(investor)]:
      require balanceOf[address(investor)] <= balanceOf[address(investor)]
      balanceOf[address(investor)] = 0
      require balanceOf[address(investor)] + balanceOf[stor13] >= balanceOf[stor13]
      balanceOf[stor13] += balanceOf[address(investor)]
  etherContributed[address(investor)] = 0
  stor8[address(investor)] = 0
  log Refunded(
        address beneficiary=investor,
        uint256 weiAmount=etherContributed[address(investor)])
  if etherContributed[address(investor)] > 0:
      call investor with:
         value etherContributed[address(investor)] wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
  stor0 = 0
  return 1

def _fallback(?) payable: # default function
  require not stor0
  require __abortFuse
  if block.timestamp > END_DATE:
      require etherRaised >= 2631578947368421
  require not icoSuccessful
  require block.timestamp <= END_DATE
  require call.value > 0
  if not stor8[caller]:
      require block.timestamp >= 1520776337
      require call.value + etherContributed[caller] >= etherContributed[caller]
      require call.value + etherContributed[caller] <= 131578947368421052631
  require 380 * call.value / 380 == call.value
  if call.value:
      require call.value
      require 760 * call.value / call.value == 760
  if 760 * call.value:
      require 760 * call.value
      require 76000 * call.value / 760 * call.value == 100
  require 76000 * call.value / 100 <= balanceOf[stor13]
  log Transfer(
        address from=(76000 * call.value / 100),
        address to=fundWalletAddress,
        uint256 value=caller)
  if 76000 * call.value / 100:
      require 76000 * call.value / 100 <= balanceOf[stor13]
      balanceOf[stor13] -= 76000 * call.value / 100
      require (76000 * call.value / 100) + balanceOf[caller] >= balanceOf[caller]
      balanceOf[caller] = (76000 * call.value / 100) + balanceOf[caller]
  require call.value + etherContributed[caller] >= etherContributed[caller]
  etherContributed[caller] += call.value
  require call.value + etherRaised >= etherRaised
  etherRaised += call.value
  require call.value + etherRaised <= 5263157894736842105263

def proxyPurchase(address _addr) payable: 
  require not stor0
  require __abortFuse
  if block.timestamp > END_DATE:
      require etherRaised >= 2631578947368421
  require not icoSuccessful
  require block.timestamp <= END_DATE
  require call.value > 0
  if not stor8[address(_addr)]:
      require block.timestamp >= 1520776337
      require call.value + etherContributed[address(_addr)] >= etherContributed[address(_addr)]
      require call.value + etherContributed[address(_addr)] <= 131578947368421052631
  require 380 * call.value / 380 == call.value
  if call.value:
      require call.value
      require 760 * call.value / call.value == 760
  if 760 * call.value:
      require 760 * call.value
      require 76000 * call.value / 760 * call.value == 100
  require 76000 * call.value / 100 <= balanceOf[stor13]
  log Transfer(
        address from=(76000 * call.value / 100),
        address to=fundWalletAddress,
        uint256 value=_addr)
  if 76000 * call.value / 100:
      require 76000 * call.value / 100 <= balanceOf[stor13]
      balanceOf[stor13] -= 76000 * call.value / 100
      require (76000 * call.value / 100) + balanceOf[_addr] >= balanceOf[_addr]
      balanceOf[address(_addr)] = (76000 * call.value / 100) + balanceOf[_addr]
  require call.value + etherContributed[address(_addr)] >= etherContributed[address(_addr)]
  etherContributed[address(_addr)] += call.value
  require call.value + etherRaised >= etherRaised
  etherRaised += call.value
  require call.value + etherRaised <= 5263157894736842105263
  return 1


