# Palkeoramix decompiler. 

const name = 'FIRST DRIVER'
const decimals = 6
const symbol = 'DRIVER'

def storage:
  owner is address at storage 0
  stor1 is address at storage 1
  totalSupply is uint256 at storage 2
  allowance is mapping of uint256 at storage 3
  balanceOf is mapping of uint256 at storage 4
  stor5 is uint256 at storage 5
  price is uint256 at storage 6

def totalSupply(): # not payable
  return totalSupply

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def Price(): # not payable
  return price

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def confirmOwner(): # not payable
  require caller == stor1
  owner = stor1
  stor1 = 0

def changeOwner(address _newOwner): # not payable
  require caller == owner
  require _newOwner
  stor1 = _newOwner

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)

def _fallback(?) payable: # default function
  require call.value > 0
  require call.value >= 10^16
  require call.value <= 10 * 10^18
  require 10 * price / 8
  require call.value / 10 * price / 8 > 0
  require balanceOf[caller] + (call.value / 10 * price / 8) > balanceOf[caller]
  totalSupply += call.value / 10 * price / 8
  balanceOf[caller] += call.value / 10 * price / 8
  if not call.value / 100:
      require totalSupply
      price = stor5 / totalSupply
      require 10 * stor5 / totalSupply / 8
      require call.value % 10 * stor5 / totalSupply / 8 > 0
      log Transfer(
            address from=(call.value / 10 * price / 8),
            address to=this.address,
            uint256 value=caller)
      if not call.value / 100:
          call owner with:
               gas 2300 wei
      else:
          require 5 * call.value / 100 / call.value / 100 == 5
          call owner with:
             value 5 * call.value / 100 wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      if not call.value / 100:
          call 0x476371dd2bb73e800631f5acfea5b5c0178aa605 with:
               gas 2300 wei
      else:
          require 5 * call.value / 100 / call.value / 100 == 5
          call 0x476371dd2bb73e800631f5acfea5b5c0178aa605 with:
             value 5 * call.value / 100 wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call caller with:
         value call.value % 10 * stor5 / totalSupply / 8 wei
           gas 2300 * is_zero(value) wei
  else:
      require 85 * call.value / 100 / call.value / 100 == 85
      stor5 += 85 * call.value / 100
      require totalSupply
      price = (85 * call.value / 100) + stor5 / totalSupply
      require 10 * (85 * call.value / 100) + stor5 / totalSupply / 8
      require call.value % 10 * (85 * call.value / 100) + stor5 / totalSupply / 8 > 0
      log Transfer(
            address from=(call.value / 10 * price / 8),
            address to=this.address,
            uint256 value=caller)
      if not call.value / 100:
          call owner with:
               gas 2300 wei
      else:
          require 5 * call.value / 100 / call.value / 100 == 5
          call owner with:
             value 5 * call.value / 100 wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      if not call.value / 100:
          call 0x476371dd2bb73e800631f5acfea5b5c0178aa605 with:
               gas 2300 wei
      else:
          require 5 * call.value / 100 / call.value / 100 == 5
          call 0x476371dd2bb73e800631f5acfea5b5c0178aa605 with:
             value 5 * call.value / 100 wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call caller with:
         value call.value % 10 * (85 * call.value / 100) + stor5 / totalSupply / 8 wei
           gas 2300 * is_zero(value) wei

