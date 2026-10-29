# Palkeoramix decompiler. 

const name = 'Digital Humanity Token'
const symbol = 'DHT'

def storage:
  balanceOf is mapping of uint256 at storage 0
  allowance is mapping of uint256 at storage 1
  eTHBalance is mapping of uint256 at storage 2
  totalSupply is uint256 at storage 3
  decimals is uint8 at storage 4 offset 160
  contract_owner_address is address at storage 4
  start_sale is uint256 at storage 5
  presalePeriod is uint256 at storage 6
  affiliateAddress is address at storage 7
  maxAmountPresale_USD is uint256 at storage 8
  soldAmount_USD is uint256 at storage 9

def totalSupply(): # not payable
  return totalSupply

def maxAmountPresale_USD(): # not payable
  return maxAmountPresale_USD

def decimals(): # not payable
  return decimals

def start_sale(): # not payable
  return start_sale

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def soldAmount_USD(): # not payable
  return soldAmount_USD

def ETHBalance(address _param1): # not payable
  return eTHBalance[_param1]

def affiliateAddress(): # not payable
  return affiliateAddress

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

def presalePeriod(): # not payable
  return presalePeriod

def contract_owner_address(): # not payable
  return contract_owner_address

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def depositContrac(uint256 _value) payable: 
  allowance[caller][address(this.address)] = _value
  log Approval(
        address owner=_value,
        address spender=caller,
        uint256 value=this.address)
  call this.address with:
     value _value wei
       gas 2300 * is_zero(value) wei
  return bool(ext_call.success)

def burn(uint256 _value): # not payable
  require _value <= balanceOf[caller]
  require _value <= balanceOf[caller]
  balanceOf[caller] = balanceOf[caller] - _value
  require _value <= totalSupply
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)

def transfer(address recipient, uint256 amount): # not payable
  require recipient
  require amount <= balanceOf[caller]
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  require amount + balanceOf[recipient] >= balanceOf[recipient]
  balanceOf[address(recipient)] = amount + balanceOf[recipient]
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def transferSale(address _to, uint256 _value, uint256 _eth_price, uint256 _usd_amount): # not payable
  require _to
  require _value <= balanceOf[caller]
  require _value <= balanceOf[caller]
  balanceOf[caller] -= _value
  require _value + balanceOf[_to] >= balanceOf[_to]
  balanceOf[address(_to)] = _value + balanceOf[_to]
  log Transfer(
        address from=_value,
        address to=caller,
        uint256 value=_to)
  require _eth_price + eTHBalance[address(_to)] >= eTHBalance[address(_to)]
  eTHBalance[address(_to)] += _eth_price
  soldAmount_USD += _usd_amount
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require recipient
  require amount <= balanceOf[address(sender)]
  require amount <= allowance[address(sender)][caller]
  require amount <= balanceOf[address(sender)]
  balanceOf[address(sender)] -= amount
  require amount + balanceOf[recipient] >= balanceOf[recipient]
  balanceOf[address(recipient)] = amount + balanceOf[recipient]
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def refund(address investor) payable: 
  require 0 < eth.balance(this.address)
  require block.timestamp > (24 * 3600 * presalePeriod) + start_sale
  require soldAmount_USD < maxAmountPresale_USD
  require balanceOf[address(investor)] > 0
  require eTHBalance[address(investor)] > 0
  require balanceOf[address(investor)] <= balanceOf[address(investor)]
  balanceOf[address(investor)] = 0
  require balanceOf[address(investor)] + balanceOf[stor4] >= balanceOf[stor4]
  balanceOf[stor4] += balanceOf[address(investor)]
  eTHBalance[address(investor)] = 0
  allowance[caller][address(investor)] = eTHBalance[address(investor)]
  log Approval(
        address owner=eTHBalance[address(investor)],
        address spender=caller,
        uint256 value=investor)
  call investor with:
     value eTHBalance[address(investor)] wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return 1


