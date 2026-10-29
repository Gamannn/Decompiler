# Palkeoramix decompiler. 

const name = 'DRIVER ETHEREUM'
const decimals = 6
const money = eth.balance(this.address)
const symbol = 'DRETH'

def storage:
  owner is address at storage 0
  stor1 is address at storage 1
  totalSupply is uint256 at storage 2
  allowance is mapping of uint256 at storage 3
  balanceOf is mapping of uint256 at storage 4
  price is uint256 at storage 5
  stor6 is uint256 at storage 6
  stor7 is uint256 at storage 7
  stor8 is uint256 at storage 8
  chartPrice is mapping of uint256 at storage 9
  chartVolume is mapping of uint256 at storage 10
  blockTime is uint256 at storage 11

def BlockTime(): # not payable
  return blockTime

def totalSupply(): # not payable
  return totalSupply

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def Price(): # not payable
  return price

def chartVolume(uint256 _param1): # not payable
  return chartVolume[_param1]

def chartPrice(uint256 _param1): # not payable
  return chartPrice[_param1]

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
  require call.value >= stor6
  require call.value <= stor7
  require call.value >= stor6
  require call.value <= stor7
  require 10 * price / 8
  require call.value / 10 * price / 8 > 0
  require balanceOf[caller] + (call.value / 10 * price / 8) > balanceOf[caller]
  totalSupply += call.value / 10 * price / 8
  balanceOf[caller] += call.value / 10 * price / 8
  if not call.value / 100:
      require totalSupply
      price = stor8 / totalSupply
      require 10 * stor8 / totalSupply / 8
      require call.value % 10 * stor8 / totalSupply / 8 > 0
      if block.timestamp / 1800 > blockTime:
          blockTime = block.timestamp / 1800
          chartPrice[block.timestamp / 1800] = price
          chartVolume[stor11] = totalSupply
      log Transfer(
            address from=(call.value / 10 * price / 8),
            address to=this.address,
            uint256 value=caller)
      if not call.value / 100:
          call owner with:
               gas 2300 wei
      else:
          require 6 * call.value / 100 / call.value / 100 == 6
          call owner with:
             value 6 * call.value / 100 wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call caller with:
         value call.value % 10 * stor8 / totalSupply / 8 wei
           gas 2300 * is_zero(value) wei
  else:
      require 87 * call.value / 100 / call.value / 100 == 87
      stor8 += 87 * call.value / 100
      require totalSupply
      price = (87 * call.value / 100) + stor8 / totalSupply
      require 10 * (87 * call.value / 100) + stor8 / totalSupply / 8
      require call.value % 10 * (87 * call.value / 100) + stor8 / totalSupply / 8 > 0
      if block.timestamp / 1800 > blockTime:
          blockTime = block.timestamp / 1800
          chartPrice[block.timestamp / 1800] = price
          chartVolume[stor11] = totalSupply
      log Transfer(
            address from=(call.value / 10 * price / 8),
            address to=this.address,
            uint256 value=caller)
      if not call.value / 100:
          call owner with:
               gas 2300 wei
      else:
          require 6 * call.value / 100 / call.value / 100 == 6
          call owner with:
             value 6 * call.value / 100 wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call caller with:
         value call.value % 10 * (87 * call.value / 100) + stor8 / totalSupply / 8 wei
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
              if not eth.balance(this.address) - stor8 / totalSupply:
                  require totalSupply
                  price = stor8 / totalSupply
              else:
                  require amount * eth.balance(this.address) - stor8 / totalSupply / eth.balance(this.address) - stor8 / totalSupply == amount
                  stor8 += amount * eth.balance(this.address) - stor8 / totalSupply
                  require totalSupply
                  price = (amount * eth.balance(this.address) - stor8 / totalSupply) + stor8 / totalSupply
              if block.timestamp / 1800 > blockTime:
                  blockTime = block.timestamp / 1800
                  chartPrice[block.timestamp / 1800] = price
                  chartVolume[stor11] = totalSupply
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
                  require 102 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 102
                  price = 102 * eth.balance(this.address) / totalSupply / 100
              totalSupply = 0
              stor8 = 0
              if block.timestamp / 1800 > blockTime:
                  blockTime = block.timestamp / 1800
                  chartPrice[block.timestamp / 1800] = price
                  chartVolume[stor11] = totalSupply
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
              stor8 += -1 * price * amount
              totalSupply -= amount
              if not eth.balance(this.address) - stor8 / totalSupply:
                  require totalSupply
                  price = stor8 / totalSupply
              else:
                  require amount * eth.balance(this.address) - stor8 / totalSupply / eth.balance(this.address) - stor8 / totalSupply == amount
                  stor8 += amount * eth.balance(this.address) - stor8 / totalSupply
                  require totalSupply
                  price = (amount * eth.balance(this.address) - stor8 / totalSupply) + stor8 / totalSupply
              if block.timestamp / 1800 > blockTime:
                  blockTime = block.timestamp / 1800
                  chartPrice[block.timestamp / 1800] = price
                  chartVolume[stor11] = totalSupply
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
                  require 102 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 102
                  price = 102 * eth.balance(this.address) / totalSupply / 100
              totalSupply = 0
              stor8 = 0
              if block.timestamp / 1800 > blockTime:
                  blockTime = block.timestamp / 1800
                  chartPrice[block.timestamp / 1800] = price
                  chartVolume[stor11] = totalSupply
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
              if not eth.balance(this.address) - stor8 / totalSupply:
                  require totalSupply
                  price = stor8 / totalSupply
              else:
                  require amount * eth.balance(this.address) - stor8 / totalSupply / eth.balance(this.address) - stor8 / totalSupply == amount
                  stor8 += amount * eth.balance(this.address) - stor8 / totalSupply
                  require totalSupply
                  price = (amount * eth.balance(this.address) - stor8 / totalSupply) + stor8 / totalSupply
              if block.timestamp / 1800 > blockTime:
                  blockTime = block.timestamp / 1800
                  chartPrice[block.timestamp / 1800] = price
                  chartVolume[stor11] = totalSupply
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
                  require 102 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 102
                  price = 102 * eth.balance(this.address) / totalSupply / 100
              totalSupply = 0
              stor8 = 0
              if block.timestamp / 1800 > blockTime:
                  blockTime = block.timestamp / 1800
                  chartPrice[block.timestamp / 1800] = price
                  chartVolume[stor11] = totalSupply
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
              stor8 += -1 * price * amount
              totalSupply -= amount
              if not eth.balance(this.address) - stor8 / totalSupply:
                  require totalSupply
                  price = stor8 / totalSupply
              else:
                  require amount * eth.balance(this.address) - stor8 / totalSupply / eth.balance(this.address) - stor8 / totalSupply == amount
                  stor8 += amount * eth.balance(this.address) - stor8 / totalSupply
                  require totalSupply
                  price = (amount * eth.balance(this.address) - stor8 / totalSupply) + stor8 / totalSupply
              if block.timestamp / 1800 > blockTime:
                  blockTime = block.timestamp / 1800
                  chartPrice[block.timestamp / 1800] = price
                  chartVolume[stor11] = totalSupply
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
                  require 102 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 102
                  price = 102 * eth.balance(this.address) / totalSupply / 100
              totalSupply = 0
              stor8 = 0
              if block.timestamp / 1800 > blockTime:
                  blockTime = block.timestamp / 1800
                  chartPrice[block.timestamp / 1800] = price
                  chartVolume[stor11] = totalSupply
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