def transfer(address recipient, uint256 amount): # not payable
  require calldata.size >= 68
  require amount <= balanceOf[caller]
  if recipient != this.address:
      require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
      balanceOf[caller] -= amount
      balanceOf[recipient] += amount
      log Transfer(
            address from=amount,
            address to=caller,
            uint256 value=recipient)
  else:
      balanceOf[caller] -= amount
      if not amount:
          require 0 <= eth.balance(this.address)
          if totalSupply > amount:
              require totalSupply
              totalSupply -= amount
              if not eth.balance(this.address) - stor5 / totalSupply:
                  require totalSupply
                  price = stor5 / totalSupply
              else:
                  require amount * eth.balance(this.address) - stor5 / totalSupply / eth.balance(this.address) - stor5 / totalSupply == amount
                  stor5 += amount * eth.balance(this.address) - stor5 / totalSupply
                  require totalSupply
                  price = (amount * eth.balance(this.address) - stor5 / totalSupply) + stor5 / totalSupply
              log Transfer(
                    address from=amount,
                    address to=caller,
                    uint256 value=recipient)
          if totalSupply != amount:
              call caller with:
                   gas 2300 wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
          else:
              require totalSupply
              price = eth.balance(this.address) / totalSupply
              if not eth.balance(this.address) / totalSupply:
                  price = 0
              else:
                  require 101 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 101
                  price = 101 * eth.balance(this.address) / totalSupply / 100
              totalSupply = 0
              stor5 = 0
              log Transfer(
                    address from=amount,
                    address to=caller,
                    uint256 value=recipient)
              call owner with:
                 value eth.balance(this.address) wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              call caller with:
                   gas 2300 wei
      else:
          require price * amount / amount == price
          require price * amount <= eth.balance(this.address)
          if totalSupply > amount:
              require totalSupply
              stor5 += -1 * price * amount
              totalSupply -= amount
              if not eth.balance(this.address) - stor5 / totalSupply:
                  require totalSupply
                  price = stor5 / totalSupply
              else:
                  require amount * eth.balance(this.address) - stor5 / totalSupply / eth.balance(this.address) - stor5 / totalSupply == amount
                  stor5 += amount * eth.balance(this.address) - stor5 / totalSupply
                  require totalSupply
                  price = (amount * eth.balance(this.address) - stor5 / totalSupply) + stor5 / totalSupply
              log Transfer(
                    address from=amount,
                    address to=caller,
                    uint256 value=recipient)
          if totalSupply != amount:
              call caller with:
                 value price * amount wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
          else:
              require totalSupply
              price = eth.balance(this.address) / totalSupply
              if not eth.balance(this.address) / totalSupply:
                  price = 0
              else:
                  require 101 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 101
                  price = 101 * eth.balance(this.address) / totalSupply / 100
              totalSupply = 0
              stor5 = 0
              log Transfer(
                    address from=amount,
                    address to=caller,
                    uint256 value=recipient)
              call owner with:
                 value eth.balance(this.address) - (price * amount) wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              call caller with:
                 value price * amount wei
                   gas 2300 * is_zero(value) wei
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require calldata.size >= 100
  require amount <= balanceOf[address(sender)]
  require amount <= allowance[address(sender)][caller]
  if recipient != this.address:
      require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
      balanceOf[address(sender)] -= amount
      balanceOf[recipient] += amount
      allowance[address(sender)][caller] -= amount
      log Transfer(
            address from=amount,
            address to=sender,
            uint256 value=recipient)
  else:
      balanceOf[address(sender)] -= amount
      if not amount:
          require 0 <= eth.balance(this.address)
          if totalSupply > amount:
              require totalSupply
              totalSupply -= amount
              if not eth.balance(this.address) - stor5 / totalSupply:
                  require totalSupply
                  price = stor5 / totalSupply
              else:
                  require amount * eth.balance(this.address) - stor5 / totalSupply / eth.balance(this.address) - stor5 / totalSupply == amount
                  stor5 += amount * eth.balance(this.address) - stor5 / totalSupply
                  require totalSupply
                  price = (amount * eth.balance(this.address) - stor5 / totalSupply) + stor5 / totalSupply
              log Transfer(
                    address from=amount,
                    address to=sender,
                    uint256 value=recipient)
              allowance[address(sender)][caller] -= amount
          if totalSupply != amount:
              call sender with:
                   gas 2300 wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
          else:
              require totalSupply
              price = eth.balance(this.address) / totalSupply
              if not eth.balance(this.address) / totalSupply:
                  price = 0
              else:
                  require 101 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 101
                  price = 101 * eth.balance(this.address) / totalSupply / 100
              totalSupply = 0
              stor5 = 0
              log Transfer(
                    address from=amount,
                    address to=sender,
                    uint256 value=recipient)
              allowance[address(sender)][caller] -= amount
              call owner with:
                 value eth.balance(this.address) wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              call sender with:
                   gas 2300 wei
      else:
          require price * amount / amount == price
          require price * amount <= eth.balance(this.address)
          if totalSupply > amount:
              require totalSupply
              stor5 += -1 * price * amount
              totalSupply -= amount
              if not eth.balance(this.address) - stor5 / totalSupply:
                  require totalSupply
                  price = stor5 / totalSupply
              else:
                  require amount * eth.balance(this.address) - stor5 / totalSupply / eth.balance(this.address) - stor5 / totalSupply == amount
                  stor5 += amount * eth.balance(this.address) - stor5 / totalSupply
                  require totalSupply
                  price = (amount * eth.balance(this.address) - stor5 / totalSupply) + stor5 / totalSupply
              log Transfer(
                    address from=amount,
                    address to=sender,
                    uint256 value=recipient)
              allowance[address(sender)][caller] -= amount
          if totalSupply != amount:
              call sender with:
                 value price * amount wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
          else:
              require totalSupply
              price = eth.balance(this.address) / totalSupply
              if not eth.balance(this.address) / totalSupply:
                  price = 0
              else:
                  require 101 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 101
                  price = 101 * eth.balance(this.address) / totalSupply / 100
              totalSupply = 0
              stor5 = 0
              log Transfer(
                    address from=amount,
                    address to=sender,
                    uint256 value=recipient)
              allowance[address(sender)][caller] -= amount
              call owner with:
                 value eth.balance(this.address) - (price * amount) wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              call sender with:
                 value price * amount wei
                   gas 2300 * is_zero(value) wei
  return 1


