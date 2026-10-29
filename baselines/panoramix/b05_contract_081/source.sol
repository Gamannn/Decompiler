# Palkeoramix decompiler. 

def storage:
  admin_address is address at storage 0
  account_address is address at storage 1
  balanceOf is mapping of uint256 at storage 2
  name is array of uint256 at storage 3
  symbol is array of uint256 at storage 4
  decimals is uint8 at storage 5
  totalSupply is uint256 at storage 7
  allowance is mapping of uint256 at storage 8
  direct_drop_switch is uint8 at storage 9
  direct_drop_rate is uint256 at storage 10
  direct_drop_address is address at storage 11
  direct_drop_range is uint8 at storage 12 offset 160
  direct_drop_withdraw_address is address at storage 12
  direct_drop_range_start is uint256 at storage 13
  direct_drop_range_end is uint256 at storage 14

def name(): # not payable
  return name[0 len name.length]

def direct_drop_withdraw_address(): # not payable
  return direct_drop_withdraw_address

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def direct_drop_rate(): # not payable
  return direct_drop_rate

def direct_drop_range_end(): # not payable
  return direct_drop_range_end

def direct_drop_switch(): # not payable
  return bool(direct_drop_switch)

def direct_drop_range_start(): # not payable
  return direct_drop_range_start

def account_address(): # not payable
  return account_address

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def symbol(): # not payable
  return symbol[0 len symbol.length]

def direct_drop_address(): # not payable
  return direct_drop_address

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

def direct_drop_range(): # not payable
  return bool(direct_drop_range)

def admin_address(): # not payable
  return admin_address

#
#  Regular functions
#

def setAdmin(address _admin): # not payable
  require caller == admin_address
  require _admin
  admin_address = _admin
  return 1

def setDirectDrop(bool status): # not payable
  require caller == admin_address
  direct_drop_switch = uint8(status)
  return 1

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def withDraw(): # not payable
  if admin_address != caller:
      require caller == direct_drop_withdraw_address
  require eth.balance(this.address) > 0
  call direct_drop_withdraw_address with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def burn(uint256 _value): # not payable
  require _value <= balanceOf[caller]
  require _value <= balanceOf[caller]
  balanceOf[caller] -= _value
  require _value <= totalSupply
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  log Transfer(
        address from=_value,
        address to=caller,
        uint256 value=0)

def increaseApproval(address _spender, uint256 _addedValue): # not payable
  require allowance[caller][address(_spender)] + _addedValue >= allowance[caller][address(_spender)]
  allowance[caller][address(_spender)] += _addedValue
  log Approval(
        address owner=allowance[caller][address(_spender)],
        address spender=caller,
        uint256 value=_spender)
  return 1

def decreaseApproval(address _spender, uint256 _subtractedValue): # not payable
  if _subtractedValue <= allowance[caller][address(_spender)]:
      allowance[caller][address(_spender)] -= _subtractedValue
  else:
      allowance[caller][address(_spender)] = 0
  log Approval(
        address owner=allowance[caller][address(_spender)],
        address spender=caller,
        uint256 value=_spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require recipient
  require amount <= balanceOf[caller]
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require recipient
  require amount <= balanceOf[address(sender)]
  require amount <= allowance[address(sender)][caller]
  require amount <= balanceOf[address(sender)]
  balanceOf[address(sender)] -= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def _fallback(?) payable: # default function
  require direct_drop_switch
  require caller
  if direct_drop_range:
      require block.timestamp >= direct_drop_range_start
      require block.timestamp <= direct_drop_range_end
  if not call.value:
      if not 10^decimals:
          require balanceOf[stor11] >= 0
      else:
          if 10^decimals:
              if not 0 / 10^decimals:
                  require balanceOf[stor11] >= 0
      revert
  require call.value
  require call.value * direct_drop_rate / call.value == direct_drop_rate
  if not 10^decimals:
      require balanceOf[stor11] < 0
      revert
  require 10^decimals
  require 10^decimals * call.value * direct_drop_rate / 10^18 / 10^decimals == call.value * direct_drop_rate / 10^18
  require balanceOf[stor11] >= 10^decimals * call.value * direct_drop_rate / 10^18
  require 10^decimals * call.value * direct_drop_rate / 10^18 > 0
  require balanceOf[stor11] + balanceOf[caller] >= balanceOf[stor11]
  require 10^decimals * call.value * direct_drop_rate / 10^18 <= balanceOf[stor11]
  balanceOf[stor11] += -1 * 10^decimals * call.value * direct_drop_rate / 10^18
  require balanceOf[caller] + (10^decimals * call.value * direct_drop_rate / 10^18) >= balanceOf[caller]
  balanceOf[caller] += 10^decimals * call.value * direct_drop_rate / 10^18
  require balanceOf[stor11] + balanceOf[caller] >= balanceOf[stor11]
  require balanceOf[stor11] + balanceOf[caller] == balanceOf[stor11] + balanceOf[caller]
  log TokenPurchase(
        address purchaser=call.value,
        address beneficiary=call.value * direct_drop_rate / 10^18,
        uint256 value=caller,
        uint256 amount=caller)

def buyTokens(address beneficiary) payable: 
  require direct_drop_switch
  require beneficiary
  if direct_drop_range:
      require block.timestamp >= direct_drop_range_start
      require block.timestamp <= direct_drop_range_end
  if not call.value:
      if not 10^decimals:
          require balanceOf[stor11] >= 0
      else:
          if 10^decimals:
              if not 0 / 10^decimals:
                  require balanceOf[stor11] >= 0
      revert
  require call.value
  require call.value * direct_drop_rate / call.value == direct_drop_rate
  if not 10^decimals:
      require balanceOf[stor11] < 0
      revert
  require 10^decimals
  require 10^decimals * call.value * direct_drop_rate / 10^18 / 10^decimals == call.value * direct_drop_rate / 10^18
  require balanceOf[stor11] >= 10^decimals * call.value * direct_drop_rate / 10^18
  require 10^decimals * call.value * direct_drop_rate / 10^18 > 0
  require balanceOf[stor11] + balanceOf[address(beneficiary)] >= balanceOf[stor11]
  require 10^decimals * call.value * direct_drop_rate / 10^18 <= balanceOf[stor11]
  balanceOf[stor11] += -1 * 10^decimals * call.value * direct_drop_rate / 10^18
  require balanceOf[address(beneficiary)] + (10^decimals * call.value * direct_drop_rate / 10^18) >= balanceOf[address(beneficiary)]
  balanceOf[address(beneficiary)] += 10^decimals * call.value * direct_drop_rate / 10^18
  require balanceOf[stor11] + balanceOf[address(beneficiary)] >= balanceOf[stor11]
  require balanceOf[stor11] + balanceOf[address(beneficiary)] == balanceOf[stor11] + balanceOf[address(beneficiary)]
  log TokenPurchase(
        address purchaser=call.value,
        address beneficiary=call.value * direct_drop_rate / 10^18,
        uint256 value=caller,
        uint256 amount=beneficiary)
  return 1


